"""WP1.6 task 3: pilot estimate of how much paired differences between methods vary across seeds, and the number of
seeds that implies. Runs baselines A and A+ on the same seeds (common random numbers) in P3, configured as close to
WP1.2 as P3 currently allows. P3 has no bursty incident arrivals or disruptions yet, so variance is underestimated:
the seed count is re-estimated in M3 on separate pilot seeds before any evaluation run.

    python -I prototypes/wp16_power/power_pilot.py [seeds]
"""
import json, math, statistics, sys
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p3_simulator"))
from sim import simulate, metrics      # noqa: E402
from policies import static_threshold, workload_aware   # noqa: E402

SEEDS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
DAYS = 14
WP12 = dict(minutes=DAYS * 1440,
            class_mix={"fp": 0.241, "low": 0.0086, "med": 0.743, "high": 0.0077},      # WP1.4 measured
            p_attack={"med": 0.314, "high": 0.828},                                    # WP1.4 measured
            review_min={"med": 3.0, "high": 5.25})                                     # WP1.2 rows 6-7
def shifts(day, evening, night):
    return lambda h: day if 8 <= h % 24 < 16 else evening if 16 <= h % 24 < 24 else night
PROFILES = {"nominal": {"rate": lambda h: 1000 / 24, "staff": shifts(3, 3, 2)},
            "holiday": {"rate": lambda h: 1000 / 24, "staff": shifts(2, 1, 1)}}   # half of 3/3/2, rounded to whole analysts

def high_wait(r):
    w = [a.start - a.t for a in r.alerts if a.cls == "high" and a.attack and a.start >= 0]
    return sum(w) / len(w) if w else 0.0

out = {"seeds": SEEDS, "days": DAYS, "profiles": {}}
z = NormalDist().inv_cdf
alpha_holm_worst = 0.05 / 12           # one-sided, 12 confirmatory hypotheses (WP1.6 §2)
za, zb = z(1 - alpha_holm_worst), z(0.80)
for prof, spec in PROFILES.items():
    rows = []
    for s in range(SEEDS):
        a = simulate(static_threshold(0.5), spec, seed=1000 + s, **WP12)
        b = simulate(workload_aware(), spec, seed=1000 + s, **WP12)
        ma, mb = metrics(a), metrics(b)
        rows.append({"hours_A": ma["analyst_hours"], "hours_Aplus": mb["analyst_hours"],
                     "missed_A": ma["missed_attacks"], "missed_Aplus": mb["missed_attacks"],
                     "highwait_A": high_wait(a), "highwait_Aplus": high_wait(b)})
    res = {}
    for k, label in (("hours", "analyst hours"), ("missed", "missed attacks"), ("highwait", "high-severity attack wait (min)")):
        d = [r[f"{k}_Aplus"] - r[f"{k}_A"] for r in rows]
        base = statistics.mean(r[f"{k}_A"] for r in rows)
        sd = statistics.stdev(d)
        # seeds needed to detect (or bound) a difference of 5% and 10% of the baseline mean, power 0.8
        need = {f"{int(p * 100)}%": (math.ceil(((za + zb) * sd / (p * base)) ** 2) if base and sd else None) for p in (0.05, 0.10)}
        res[label] = {"baseline_mean": round(base, 2), "mean_paired_difference": round(statistics.mean(d), 2),
                      "sd_paired_difference": round(sd, 3), "sd_over_baseline": round(sd / base, 4) if base else None,
                      "seeds_needed_for_difference_of": need}
    out["profiles"][prof] = res
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "power_pilot.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
