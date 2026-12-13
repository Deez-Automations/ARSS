"""Demo: create (or update) the two Splunk dashboards used in the live demo.

    python -I -X utf8 prototypes/demo/splunk_dashboards.py

  arss_siem_live        the SIEM view: alerts arriving, by category, the latest alerts
  arss_triage_console   ARSS: what it decided and why, the team's workload, and an evaluation row that compares
                        decisions with the analysts' grades (the grades are never read by the ARSS engine)
Every panel follows the most recent demo run and refreshes every 5 seconds.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "prototypes" / "p5_splunk_roundtrip"))
import roundtrip as sp  # noqa: E402

RUN = "[search index=arss sourcetype=arss:alert run_id=demo-* earliest=-24h | head 1 | table run_id]"


def search(spl, earliest="-60m"):
    return (f"<search><query><![CDATA[{spl}]]></query><earliest>{earliest}</earliest><latest>now</latest>"
            "<refresh>5s</refresh><refreshType>delay</refreshType></search>")


def single(title, spl, earliest="-60m"):
    return f'<panel><single><title>{title}</title>{search(spl, earliest)}<option name="drilldown">none</option></single></panel>'


def chart(title, spl, kind="column", extra=""):
    return (f'<panel><chart><title>{title}</title>{search(spl)}<option name="charting.chart">{kind}</option>'
            f'<option name="charting.legend.placement">bottom</option>{extra}</chart></panel>')


def table(title, spl, rows=15):
    return (f'<panel><table><title>{title}</title>{search(spl)}<option name="count">{rows}</option>'
            '<option name="drilldown">none</option><option name="wrap">true</option></table></panel>')


def html(text):
    return f"<panel><html>{text}</html></panel>"


def dashboard(label, desc, rows):
    return (f'<dashboard version="1.1" theme="light"><label>{label}</label><description>{desc}</description>'
            + "".join(f"<row>{''.join(r)}</row>" for r in rows) + "</dashboard>")


A = f"index=arss sourcetype=arss:alert {RUN}"
DEC = f"index=arss sourcetype=arss:decision {RUN}"
WL = f"index=arss sourcetype=arss:workload {RUN}"

SIEM = dashboard(
    "SIEM: live alert feed",
    "Alerts arriving in Splunk from the traffic generator: held-out GUIDE test-week alerts, replayed at 1 real second per simulated minute.",
    [
        [single("Alerts received", f"{A} | stats count"),
         single("Alerts in the last 10 seconds", f"{A} | stats count", "-10s"),
         single("Current phase", f"{A} | head 1 | table phase")],
        [chart("Alerts arriving (per 5 seconds)", f"{A} | timechart span=5s count as alerts")],
        [chart("Alerts by category", f"{A} | stats count by category | sort - count", "bar"),
         table("Latest alerts", f"{A} | head 15 | table _time seq category detector title mitre n_evidence phase", 15)],
    ])

CONSOLE = dashboard(
    "ARSS: triage console (demo)",
    "What ARSS decided for each alert, and why. Triage policy in this demo: baseline A+, the workload-aware rule; "
    "the learned methods (contextual bandit, reinforcement learning) replace it in milestones 4 to 6.",
    [
        [html("<p><b>Pipeline per alert:</b> 2 Understand: the trained alert model gives P(TP), how likely the alert is real; "
              "the category gives the severity tier. 3 Severity rules: P(TP) &lt; 0.05 closed; high tier and P(TP) &#8805; 0.5 straight to an analyst; "
              "low tier closed and logged. 4 Triage (medium only): escalate if P(TP) is above a threshold that rises with the analysts' backlog, "
              "otherwise defer; deferred alerts are offered again every 5 minutes and closed after 4 hours. "
              "5 Update: a simulated analyst works through the queue. Scenario: an understaffed holiday night shift (1 analyst instead of 2, WP1.2), hit by an alert flood.</p>")],
        [single("Alerts triaged", f"{DEC} kind=first | stats count"),
         single("Sent to an analyst", f"{DEC} decision=escalate | stats count"),
         single("Waiting (deferred)", f"{WL} | head 1 | table deferred_queue"),
         single("Analysts' backlog", f"{WL} | head 1 | table analyst_queue"),
         single("Defer threshold now", f"{WL} | head 1 | table threshold")],
        [chart("Decisions (per 5 seconds)", f"{DEC} | timechart span=5s count by decision", "column",
               '<option name="charting.chart.stackMode">stacked</option>'),
         chart("Workload: analysts' backlog and deferred queue", f"{WL} | timechart span=5s max(analyst_queue) as \"analysts' backlog\" max(deferred_queue) as deferred", "line")],
        [chart("Defer threshold and analyst utilisation", f"{WL} | timechart span=5s max(threshold) as threshold avg(utilisation) as utilisation", "line"),
         chart("Alert classes", f"{DEC} kind=first | stats count by class", "pie")],
        [table("Latest decisions: input, reasoning, decision",
               f"{DEC} | head 20 | eval \"P(TP)\"=p_tp | table _time seq kind category \"P(TP)\" tier class analyst_queue threshold decision reason", 20)],
        [html("<p><b>Evaluation against the analysts' grades.</b> The grades come from GUIDE and are sent to Splunk separately; "
              "the ARSS engine never reads them. They are used here only to score the decisions.</p>")],
        [table("Outcome of every alert so far",
               f"index=arss (sourcetype=arss:decision OR sourcetype=arss:truth) {RUN} "
               "| stats latest(decision) as decision max(true_positive) as tp by alert_key | where isnotnull(decision) AND isnotnull(tp) "
               "| eval outcome=case(tp==1 AND decision==\"escalate\",\"real attack: sent to an analyst\", "
               "tp==1 AND decision==\"defer\",\"real attack: still waiting\", tp==1,\"real attack: closed (\".decision.\")\", "
               "decision==\"escalate\",\"not an attack: sent to an analyst\", true(),\"not an attack: kept from the analysts\") "
               "| stats count by outcome | sort outcome", 8),
         single("Escalations that were real attacks (%)",
                f"index=arss (sourcetype=arss:decision OR sourcetype=arss:truth) {RUN} "
                "| stats latest(decision) as decision max(true_positive) as tp by alert_key | where decision==\"escalate\" "
                "| stats avg(tp) as p | eval p=round(100*p,1) | table p"),
         single("Real attacks sent to an analyst (%)",
                f"index=arss (sourcetype=arss:decision OR sourcetype=arss:truth) {RUN} "
                "| stats latest(decision) as decision max(true_positive) as tp by alert_key | where tp==1 AND isnotnull(decision) "
                "| eval sent=if(decision==\"escalate\",1,0) | stats avg(sent) as p | eval p=round(100*p,1) | table p")],
    ])


def put(name, xml):
    base = f"/servicesNS/{sp.USER}/search/data/ui/views"
    st, _ = sp.mgmt(f"{base}/{name}")
    if st == 404:
        st, _ = sp.mgmt(base, {"name": name, "eai:data": xml})
    else:
        st, _ = sp.mgmt(f"{base}/{name}", {"eai:data": xml})
    print(f"  {name}: HTTP {st}")
    return st


if __name__ == "__main__":
    ok = all(put(n, x) in (200, 201) for n, x in (("arss_siem_live", SIEM), ("arss_triage_console", CONSOLE)))
    print("  dashboards ready" if ok else "  a dashboard could not be saved")
    sys.exit(0 if ok else 1)
