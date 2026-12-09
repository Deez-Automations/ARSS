# WP1.2 measurements — results

- `guide_volumes.py` → `guide_volumes.json`: per-organisation alert volumes and hourly burstiness in GUIDE over 3–17 June 2024 (5,676 organisations).
  - Alerts per organisation per day: median 0.71, 99th percentile 446, maximum about 24,650.
  - Hourly variance ÷ mean: median 4.9 (a Poisson stream gives 1). 62.2% of alerts belong to multi-alert incidents.
- `../p3_simulator/validate_erlang.py` → `../p3_simulator/erlang_validation.json`: the simulator against Erlang C over 10 seeds × 60 simulated days. Theory lies inside the simulator's 95% interval at load 0.78 (2.99 vs. 2.93 min) and 0.90 (10.96 vs. 10.64 min). The same check runs as a unit test (`test_sim.py`, now 12 tests).

The full write-up, parameter table and profiles are in `docs/research/WP1.2_SOC_Simulation_Grounding.md`.
