"""WP1.4 analysis: calibration fix, severity classes, and an outside check against expert queue rankings.

    python prototypes/wp14_severity/analysis.py <alerts.csv.gz from P2> <GUIDE_Test_Queue_Rankings.csv> <output.json>

Part 1. Calibration (follows P4). P4's probabilities were badly calibrated on the test week. Daily counts show why:
        the incident-level true-positive share is steady, but long-running incidents with many alerts dominate the
        earlier period, so counting per alert over-weights them. Compared here:
          M1 per-alert training (P4 as run, more iterations);
          M2 incident-balanced training (each incident counts once: alert weight = 1 / alerts in its incident);
          M3 M2 plus isotonic recalibration fitted on the last 48 hours before the cutoff (model fitted before them).
Part 2. Severity classes on the test week, from a fixed category tier table (written before running, below) and
        the model's probability. Reports how many alerts each class gets and how often each class is a true positive.
Part 3. Outside check: Microsoft's experts picked, per organisation, the top-20 incidents that should get analyst
        attention first (Freitas et al. 2026, §5.5; 499 organisations). A model trained on GUIDE's official train
        file ranks each organisation's incidents in GUIDE's test file; Precision@K against the experts' top-K is
        macro-averaged over organisations, as in the paper. Random and alert-count orderings are reproduced first to
        check the evaluation code against the paper's Table 2 (random 5.4/10.9/21.7, alert count 20.3/28.1/38.9).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p4_alert_model"))
from train_eval import CAT, NUM, numeric  # noqa: E402

# Severity tier per category, by how far along an attack it indicates (MITRE ATT&CK tactic as context).
# Written before any results were seen. [ASSUMPTION, for team sign-off]
TIER = {
    # acting on objectives, spreading or taking credentials: the damage is happening or imminent
    "Impact": "high", "Ransomware": "high", "Exfiltration": "high", "LateralMovement": "high",
    "CredentialAccess": "high", "CredentialStealing": "high", "PrivilegeEscalation": "high",
    # a foothold or activity that may or may not progress
    "InitialAccess": "medium", "Execution": "medium", "Persistence": "medium", "DefenseEvasion": "medium",
    "CommandAndControl": "medium", "Collection": "medium", "Malware": "medium", "Exploit": "medium",
    "WebExploit": "medium", "Weaponization": "medium", "SuspiciousActivity": "medium",
    # reconnaissance or unwanted but not malicious software
    "Discovery": "low", "UnwantedSoftware": "low",
}
IMPACT = {"low": 1.0, "medium": 2.0, "high": 3.0}   # risk = impact x probability [ASSUMPTION]
KEY = ["OrgId", "IncidentId", "AlertId"]
INC = ["OrgId", "IncidentId"]


def load(path):
    df = pd.read_csv(path, dtype={"category": "string", "detector": "string", "title": "string", "mitre": "string"},
                     parse_dates=["time", "incident_start"])
    df["mitre"] = df["mitre"].fillna("")
    df["inc_alerts"] = df.groupby(INC)["AlertId"].transform("size")
    return df


class Model:
    """Logistic regression on the P4 features. Encoders are fitted on the training rows only."""
    def __init__(self, weighted, max_iter=1000):
        self.weighted, self.max_iter = weighted, max_iter

    def _x(self, df, fit):
        if fit:
            self.ohe = OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=50, sparse_output=True).fit(df[CAT].fillna("NA"))
            self.sc = StandardScaler().fit(numeric(df))
            counts = df["mitre"].str.split(";").explode()
            self.vocab = list(counts[counts != ""].value_counts().index[:50])   # same 50-technique vocabulary rule as P4
        m = np.array([[t in s for t in self.vocab] for s in df["mitre"].str.split(";")], dtype=np.float32)
        return sparse.hstack([self.ohe.transform(df[CAT].fillna("NA")), sparse.csr_matrix(self.sc.transform(numeric(df))), sparse.csr_matrix(m)]).tocsr()

    def fit(self, df):
        w = (1.0 / df["inc_alerts"]).to_numpy() if self.weighted else None
        if w is not None:
            w = w * len(w) / w.sum()
        self.lr = LogisticRegression(max_iter=self.max_iter, C=1.0).fit(self._x(df, True), df["true_positive"], sample_weight=w)
        self.converged = bool(self.lr.n_iter_[0] < self.max_iter)
        return self

    def predict(self, df):
        return self.lr.predict_proba(self._x(df, False))[:, 1]


def ece(y, p, bins=10, w=None):
    w = np.ones_like(p) if w is None else w
    b = np.minimum((p * bins).astype(int), bins - 1)
    tot = w.sum()
    return float(sum(abs(np.average(p[b == k], weights=w[b == k]) - np.average(y[b == k], weights=w[b == k])) * w[b == k].sum() / tot
                     for k in range(bins) if w[b == k].sum() > 0))


def report(y, p, inc_w, name, extra=None):
    return {"model": name, "roc_auc": round(roc_auc_score(y, p), 4), "average_precision": round(average_precision_score(y, p), 4),
            "brier": round(brier_score_loss(y, p), 4), "ece_alerts": round(ece(y, p), 4),
            "ece_incident_weighted": round(ece(y, p, w=inc_w), 4), "mean_predicted": round(float(p.mean()), 4),
            "observed_tp_rate": round(float(y.mean()), 4), **(extra or {})}


def part1(df):
    tr, te = df[df.split == "train"], df[df.split == "test"]
    y, inc_w = te["true_positive"].to_numpy(), (1.0 / te["inc_alerts"]).to_numpy()
    out, preds = [], {}
    t = time.time(); m1 = Model(False).fit(tr)
    preds["M1 per-alert"] = p1 = m1.predict(te)
    out.append(report(y, p1, inc_w, "M1 per-alert", {"converged": m1.converged, "seconds": round(time.time() - t)}))
    t = time.time(); m2 = Model(True).fit(tr)
    preds["M2 incident-balanced"] = p2 = m2.predict(te)
    out.append(report(y, p2, inc_w, "M2 incident-balanced", {"converged": m2.converged, "seconds": round(time.time() - t)}))
    cut = tr["time"].max() - pd.Timedelta(hours=48)
    old, recent = tr[tr.time < cut], tr[tr.time >= cut]
    t = time.time(); m3 = Model(True).fit(old)
    iso = IsotonicRegression(out_of_bounds="clip", y_min=0, y_max=1).fit(m3.predict(recent), recent["true_positive"], sample_weight=1.0 / recent["inc_alerts"])
    preds["M3 incident-balanced + isotonic on last 48 h"] = p3 = iso.predict(m3.predict(te))
    out.append(report(y, p3, inc_w, "M3 incident-balanced + isotonic on last 48 h", {"converged": m3.converged, "seconds": round(time.time() - t),
                                                                                    "recalibration_alerts": int(len(recent))}))
    # Part 2 uses M3, fixed in advance (P4 made recalibration on recent data a requirement). The test week never chooses.
    best = "M3 incident-balanced + isotonic on last 48 h"
    return out, preds[best], best


def part2(df, p):
    te = df[df.split == "test"].copy()
    te["p"] = p
    te["tier"] = te["category"].map(TIER).fillna("medium")
    days = (te["time"].max() - te["time"].min()).total_seconds() / 86400
    rows = []
    for tau_fp in (0.05, 0.10):
        for high_needs in (0.0, 0.5):
            cls = np.where(te["p"] < tau_fp, "false_positive",
                           np.where((te["tier"] == "high") & (te["p"] < high_needs), "medium", te["tier"]))
            s = te.assign(cls=cls)
            g = s.groupby("cls").agg(alerts=("p", "size"), tp_rate=("true_positive", "mean"), tp=("true_positive", "sum"))
            rows.append({"fp_cutoff": tau_fp, "high_needs_probability": high_needs, "days": round(days, 2),
                         "classes": {c: {"alerts": int(r.alerts), "per_day": round(r.alerts / days), "tp_rate": round(float(r.tp_rate), 3),
                                         "share_of_all_tp": round(float(r.tp / s.true_positive.sum()), 3)} for c, r in g.iterrows()}})
    return rows


def expected_precision_at_k(scores, is_top, k):
    """Expected overlap of a ranking's top-k with the expert top-k, breaking score ties at random."""
    order = np.argsort(-scores, kind="stable")
    s, t = scores[order], is_top[order]
    taken, hits, i = 0, 0.0, 0
    while taken < k and i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        size, take = j - i, min(j - i, k - taken)
        hits += t[i:j].sum() * take / size
        taken += take; i = j
    return hits / k


