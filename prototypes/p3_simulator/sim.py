"""P3: a minimal discrete-event simulation of a SOC, for the ARSS feasibility prototype.

Standard library only. It implements the rules fixed in WP1.5 (section 0) and the costs in WP1.3:
  * four alert classes: false positive and low are closed by rule, high is always escalated,
    medium is decided by the policy (Escalate or Defer);
  * a deferred alert waits in a deferred queue and is offered to the policy again every TICK minutes;
  * a deferred alert older than T_MAX is closed by a fixed rule, and counts as a miss if it was an attack;
  * analysts work shifts and take escalated alerts from their queue (high severity first, then first come);
  * costs in analyst-hours: review time, delay of attacks until an analyst starts, misses.

Every number in PROFILES and DEFAULTS is a placeholder marked [ASSUMPTION] until WP1.2 sources it.
Alert content is synthetic here; P2 will replace it with alerts built from GUIDE.
"""
import heapq
import random
from dataclasses import dataclass, field

DEFAULTS = {
    "minutes": 7 * 24 * 60,          # simulated horizon [ASSUMPTION]
    "tick": 5.0,                     # minutes between re-offers of the deferred queue (WP1.5 §0) [ASSUMPTION]
    "t_max": 240.0,                  # minutes a deferred alert may wait (WP1.5 §0: 4 h, from Shah et al.)
    "effort": 0.8,                   # share of an analyst's time on alerts (Shah et al.; Jalalvand et al.)
    "class_mix": {"fp": 0.30, "low": 0.30, "med": 0.30, "high": 0.10},   # [ASSUMPTION]
    "p_attack": {"med": 0.5, "high": 0.9},                                # [ASSUMPTION]
    "review_min": {"med": 4.0, "high": 10.0},   # mean review minutes [ASSUMPTION; literature spans 15 s to minutes]
    "severity_weight": {"med": 1.0, "high": 3.0},                         # WP1.3 sweep value [ASSUMPTION]
}

# Alerts per hour that reach ARSS after the SIEM's own filtering, and analysts on shift by hour. [ASSUMPTION]
PROFILES = {
    "calm":    {"rate": lambda h: 20.0, "staff": lambda h: 3 if 8 <= h % 24 < 20 else 2},
    "normal":  {"rate": lambda h: 40.0, "staff": lambda h: 3 if 8 <= h % 24 < 20 else 2},
    "holiday": {"rate": lambda h: 40.0, "staff": lambda h: 1},
    "flood":   {"rate": lambda h: 160.0 if 50 <= h < 56 else 40.0, "staff": lambda h: 3 if 8 <= h % 24 < 20 else 2},
}


@dataclass
class Alert:
    id: int
    t: float                 # arrival time, minutes
    cls: str                 # fp | low | med | high
    attack: bool             # ground truth: a real attack that matters
    risk: float              # the alert model's risk score in [0, 1] (synthetic here)
    review: float            # minutes of analyst time if investigated
    outcome: str = ""        # closed_rule | aged_out | investigated
    start: float = -1.0      # when an analyst started on it
    deferrals: int = 0


class AlertView:
    """What a policy may see about an alert (WP1.6 leakage checklist): never the ground truth (attack) or the outcome.
    Reading any other attribute raises, so a policy cannot accidentally use what it would not have at decision time."""
    __slots__ = ("_a",)
    VISIBLE = ("id", "t", "cls", "risk", "review", "deferrals")

    def __init__(self, alert):
        object.__setattr__(self, "_a", alert)

    def __getattr__(self, name):
        if name in AlertView.VISIBLE:
            return getattr(object.__getattribute__(self, "_a"), name)
        raise AttributeError(f"policy may not read '{name}' at decision time")

    def __setattr__(self, name, value):
        raise AttributeError("policy may not modify the alert")


@dataclass
class State:
    """What a policy may see: the six workload signals of the README plus the two queues."""
    now: float
    arrivals_last_hour: int
    arrivals_prev_hour: int
    capacity_per_hour: float
    analyst_queue: int
    analyst_queue_oldest: float
    deferred_queue: int
    analysts_online: int
    busy: int

    @property
    def utilisation(self):
        return self.busy / self.analysts_online if self.analysts_online else 1.0


@dataclass
class Result:
    alerts: list = field(default_factory=list)
    analyst_minutes: float = 0.0
    max_analyst_queue: int = 0
    max_deferred_queue: int = 0
    max_busy_over_online: float = 0.0   # measured right after each new assignment
    events: int = 0


