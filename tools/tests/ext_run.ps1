# Lance les scripts du décor extérieur, seulement si aucun autre éditeur ou empaquetage ne tourne.
# -Scripts : noms des scripts à jouer dans l'ordre. -Shot : capture ensuite avec rendu.
param([string[]]$Scripts = @(), [switch]$Shot, [string]$ShotScript = 'ext_shot.py')
function Test-Busy { Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'UnrealEditor-Cmd.exe' -or ($_.Name -eq 'UnrealEditor.exe' -and $_.CommandLine) -or ($_.Name -match '^(cmd|dotnet)\.exe$' -and $_.CommandLine -match 'RunUAT|BuildCookRun') } }
$tmp = "$env:TEMP\lockdown_s4"
foreach ($s in $Scripts) {
  if (Test-Busy) { "OCCUPE avant $s"; return }
  Copy-Item "$PSScriptRoot\$s" $tmp
  "== $s"
  & "$PSScriptRoot\run.ps1" -Script $s | Select-String "LK |LogPython: Error|Traceback"
}
if ($Shot) {
  if (Test-Busy) { "OCCUPE avant capture"; return }
  Copy-Item "$PSScriptRoot\$ShotScript" $tmp
  $log = "$tmp\ext_shot.log"
  $p = Start-Process "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" -ArgumentList "`"C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\LockdownExe.uproject`" -ExecutePythonScript=`"$tmp\$ShotScript`" -EnablePlugins=PythonScriptPlugin -unattended -nosound -nosplash -nop4 `"-abslog=$log`"" -PassThru
  if (-not $p.WaitForExit(420000)) { Stop-Process -Id $p.Id -Force; "timeout" }
  Get-Content $log | Select-String "LogPython: (LK|Error)" | Select-Object -Last 6
}
