# ARSS live demo: opens the two Splunk dashboards and a terminal with the ARSS engine (left) and the SIEM traffic (right).
# Run:  powershell -ExecutionPolicy Bypass -File prototypes\demo\start_demo.ps1
# Then log in to Splunk if asked, and press Enter in the right-hand (traffic) pane to start.
$py   = 'C:\Users\DEEZ\.venvs\arss\Scripts\python.exe'
$demo = Split-Path -Parent $MyInvocation.MyCommand.Path

& $py -I -X utf8 (Join-Path $demo 'splunk_dashboards.py')

Start-Process 'http://127.0.0.1:8000/app/search/arss_siem_live'
Start-Sleep -Seconds 1
Start-Process 'http://127.0.0.1:8000/app/search/arss_triage_console'

$engine  = Join-Path $demo 'arss_engine.py'
$traffic = Join-Path $demo 'traffic.py'
$argLine = "-w new new-tab --title `"ARSS engine`" powershell.exe -NoExit -Command `"& '$py' -I -X utf8 '$engine'`" " +
           "; split-pane -V --title `"SIEM traffic`" powershell.exe -NoExit -Command `"& '$py' -I -X utf8 '$traffic'`""
Start-Process -FilePath 'wt.exe' -ArgumentList $argLine
