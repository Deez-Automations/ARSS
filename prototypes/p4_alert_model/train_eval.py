"""P4: a first alert-understanding model on GUIDE: P(the alert's incident is a true positive | the alert's own fields).

    python prototypes/p4_alert_model/train_eval.py <alerts.csv.gz from P2> <output.json>

Label (WP1.5 §1): the incident grade set by the customer's analysts, inherited by each alert (P2).
Split: P2's temporal split; every encoding below is fitted on the training side only.
Features: only the alert's own fields (category, detector, title, MITRE techniques, evidence counts and
entity types, whether suspicion/verdict fields are present). No organisation history, no timestamps.

Compared:
  * prevalence: always predict the training true-positive rate (the floor any model must beat);
  * category lookup: the training true-positive rate of the alert's category (tests P1's finding that
    category alone is not enough);
  * logistic regression on one-hot features (readable weights);
  * histogram gradient boosting with native categorical features.
Reported on the test side: ROC-AUC, average precision, Brier score, log loss, a 10-bin calibration table,
and precision/recall at 0.5. Nothing is tuned on the test side.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss, log_loss, precision_score, recall_score,
                             roc_auc_score)
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

SEED = 0
CAT = ["category", "detector", "title"]
NUM = ["n_evidence", "n_impacted", "has_suspicion", "has_verdict"] + [f"ent_{e}" for e in
       ["Ip", "User", "Url", "Machine", "File", "Process", "MailMessage", "Mailbox", "CloudApplication", "Other"]]
TOP_MITRE = 50


def load(path):
    df = pd.read_csv(path, usecols=CAT + NUM + ["mitre", "split", "true_positive", "grade"],
                     dtype={"category": "string", "detector": "string", "title": "string", "mitre": "string"})
    df["mitre"] = df["mitre"].fillna("")
    return df[df.split == "train"].reset_index(drop=True), df[df.split == "test"].reset_index(drop=True)


def mitre_matrix(train, test):
    counts = train["mitre"].str.split(";").explode()
    vocab = [t for t in counts[counts != ""].value_counts().index[:TOP_MITRE]]
    def enc(s):
        sets = s.str.split(";")
        return np.array([[t in x for t in vocab] for x in sets], dtype=np.float32)
    return enc(train["mitre"]), enc(test["mitre"]), vocab


def numeric(df):
    x = df[NUM].to_numpy(dtype=np.float64, copy=True)   # pandas 3 may return a read-only view; we modify x below
    x[:, :2] = np.log1p(x[:, :2])
    x[:, 4:] = np.log1p(x[:, 4:])
    return x


def evaluate(y, p, name, seconds):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    bins = np.minimum((p * 10).astype(int), 9)
    calib = [{"bin": f"{b / 10:.1f}-{(b + 1) / 10:.1f}", "n": int((bins == b).sum()),
              "mean_predicted": round(float(p[bins == b].mean()), 3) if (bins == b).any() else None,
              "observed_tp_rate": round(float(y[bins == b].mean()), 3) if (bins == b).any() else None} for b in range(10)]
    return {"model": name, "roc_auc": round(roc_auc_score(y, p), 4), "average_precision": round(average_precision_score(y, p), 4),
            "brier": round(brier_score_loss(y, p), 4), "log_loss": round(log_loss(y, p), 4),
            "precision_at_0.5": round(precision_score(y, p >= 0.5, zero_division=0), 4),
            "recall_at_0.5": round(recall_score(y, p >= 0.5, zero_division=0), 4),
            "train_seconds": round(seconds, 1), "calibration": calib}


def main(src, out):
    t0 = time.time()
    tr, te = load(src)
    ytr, yte = tr["true_positive"].to_numpy(), te["true_positive"].to_numpy()
    res = {"train_alerts": len(tr), "test_alerts": len(te), "train_tp_rate": round(float(ytr.mean()), 4),
           "test_tp_rate": round(float(yte.mean()), 4), "results": []}

    t = time.time(); p = np.full(len(te), ytr.mean())
    res["results"].append(evaluate(yte, p, "prevalence (base rate)", time.time() - t))

    t = time.time()
    rate = tr.groupby("category")["true_positive"].mean()
    p = te["category"].map(rate).fillna(ytr.mean()).to_numpy(dtype=float)
    res["results"].append(evaluate(yte, p, "category lookup", time.time() - t))

    mtr, mte, vocab = mitre_matrix(tr, te)
    xnum_tr, xnum_te = numeric(tr), numeric(te)

    t = time.time()
    ohe = OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=50, sparse_output=True)
    sc = StandardScaler()
    xtr = sparse.hstack([ohe.fit_transform(tr[CAT].fillna("NA")), sparse.csr_matrix(sc.fit_transform(xnum_tr)), sparse.csr_matrix(mtr)]).tocsr()
    xte = sparse.hstack([ohe.transform(te[CAT].fillna("NA")), sparse.csr_matrix(sc.transform(xnum_te)), sparse.csr_matrix(mte)]).tocsr()
    lr = LogisticRegression(max_iter=300, C=1.0, solver="lbfgs")
    lr.fit(xtr, ytr)
    res["results"].append(evaluate(yte, lr.predict_proba(xte)[:, 1], "logistic regression", time.time() - t))
    res["logistic_features"] = int(xtr.shape[1])

    t = time.time()
    oe = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=np.nan, encoded_missing_value=np.nan,
                        min_frequency=50, max_categories=250)
    ctr = oe.fit_transform(tr[CAT].fillna("NA")); cte = oe.transform(te[CAT].fillna("NA"))
    htr = np.hstack([ctr, xnum_tr, mtr]); hte = np.hstack([cte, xnum_te, mte])
    hgb = HistGradientBoostingClassifier(categorical_features=[0, 1, 2], max_iter=300, learning_rate=0.1,
                                         early_stopping=True, validation_fraction=0.1, random_state=SEED)
    hgb.fit(htr, ytr)
    res["results"].append(evaluate(yte, hgb.predict_proba(hte)[:, 1], "gradient boosting (histogram)", time.time() - t))
    res["boosting_iterations"] = int(hgb.n_iter_)

    res["mitre_vocabulary_size"] = len(vocab)
    res["seconds_total"] = round(time.time() - t0)
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in res["results"]:
        print(f"{r['model']:32} AUC {r['roc_auc']:.4f}  AP {r['average_precision']:.4f}  Brier {r['brier']:.4f}  "
              f"logloss {r['log_loss']:.4f}  P@.5 {r['precision_at_0.5']:.3f}  R@.5 {r['recall_at_0.5']:.3f}  {r['train_seconds']}s")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
