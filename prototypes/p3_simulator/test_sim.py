"""Tests for the P3 simulator: the WP1.5 rules hold, nothing is lost, and runs are reproducible.

    python -I -m unittest discover -s prototypes/p3_simulator -v
"""
import unittest

from sim import simulate, metrics, DEFAULTS
from policies import static_threshold, workload_aware, always_escalate, always_defer

DAY = 24 * 60


class Rules(unittest.TestCase):
    def test_reproducible_with_same_seed(self):
        a = metrics(simulate(static_threshold(), "normal", seed=7, minutes=DAY))
        b = metrics(simulate(static_threshold(), "normal", seed=7, minutes=DAY))
        self.assertEqual(a, b)

    def test_every_alert_accounted_for(self):
        r = simulate(workload_aware(), "holiday", seed=1, minutes=DAY)
        outcomes = {a.outcome for a in r.alerts}
        self.assertTrue(outcomes <= {"closed_rule", "aged_out", "investigated", ""})
        self.assertEqual(len(r.alerts), sum(1 for a in r.alerts if a.outcome in ("closed_rule", "aged_out", "investigated", "")))

    def test_false_positive_and_low_never_reach_an_analyst(self):
        r = simulate(always_escalate, "normal", seed=2, minutes=DAY)
        for a in r.alerts:
            if a.cls in ("fp", "low"):
                self.assertEqual(a.outcome, "closed_rule")

    def test_severity_floor_high_never_deferred_or_closed(self):
        r = simulate(always_defer, "holiday", seed=3, minutes=DAY)
        for a in r.alerts:
            if a.cls == "high":
                self.assertEqual(a.deferrals, 0)
                self.assertIn(a.outcome, ("investigated", ""))

    def test_always_defer_lets_every_medium_alert_expire(self):
        r = simulate(always_defer, "normal", seed=4, minutes=DAY)
        for a in r.alerts:
            if a.cls == "med" and DAY - a.t > DEFAULTS["t_max"] + DEFAULTS["tick"]:
                self.assertEqual(a.outcome, "aged_out")
        m = metrics(r)
        self.assertEqual(m["missed_attacks"], sum(1 for a in r.alerts if a.cls == "med" and a.attack and a.outcome == "aged_out"))

    def test_always_escalate_never_lets_an_alert_expire(self):
        r = simulate(always_escalate, "holiday", seed=5, minutes=DAY)
        self.assertFalse(any(a.outcome == "aged_out" for a in r.alerts))

    def test_deferred_alerts_are_decided_again(self):
        # a policy that defers on first sight and escalates on the next offer
        def defer_once(alert, state):
            return "escalate" if alert.deferrals >= 1 else "defer"
        r = simulate(defer_once, "calm", seed=6, minutes=DAY)
        meds = [a for a in r.alerts if a.cls == "med" and a.outcome == "investigated"]
        self.assertTrue(meds)
        self.assertTrue(all(a.deferrals == 1 for a in meds))

    def test_no_new_alert_started_beyond_analysts_on_shift(self):
        r = simulate(always_escalate, "flood", seed=8, minutes=3 * DAY)
        self.assertLessEqual(r.max_busy_over_online, 1.0)

    def test_analyst_time_never_exceeds_what_the_shift_can_give(self):
        # one analyst, one week, 80% effort: at most 168 h * 0.8 of review work, however long the queue
        from sim import PROFILES
        week = 7 * DAY
        r = simulate(always_escalate, "holiday", seed=11, minutes=week)
        budget_h = sum(PROFILES["holiday"]["staff"](h) for h in range(week // 60)) * DEFAULTS["effort"]
        self.assertLessEqual(r.analyst_minutes / 60.0, budget_h + 1e-9)
        self.assertGreater(metrics(r)["pending_at_end"], 0)   # overload must leave alerts waiting, not vanish

    def test_policy_cannot_see_ground_truth(self):
        seen = []
        def peeking(alert, state):
            try:
                seen.append(alert.attack)
            except AttributeError:
                seen.append("blocked")
            return "escalate"
        simulate(peeking, "calm", seed=12, minutes=DAY)
        self.assertTrue(seen and all(x == "blocked" for x in seen))

    def test_attack_waits_are_never_negative(self):
        r = simulate(workload_aware(), "flood", seed=9, minutes=3 * DAY)
        self.assertTrue(all(a.start >= a.t for a in r.alerts if a.start >= 0))

    def test_workload_aware_defers_more_when_understaffed(self):
        calm = metrics(simulate(workload_aware(), "normal", seed=10, minutes=2 * DAY))
        busy = metrics(simulate(workload_aware(), "holiday", seed=10, minutes=2 * DAY))
        self.assertLess(busy["medium_investigated_share"], calm["medium_investigated_share"])


class QueueingTheory(unittest.TestCase):
    """Validation against an exact result (WP1.2 question 8): with Poisson arrivals, exponential service and c analysts
    all working one first-come queue, the mean wait before service is the Erlang C value Wq = C(c, a) / (c*mu - lam)."""

    @staticmethod
    def erlang_c_wait(lam, mu, c):
        import math
        a = lam / mu
        rho = a / c
        top = a ** c / math.factorial(c) / (1 - rho)
        p_wait = top / (sum(a ** k / math.factorial(k) for k in range(c)) + top)
        return p_wait / (c * mu - lam)

    def test_mean_wait_matches_erlang_c(self):
        lam, c, review, effort = 30.0, 8, 10.0, 0.8           # alerts/hour, analysts, mean review minutes, effort share
        mu = 60.0 / (review / effort)                         # services per analyst-hour (busy time = review / effort)
        prof = {"rate": lambda h: lam, "staff": lambda h: c}
        mix = {"fp": 0.0, "low": 0.0, "med": 0.0, "high": 1.0}   # every alert goes straight to the analyst queue
        waits = []
        for seed in range(3):
            r = simulate(always_escalate, prof, seed=seed, minutes=60 * DAY, class_mix=mix)
            waits += [a.start - a.t for a in r.alerts if a.start >= 0 and a.t > 2 * DAY]   # skip a 2-day warm-up
        sim_wq = sum(waits) / len(waits) / 60.0              # hours
        theory = self.erlang_c_wait(lam, mu, c)
        self.assertAlmostEqual(sim_wq, theory, delta=0.10 * theory,
                               msg=f"simulated Wq {sim_wq * 60:.2f} min vs Erlang C {theory * 60:.2f} min")
        print(f"  Erlang C check: simulated mean wait {sim_wq * 60:.2f} min, theory {theory * 60:.2f} min, rho {lam / (c * mu):.2f}")


if __name__ == "__main__":
    unittest.main()
