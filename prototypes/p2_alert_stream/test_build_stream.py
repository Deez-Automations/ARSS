"""Tests for P2 on a small made-up GUIDE-shaped dataset.

    python -m unittest discover -s prototypes/p2_alert_stream -v
"""
import unittest

import pandas as pd

from build_stream import aggregate, label, temporal_split, leakage_checks


def rows():
    # (org, incident, alert, minute, category, grade, entity, role)
    data = [
        (1, 10, 100, 0, "InitialAccess", "TruePositive", "Ip", "Related"),
        (1, 10, 100, 0, "InitialAccess", "TruePositive", "User", "Impacted"),
        (1, 10, 101, 50, "Execution", None, "Machine", "Impacted"),        # same incident, grade only on other rows
        (1, 11, 102, 10, "Exfiltration", "BenignPositive", "Url", "Related"),
        (2, 20, 200, 20, "Malware", "FalsePositive", "File", "Impacted"),
        (2, 21, 201, 30, "Discovery", None, "Process", "Related"),          # incident never graded: dropped
        (2, 22, 202, 90, "Impact", "TruePositive", "Mailbox", "Impacted"),
        (2, 23, 203, 95, "Collection", "BenignPositive", "Ip", "Related"),
    ]
    df = pd.DataFrame(data, columns=["OrgId", "IncidentId", "AlertId", "minute", "Category", "IncidentGrade", "EntityType", "EvidenceRole"])
    df["Timestamp"] = pd.Timestamp("2024-06-01", tz="UTC") + pd.to_timedelta(df.pop("minute"), unit="min")
    df["DetectorId"], df["AlertTitle"], df["MitreTechniques"] = 1, 1, pd.NA
    df["SuspicionLevel"], df["LastVerdict"], df["source_file"] = pd.NA, pd.NA, "x.csv"
    for c in ("Category", "IncidentGrade", "EntityType", "EvidenceRole", "SuspicionLevel", "LastVerdict"):
        df[c] = df[c].astype("category")
    df["MitreTechniques"] = df["MitreTechniques"].astype("string")
    return df


class Stream(unittest.TestCase):
    def setUp(self):
        self.alerts = aggregate(rows())

    def test_one_row_per_alert_with_evidence_counts(self):
        self.assertEqual(len(self.alerts), 7)
        a100 = self.alerts[self.alerts.AlertId == 100].iloc[0]
        self.assertEqual(a100.n_evidence, 2)
        self.assertEqual(a100.n_impacted, 1)
        self.assertEqual((a100.ent_Ip, a100.ent_User), (1, 1))

    def test_alerts_inherit_the_incident_grade_and_ungraded_incidents_are_dropped(self):
        lab, dropped = label(self.alerts)
        self.assertEqual(dropped, 1)
        self.assertNotIn(201, set(lab.AlertId))
        self.assertEqual(lab.loc[lab.AlertId == 101, "grade"].iloc[0], "TruePositive")
        self.assertEqual(int(lab.true_positive.sum()), 3)

    def test_split_keeps_each_incident_on_one_side_and_respects_time(self):
        lab, _ = label(self.alerts)
        out, cutoff = temporal_split(lab, train_share=0.5)
        checks = leakage_checks(out, cutoff)
        self.assertEqual(checks["incidents_on_both_sides"], 0)
        inc10 = out[out.IncidentId == 10]
        self.assertNotIn("test", set(inc10.split))             # alert 101 never joins the test side
        self.assertTrue(out.time.is_monotonic_increasing)
        self.assertEqual(checks["train_alerts_after_cutoff"], 0)

    def test_training_never_reaches_into_the_test_period(self):
        lab, _ = label(self.alerts)
        out, cutoff = temporal_split(lab, train_share=0.5)
        a101 = out[out.AlertId == 101].iloc[0]                 # minute 50, incident 10 started at minute 0
        if a101.time >= cutoff:
            self.assertEqual(a101.split, "excluded_after_cutoff")
        self.assertTrue((out[out.split == "train"].time < cutoff).all())

    def test_leakage_check_fails_when_an_incident_crosses(self):
        lab, _ = label(self.alerts)
        out, cutoff = temporal_split(lab, train_share=0.5)
        out.loc[out.AlertId == 100, "split"] = "test"
        with self.assertRaises(AssertionError):
            leakage_checks(out, cutoff)


if __name__ == "__main__":
    unittest.main()
