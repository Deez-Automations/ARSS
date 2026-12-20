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


def single(title, spl, earliest="-60m", precision=None):
    prec = f'<option name="numberPrecision">{precision}</option>' if precision else ""
    return f'<panel><single><title>{title}</title>{search(spl, earliest)}<option name="drilldown">none</option>{prec}</single></panel>'


def chart(title, spl, kind="column", extra=""):
    earliest = "-10m" if "timechart" in spl else "-60m"   # time charts show the last 10 minutes, so a 5-minute run fills the chart
    return (f'<panel><chart><title>{title}</title>{search(spl, earliest)}<option name="charting.chart">{kind}</option>'
            f'<option name="charting.legend.placement">bottom</option>{extra}</chart></panel>')


def table(title, spl, rows=15, wrap=True):
    return (f'<panel><table><title>{title}</title>{search(spl)}<option name="count">{rows}</option>'
            f'<option name="drilldown">none</option><option name="wrap">{"true" if wrap else "false"}</option></table></panel>')


def html(text):
    return f"<panel><html>{text}</html></panel>"


def dashboard(label, desc, rows):
    return (f'<dashboard version="1.1" theme="light"><label>{label}</label><description>{desc}</description>'
            + "".join(f"<row>{''.join(r)}</row>" for r in rows) + "</dashboard>")


A = f"index=arss sourcetype=arss:alert {RUN}"
DEC_ALL = f"index=arss sourcetype=arss:decision {RUN}"
WL_ALL = f"index=arss sourcetype=arss:workload {RUN}"
DEC = f"{DEC_ALL} policy=\"A+\""
WL = f"{WL_ALL} policy=\"A+\""
TRUTH = f"[search index=arss sourcetype=arss:truth {RUN} earliest=-24h | table alert_key true_positive]"
LATEST = f"{DEC_ALL} | stats latest(decision) as decision by policy alert_key | join type=left alert_key {TRUTH} | eval tp=tonumber(true_positive)"
OUTCOME = ("| eval outcome=case(tp==1 AND decision==\"escalate\",\"attack: sent\", tp==1 AND decision==\"defer\",\"attack: waiting\", "
           "tp==1 AND decision==\"closed_expired\",\"attack: expired\", tp==1,\"attack: closed by rule\", "
           "decision==\"escalate\",\"non-attack: sent\", true(),\"non-attack: kept away\")")
LABEL = ("| eval decision=case(decision==\"closed_false_positive\",\"closed (FP)\", decision==\"closed_low\",\"closed (low)\", "
         "decision==\"closed_expired\",\"expired\", true(), decision)")

SIEM = dashboard(
    "SIEM: live alert feed",
    "Alerts arriving in Splunk from the traffic generator: held-out GUIDE test-week alerts, replayed at 1 real second per simulated minute.",
    [
        [single("Alerts received", f"{A} | stats count"),
         single("Alerts in the last 10 seconds", f"{A} | stats count", "-10s"),
         single("Current phase", f"{A} | head 1 | table phase")],
        [chart("Alerts arriving (per 5 seconds)", f"{A} | timechart span=5s count as alerts")],
        [chart("Alerts by category (top 10)", f"{A} | stats count by category | sort - count | head 10", "bar"),
         table("Latest alerts", f"{A} | head 12 | eval time=strftime(_time, \"%H:%M:%S\") | table time seq category detector title mitre phase", 12, wrap=False)],
    ])