def part3(df, ranks_path):
    ranks = pd.read_csv(ranks_path)
    tr = df[df.source_file == "GUIDE_Train.csv"]
    te = df[df.source_file == "GUIDE_Test.csv"].copy()
    te = te[te.OrgId.isin(ranks.OrgId.unique())]
    m = Model(True).fit(tr)
    te["p"] = m.predict(te)
    te["tier"] = te["category"].map(TIER).fillna("medium")
    te["impact"] = te["tier"].map(IMPACT)
    te["risk"] = te["impact"] * te["p"]
    inc = te.groupby(INC).agg(alerts=("AlertId", "size"), max_p=("p", "max"), max_impact=("impact", "max"),
                              max_risk=("risk", "max"), sum_risk=("risk", "sum"), impacted=("n_impacted", "sum")).reset_index()
    # Two severity orderings fixed before seeing their results (added 2026-12-09 after the experts' rubric was read):
    # impact tier first, then scope. Ties inside a tier are broken by the second key; the scale keeps the tier dominant.
    inc["tier_then_alerts"] = inc["max_impact"] * 1e7 + inc["alerts"]
    inc["tier_then_impacted"] = inc["max_impact"] * 1e7 + inc["impacted"]
    inc = inc.merge(ranks, on=INC, how="left")
    rng = np.random.default_rng(0)
    methods = {"random": None, "alert count": "alerts", "max severity tier": "max_impact", "max probability": "max_p",
               "max risk (impact x probability)": "max_risk", "sum of risk": "sum_risk",
               "S5 tier, then alert count": "tier_then_alerts", "S6 tier, then impacted entities": "tier_then_impacted",
               "impacted entities alone": "impacted"}
    res = {m_: {k: [] for k in (5, 10, 20)} for m_ in methods}
    queue_sizes = []
    for org, q in inc.groupby("OrgId"):
        queue_sizes.append(len(q))
        for k in (5, 10, 20):
            top = (q["QueueRank"].notna() & (q["QueueRank"] <= k)).to_numpy()
            for name, col in methods.items():
                if col is None:
                    res[name][k].append(min(k, len(q)) / len(q) * top.sum() / k if len(q) else 0)  # expected value of a uniform pick
                else:
                    res[name][k].append(expected_precision_at_k(q[col].to_numpy(dtype=float), top, k))
    table = {name: {f"P@{k}": round(100 * float(np.mean(v)), 1) for k, v in d.items()} for name, d in res.items()}
    return {"organisations": int(inc.OrgId.nunique()), "incidents_ranked_by_experts": int(inc.QueueRank.notna().sum()),
            "queue_size_median": int(np.median(queue_sizes)), "queue_size_min": int(min(queue_sizes)),
            "model_converged": m.converged, "precision_at_k_percent": table,
            "paper_table2_guide": {"random": {"P@5": 5.4, "P@10": 10.9, "P@20": 21.7}, "alert count": {"P@5": 20.3, "P@10": 28.1, "P@20": 38.9},
                                   "BM25 + cap": {"P@5": 97.8, "P@10": 98.9, "P@20": 99.8}}}


def main(alerts_path, ranks_path, out):
    t0 = time.time()
    df = load(alerts_path)
    p1, p_best, best = part1(df)
    print(json.dumps(p1, indent=1), flush=True)
    p2 = part2(df, p_best)
    p3 = part3(df, ranks_path)
    res = {"part1_calibration": p1, "chosen_for_part2": best, "part2_severity_classes": p2, "part3_expert_rankings": p3,
           "tier_table": TIER, "impact": IMPACT, "seconds": round(time.time() - t0)}
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({"part3": p3, "chosen": best}, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
