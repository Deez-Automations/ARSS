"""P5: Splunk round trip. Alert into Splunk, read it back by search, decide, write the decision back as an event.

    python -I prototypes/p5_splunk_roundtrip/roundtrip.py <alerts.csv.gz from P2> <output.json> [n_alerts]

Standard library only. Credentials come from C:\\Users\\DEEZ\\.arss\\splunk.env (outside the repo; never printed).
Endpoints follow Splunk's "Use cURL to manage HTTP Event Collector tokens, events, and services" guide:
  management (8089): /servicesNS/<user>/splunk_httpinput/data/inputs/http[/http/enable], /services/data/indexes,
                     /services/search/jobs (oneshot)
  HEC (8088):        /services/collector/event with "Authorization: Splunk <token>"
TLS is verified against Splunk's own CA (etc/auth/ca.pem); hostname checking is off because Splunk's default
certificate is not issued for 127.0.0.1, and Python's strict X.509 mode is off because Splunk's self-generated
CA lacks extensions that mode requires.

What it measures (facts for the PRDS): HEC ingest throughput, time until sent alerts are searchable, search
round-trip time, and time until decision events written back are searchable and joined to their alerts.
Alerts sent to Splunk carry no ground-truth grade: a real SIEM would not have it.
"""
import base64, csv, gzip, json, ssl, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path

ENV = Path(r"C:\Users\DEEZ\.arss\splunk.env")
CA = r"D:\Program Files\Splunk\etc\auth\ca.pem"
MGMT, HEC = "https://127.0.0.1:8089", "https://127.0.0.1:8088"
INDEX, TOKEN_NAME = "arss", "arss"


def ctx():
    c = ssl.create_default_context(cafile=CA)
    c.check_hostname = False
    c.verify_flags &= ~ssl.VERIFY_X509_STRICT
    return c


CTX = ctx()
env = dict(l.strip().split("=", 1) for l in ENV.read_text(encoding="ascii").splitlines() if "=" in l)
USER = env["SPLUNK_USER"]
BASIC = "Basic " + base64.b64encode(f"{USER}:{env['SPLUNK_PASSWORD']}".encode()).decode()


def mgmt(path, data=None, method=None):
    body = urllib.parse.urlencode({**(data or {}), "output_mode": "json"}).encode() if data is not None else None
    url = MGMT + path + ("" if data is not None else ("&" if "?" in path else "?") + "output_mode=json")
    req = urllib.request.Request(url, data=body, method=method, headers={"Authorization": BASIC})
    try:
        with urllib.request.urlopen(req, context=CTX, timeout=60) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None


def hec(token, events):
    body = "".join(json.dumps(e) for e in events).encode()
    req = urllib.request.Request(HEC + "/services/collector/event", data=body, headers={"Authorization": "Splunk " + token})
    with urllib.request.urlopen(req, context=CTX, timeout=60) as r:
        return json.load(r)


def oneshot(spl):
    st, d = mgmt("/services/search/jobs", {"search": spl, "exec_mode": "oneshot", "count": 0})
    assert st == 200, f"search failed with HTTP {st}"
    return d.get("results", [])


def setup():
    if mgmt(f"/services/data/indexes/{INDEX}")[0] == 404:
        st, _ = mgmt("/services/data/indexes", {"name": INDEX})
        assert st in (200, 201), f"could not create index ({st})"
    base = f"/servicesNS/{USER}/splunk_httpinput/data/inputs/http"
    st, _ = mgmt(base + "/http/enable", {})
    assert st == 200, f"could not enable HEC ({st})"
    st, d = mgmt(f"{base}/{TOKEN_NAME}")
    if st == 404:
        st, d = mgmt(base, {"name": TOKEN_NAME, "index": INDEX, "indexes": INDEX})
        assert st in (200, 201), f"could not create token ({st})"
    return d["entry"][0]["content"]["token"]


def load_alerts(path, n):
    """Category true-positive rates from the training side (a crude risk score), and the first n test alerts."""
    tp, tot, test = {}, {}, []
    with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["split"] == "train":
                tot[row["category"]] = tot.get(row["category"], 0) + 1
                tp[row["category"]] = tp.get(row["category"], 0) + int(row["true_positive"])
            elif row["split"] == "test" and len(test) < n:
                test.append(row)
    rate = {c: tp[c] / tot[c] for c in tot}
    return rate, test


def wait_until(spl, expected, limit=120):
    t0, got = time.perf_counter(), 0
    while time.perf_counter() - t0 < limit:
        rows = oneshot(spl)
        got = int(rows[0]["count"]) if rows else 0
        if got >= expected:
            return time.perf_counter() - t0, got
        time.sleep(0.25)
    return None, got


def main(src, out, n):
    token = setup()
    rate, alerts = load_alerts(src, n)
    run = uuid.uuid4().hex[:12]
    events = [{"time": time.time(), "index": INDEX, "sourcetype": "arss:alert",
               "event": {"run_id": run, "alert_key": f"{a['OrgId']}-{a['IncidentId']}-{a['AlertId']}", "category": a["category"],
                         "detector": a["detector"], "title": a["title"], "mitre": a["mitre"], "n_evidence": int(a["n_evidence"]),
                         "guide_time": a["time"]}} for a in alerts]
    t0 = time.perf_counter(); r = hec(token, events); t_send = time.perf_counter() - t0
    assert r.get("code") == 0, r
    t_ingest, got = wait_until(f"search index={INDEX} sourcetype=arss:alert run_id={run} | stats count", len(events))

    t0 = time.perf_counter()
    rows = oneshot(f"search index={INDEX} sourcetype=arss:alert run_id={run} | table alert_key category")
    t_read = time.perf_counter() - t0
    decisions = []
    for row in rows:
        risk = rate.get(row["category"], 0.0)
        decisions.append({"time": time.time(), "index": INDEX, "sourcetype": "arss:decision",
                          "event": {"run_id": run, "alert_key": row["alert_key"], "decision": "escalate" if risk >= 0.5 else "defer",
                                    "risk": round(risk, 3), "policy": "A_static(0.5) on category rate (placeholder)"}})
    t0 = time.perf_counter(); r = hec(token, decisions); t_write = time.perf_counter() - t0
    assert r.get("code") == 0, r
    t_dec, got_dec = wait_until(f"search index={INDEX} sourcetype=arss:decision run_id={run} | stats count", len(decisions))
    joined = oneshot(f"search index={INDEX} run_id={run} | stats dc(sourcetype) as kinds by alert_key | where kinds=2 | stats count")
    by_decision = oneshot(f"search index={INDEX} sourcetype=arss:decision run_id={run} | stats count by decision")

    st, info = mgmt("/services/server/info")
    c = info["entry"][0]["content"]
    res = {"splunk_version": c.get("version"), "build": c.get("build"), "license": c.get("activeLicenseGroup"),
           "run_id": run, "alerts_sent": len(events), "alerts_found": got, "decisions_written": len(decisions),
           "decisions_found": got_dec, "alerts_joined_to_decisions": int(joined[0]["count"]) if joined else 0,
           "decisions": {d["decision"]: int(d["count"]) for d in by_decision},
           "seconds": {"hec_send_alerts": round(t_send, 3), "alerts_searchable_after": round(t_ingest, 2) if t_ingest else None,
                       "search_read_back": round(t_read, 3), "hec_send_decisions": round(t_write, 3),
                       "decisions_searchable_after": round(t_dec, 2) if t_dec else None},
           "hec_events_per_second": round(len(events) / t_send)}
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 200)
