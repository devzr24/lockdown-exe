# Joue une partie entiere (jouer.py) dans une fenetre visible avec le son. -Cache : hors ecran et muet, pour une repetition.
param([switch]$Cache,[int]$W=1600,[int]$H=900,[int]$Timeout=270)
$r=$PSScriptRoot;$o="$env:TEMP\lockdown_out";$proj=$env:LOCK_GAMEPROJ;if(-not $proj){throw 'Definir LOCK_GAMEPROJ : chemin du .uproject'}
$env:LOCK_AUTHOR=(Resolve-Path "$r\..\author").Path;if(-not $env:SHOTS_DIR){$env:SHOTS_DIR="$o\shots"};$env:SHOTS=$env:SHOTS_DIR -replace '\\','/';New-Item -ItemType Directory -Force $env:SHOTS_DIR,"$o\par\jouer"|Out-Null;$log="$o\par\jouer\out.log"
$env:MUET=if($Cache){'1'}else{''}
$mode=if($Cache){'-RenderOffscreen -nosound'}else{'-ini:Engine:[Audio]:UnfocusedVolumeMultiplier=1.0'}
$p=Start-Process 'C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe' -PassThru -ArgumentList "`"$proj`" /Game/Maps/L_MainMenu -game -dx12 -windowed -ResX=$W -ResY=$H $mode -EnablePlugins=PythonScriptPlugin -unattended -nosplash -nop4 -abslog=`"$log`" -ExecCmds=`"py $($r -replace '\\','/')/jouer.py`""
$null=$p.Handle;if(-not $p.WaitForExit($Timeout*1000)){Stop-Process -Id $p.Id -Force;'TIMEOUT tue'}else{"code $($p.ExitCode)"}
Get-Content $log -Encoding UTF8|Select-String 'LogPython: (LK|Error|Traceback)|Fatal error'|%{$_.Line -replace '^.*?LogPython: ',''}