CONSOLE = dashboard(
    "ARSS: triage console (demo)",
    "What ARSS decided for each alert, and why. The panels show policy A+, the workload-aware rule; the last section compares it "
    "with policy A, the workload-blind rule, on the same alerts. The learned methods (contextual bandit, reinforcement learning) "
    "replace these rules in milestones 4 to 6.",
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
         single("Defer threshold now", f"{WL} | head 1 | table threshold", precision="0.00")],
        [chart("Decisions (per 5 seconds)", f"{DEC} {LABEL} | timechart span=5s count by decision", "column",
               '<option name="charting.chart.stackMode">stacked</option>'),
         chart("Workload: analysts' backlog and deferred queue", f"{WL} | timechart span=5s max(analyst_queue) as \"analysts' backlog\" max(deferred_queue) as deferred", "line")],
        [chart("Defer threshold and analyst utilisation", f"{WL} | timechart span=5s max(threshold) as threshold avg(utilisation) as utilisation", "line"),
         chart("Alert classes", f"{DEC} kind=first | stats count by class", "pie")],
        [table("Latest decisions on arrival: input, reasoning, decision",
               f"{DEC} kind=first | head 12 | eval time=strftime(_time, \"%H:%M:%S\"), \"P(TP)\"=p_tp | table time seq category \"P(TP)\" tier class analyst_queue threshold decision reason", 12)],
        [html("<p><b>Evaluation against the analysts' grades.</b> The grades come from GUIDE and are sent to Splunk separately; "
              "the ARSS engine never reads them. They are used here only to score the decisions.</p>")],
        [table("Outcome of every alert so far (A+)", f"{LATEST} | where policy=\"A+\" AND isnotnull(tp) {OUTCOME} | stats count by outcome | sort outcome", 8),
         single("Escalations that were real attacks (%)",
                f"{LATEST} | where policy=\"A+\" AND decision==\"escalate\" | stats avg(tp) as p | eval p=round(100*p,1) | table p", precision="0.0"),
         single("Real attacks sent to an analyst (%)",
                f"{LATEST} | where policy=\"A+\" AND tp==1 | eval sent=if(decision==\"escalate\",1,0) | stats avg(sent) as p | eval p=round(100*p,1) | table p", precision="0.0")],
        # ---------------------------------------------------------------- comparison
        [html("<h2>Comparison: A+ (workload-aware) vs A (workload-blind)</h2>"
              "<p>Both policies decide <b>the same alerts</b>, each in its own copy of the SOC with the same single analyst, because a decision changes "
              "how busy the analyst is. <b>A+</b> raises its threshold as the analyst's backlog grows (0.30 to 0.80); <b>A</b> always uses 0.50. "
              "The severity rules are the same for both, so they differ only on medium alerts. Scored against the analysts' grades, which neither policy reads.</p>"
              "<p><b>How to read it:</b> neither rule wins outright. A+ sends more alerts, so it catches more real attacks but uses more of the analyst's time; "
              "A sends fewer, so it is cheaper but misses more. They sit at different points of the same trade-off. The study therefore compares methods "
              "at matched security (the same missed attacks, then fewer analyst hours; WP1.6), and the learned methods aim to beat both.</p>")],
        [table("Side by side",
               f"{LATEST} | stats count as alerts sum(eval(if(decision==\"escalate\",1,0))) as \"sent to the analyst\" "
               "sum(eval(if(decision==\"escalate\" AND tp==1,1,0))) as \"real attacks sent\" "
               "sum(eval(if(tp==1 AND decision!=\"escalate\",1,0))) as \"real attacks not sent\" "
               "sum(eval(if(tp==0 AND decision==\"escalate\",1,0))) as \"non-attacks sent (wasted reviews)\" by policy "
               "| eval \"escalations that were real (%)\"=round(100*'real attacks sent'/'sent to the analyst',1) "
               f"| join type=left policy [search {WL_ALL} earliest=-60m | stats latest(analyst_minutes) as \"analyst minutes used\" max(max_backlog) as \"largest backlog\" by policy]", 2)],
        [chart("Analyst's backlog: A+ vs A", f"{WL_ALL} | timechart span=5s max(analyst_queue) by policy", "line"),
         chart("Defer threshold: A+ vs A", f"{WL_ALL} | timechart span=5s max(threshold) by policy", "line")],
        [chart("Alerts sent to the analyst so far: A+ vs A",
               f"{DEC_ALL} decision=escalate | timechart span=5s count by policy | rename \"A+\" as Aplus | accum Aplus | accum A | rename Aplus as \"A+\"", "line"),
         chart("Outcomes by policy", f"{LATEST} | where isnotnull(tp) {OUTCOME} | chart count over policy by outcome", "bar",
               '<option name="charting.chart.stackMode">stacked</option>')],
        [table("Where A and A+ decided differently (latest 12)",
               f"{DEC_ALL} kind=first | stats values(eval(policy.\": \".decision)) as decisions dc(decision) as n latest(p_tp) as \"P(TP)\" "
               "latest(category) as category by seq alert_key | where n>1 | sort - seq | head 12 | table seq category \"P(TP)\" decisions", 12)],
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
