param([string]$Sc)
$env:LOCK_AUTHOR="$env:TEMP\lockdown_author_58";$env:SC=$Sc
$log="$env:TEMP\lockdown_s4\uishot_$Sc.log"
$p=Start-Process "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" -ArgumentList "`"C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\LockdownExe.uproject`" -ExecutePythonScript=`"$env:TEMP\lockdown_s4\ui_shot.py`" -EnablePlugins=PythonScriptPlugin -unattended -nosound -nosplash -nop4 -ResX=1280 -ResY=720 -windowed `"-abslog=$log`"" -PassThru
if(-not $p.WaitForExit(240000)){Stop-Process -Id $p.Id -Force;"timeout"}
Get-Content $log | Select-String "LogPython: (LK|Error)" | Select-Object -Last 6

