# Lance view_shot.py avec rendu hors écran. Exemple : view_shot.ps1 -Views 'b4,3000,1300,156,90,0' -Build exit_step2.py
param([string]$Views,[string]$Build='',[string]$Size='1280x720',[string]$Open="0",[string]$Script="view_shot.py")
$t="$env:TEMP\lockdown_s4";Copy-Item "$PSScriptRoot\$Script" $t;foreach($f in ($Build -split ','|Where-Object{$_})){Copy-Item "$PSScriptRoot\$f" $t}
$env:LOCK_AUTHOR="$env:TEMP\lockdown_author_58";$env:VIEWS=$Views;$env:BUILD=$Build;$env:SIZE=$Size;$env:OPEN=$Open
$log="$t\view_shot_$PID.log";$proj=(Resolve-Path "$PSScriptRoot\..\..\LockdownExe\LockdownExe.uproject").Path
$p=Start-Process 'C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe' -PassThru -WindowStyle Hidden -ArgumentList "`"$proj`" -ExecutePythonScript=`"$t\$Script`" -EnablePlugins=PythonScriptPlugin -unattended -RenderOffscreen -nosound -nosplash -nop4 -abslog=`"$log`""
if(-not $p.WaitForExit(200000)){Stop-Process -Id $p.Id -Force;'TIMEOUT'}
Get-Content $log -Encoding UTF8|Select-String 'LogPython: (LK|Error: (?!\[GENERAL))'|ForEach-Object{$_.Line -replace '^.*?LogPython: ',''}|Select-Object -Last 12