def simulate(policy, profile, seed=0, **overrides):
    cfg = {**DEFAULTS, **overrides}
    prof = PROFILES[profile] if isinstance(profile, str) else profile
    rng = random.Random(seed)
    res = Result()
    ev, seq = [], 0

    def push(t, kind, payload=None):
        nonlocal seq
        heapq.heappush(ev, (t, seq, kind, payload)); seq += 1

    # arrivals: a Poisson process whose rate is constant within each hour (thinning-free, hour by hour)
    t, n = 0.0, 0
    while t < cfg["minutes"]:
        rate = prof["rate"](int(t // 60)) / 60.0
        t += rng.expovariate(rate) if rate > 0 else 60.0
        if t >= cfg["minutes"]:
            break
        cls = rng.choices(list(cfg["class_mix"]), weights=list(cfg["class_mix"].values()))[0]
        attack = cls in ("med", "high") and rng.random() < cfg["p_attack"][cls]
        risk = rng.betavariate(4, 2) if attack else rng.betavariate(2, 4)
        review = rng.expovariate(1.0 / cfg["review_min"][cls]) if cls in cfg["review_min"] else 0.0
        a = Alert(n, t, cls, attack, risk, review); n += 1
        res.alerts.append(a)
        push(t, "arrive", a)
    tk = cfg["tick"]
    while tk < cfg["minutes"]:
        push(tk, "tick"); tk += cfg["tick"]

    high_q, med_q, deferred = [], [], []    # analyst queue: high first, then medium, each first come first served
    busy_until = []                         # one entry per busy analyst
    arrival_times = []

    def online(now):
        return prof["staff"](int(now // 60))

    def capacity(now):
        mean = sum(cfg["review_min"][c] * cfg["class_mix"][c] for c in cfg["review_min"]) / sum(cfg["class_mix"][c] for c in cfg["review_min"])
        return online(now) * cfg["effort"] * 60.0 / mean

    def state(now):
        last = sum(1 for x in arrival_times if now - 60 <= x <= now)
        prev = sum(1 for x in arrival_times if now - 120 <= x < now - 60)
        q = high_q + med_q
        return State(now, last, prev, capacity(now), len(q), max((now - a.t for a in q), default=0.0),
                     len(deferred), online(now), len(busy_until))

    def dispatch(now):
        busy_until[:] = [b for b in busy_until if b > now]
        # an analyst gives cfg["effort"] of the hour to alerts: modelled as a longer effective review time
        while len(busy_until) < online(now) and (high_q or med_q):
            a = (high_q or med_q).pop(0)
            a.start, a.outcome = now, "investigated"
            res.analyst_minutes += min(a.review, (cfg["minutes"] - now) * cfg["effort"])   # only work done before the horizon
            done = now + a.review / cfg["effort"]
            busy_until.append(done)
            push(done, "free")
            # invariant: a new alert is only started while fewer analysts are busy than are on shift
            # (an analyst whose shift ends finishes the alert in hand, so busy may briefly exceed online)
            res.max_busy_over_online = max(res.max_busy_over_online, len(busy_until) / max(online(now), 1))

    def escalate(a):
        (high_q if a.cls == "high" else med_q).append(a)

    while ev:
        now, _, kind, a = heapq.heappop(ev)
        if now > cfg["minutes"]:
            break                                              # the clock stops at the horizon; queued alerts stay pending
        res.events += 1
        if kind == "arrive":
            arrival_times.append(now)
            arrival_times[:] = [x for x in arrival_times if now - x <= 120]
            if a.cls in ("fp", "low"):
                a.outcome = "closed_rule"                      # fixed rule; low is also logged
            elif a.cls == "high":
                escalate(a)                                    # severity floor
            elif policy(AlertView(a), state(now)) == "escalate":
                escalate(a)
            else:
                a.deferrals += 1
                deferred.append(a)
        elif kind == "tick":
            keep = []
            for d in deferred:
                if now - d.t > cfg["t_max"]:
                    d.outcome = "aged_out"                     # fixed, logged rule
                elif policy(AlertView(d), state(now)) == "escalate":
                    escalate(d)
                else:
                    d.deferrals += 1
                    keep.append(d)
            deferred[:] = keep
        dispatch(now)
        res.max_analyst_queue = max(res.max_analyst_queue, len(high_q) + len(med_q))
        res.max_deferred_queue = max(res.max_deferred_queue, len(deferred))
    return res


def metrics(res, lam_miss=1000.0, lam_delay=1.0, cfg=None):
    """Security and workload reported separately, plus the WP1.3 total cost J in analyst-hours."""
    cfg = {**DEFAULTS, **(cfg or {})}
    w = cfg["severity_weight"]
    med = [a for a in res.alerts if a.cls == "med"]
    attacks = [a for a in res.alerts if a.attack]
    missed = [a for a in attacks if a.outcome == "aged_out"]
    started = [a for a in attacks if a.start >= 0]
    delay_h = sum((a.start - a.t) / 60.0 * w[a.cls] for a in started)
    j = res.analyst_minutes / 60.0 + lam_delay * delay_h + lam_miss * sum(w[a.cls] for a in missed)
    return {
        "alerts": len(res.alerts), "medium": len(med), "attacks": len(attacks),
        "missed_attacks": len(missed), "missed_high": sum(1 for a in missed if a.cls == "high"),
        "analyst_hours": round(res.analyst_minutes / 60.0, 1),
        "mean_attack_wait_min": round(sum(a.start - a.t for a in started) / len(started), 1) if started else 0.0,
        "medium_investigated_share": round(sum(1 for a in med if a.outcome == "investigated") / len(med), 3) if med else 0.0,
        "pending_at_end": sum(1 for a in res.alerts if a.outcome == ""),
        "attacks_pending_at_end": sum(1 for a in attacks if a.outcome == ""),
        "max_analyst_queue": res.max_analyst_queue, "max_deferred_queue": res.max_deferred_queue,
        "cost_J": round(j, 1),
    }
