"""WP1.2 question 8: validate the simulator against Erlang C at two loads, over 10 seeds, with a 95% interval.

    python -I prototypes/p3_simulator/validate_erlang.py
"""
import json, math, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sim import simulate          # noqa: E402
from policies import always_escalate   # noqa: E402

DAY = 1440


def erlang_c_wait(lam, mu, c):
    a = lam / mu; rho = a / c
    top = a ** c / math.factorial(c) / (1 - rho)
    return top / (sum(a ** k / math.factorial(k) for k in range(c)) + top) / (c * mu - lam)


out = []
for lam in (30.0, 34.56):                     # rho 0.78 and 0.90 with c = 8, review 10 min, effort 0.8
    c, review, effort = 8, 10.0, 0.8
    mu = 60.0 / (review / effort)
    prof = {"rate": lambda h, lam=lam: lam, "staff": lambda h: c}
    per_seed = []
    for seed in range(10):
        r = simulate(always_escalate, prof, seed=seed, minutes=60 * DAY, class_mix={"fp": 0, "low": 0, "med": 0, "high": 1})
        w = [a.start - a.t for a in r.alerts if a.start >= 0 and a.t > 2 * DAY]
        per_seed.append(sum(w) / len(w))
    m, sd = statistics.mean(per_seed), statistics.stdev(per_seed)
    half = 2.262 * sd / math.sqrt(len(per_seed))   # t(0.975, 9)
    th = erlang_c_wait(lam, mu, c) * 60
    out.append({"rho": round(lam / (c * mu), 2), "erlang_c_min": round(th, 2), "simulated_mean_min": round(m, 2),
                "ci95_min": [round(m - half, 2), round(m + half, 2)], "theory_inside_ci": m - half <= th <= m + half,
                "relative_difference": round((m - th) / th, 3)})
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "erlang_validation.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
