"""Baseline policies for medium-severity alerts (WP1.5 §4 and §6). A policy is a function (alert, state) -> "escalate" | "defer".

Thresholds are placeholders [ASSUMPTION]; in the study they are tuned on training scenarios only.
"""


def static_threshold(theta=0.5):
    """Baseline A: a fixed cut-off on the risk score; ignores the workload."""
    def policy(alert, state):
        return "escalate" if alert.risk >= theta else "defer"
    policy.__name__ = f"A_static({theta})"
    return policy


def workload_aware(theta_low=0.3, theta_high=0.8, b_normal=2, b_threshold=12):
    """Baseline A+: the cut-off rises linearly with the analyst backlog, from theta_low at the
    'normal' backlog to theta_high at the 'threshold' backlog (the construct of Shah et al. 2018-2022)."""
    def policy(alert, state):
        b = state.analyst_queue
        frac = min(max((b - b_normal) / (b_threshold - b_normal), 0.0), 1.0)
        return "escalate" if alert.risk >= theta_low + frac * (theta_high - theta_low) else "defer"
    policy.__name__ = f"A+_workload({theta_low}-{theta_high})"
    return policy


def always_escalate(alert, state):
    """Reference point on the trade-off curve (WP1.3 §2, Q5)."""
    return "escalate"


def always_defer(alert, state):
    """Reference point on the trade-off curve: every medium alert waits until it expires."""
    return "defer"
