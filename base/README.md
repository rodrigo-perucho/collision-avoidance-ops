# Base: daily OMM download

`download_omm.py` downloads the current OMM (JSON) of Sentinel-3A (NORAD 41335)
from CelesTrak and saves it as `~/data/two-days-ahead/omm/sentinel-3a/YYYY-MM-DD.json`
(UTC date). If today's file already exists it does nothing, so it is safe to run
several times a day. Raw data is never committed.

`run_daily.sh` runs it with the repo's virtual environment and appends the output
to `~/data/two-days-ahead/logs/download.log`.

## Scheduling on WSL

cron inside WSL only runs while the distribution is running and does not catch up
on missed runs. Windows Task Scheduler launches the script instead: every 3 hours
and at logon, with "start when available" so missed runs are made up. Only the
first successful run of each UTC day downloads anything.

Created from PowerShell:

    $action = New-ScheduledTaskAction -Execute "wsl.exe" -Argument "-d Ubuntu -u ropef -- /home/ropef/collision-avoidance-ops/base/run_daily.sh"
    $every3h = New-ScheduledTaskTrigger -Once -At "14:30" -RepetitionInterval (New-TimeSpan -Hours 3)
    $atLogon = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
    $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
    Register-ScheduledTask -TaskName "CollisionAvoidance-OMM-download" -Action $action -Trigger $every3h,$atLogon -Settings $settings

Equivalent cron line on a regular Linux server:

    0 */3 * * * /home/ropef/collision-avoidance-ops/base/run_daily.sh

## Known limitation

CelesTrak only serves the current element set. If the laptop is off for a whole
UTC day, that day is lost.
