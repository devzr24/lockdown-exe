# Lance touches_test.py : le jeu dans une fenetre placee hors de l'ecran, muet, qui recoit des frappes clavier. Variable LOCK_GAMEPROJ ; captures dans SHOTS_DIR.
param([string]$Script='touches_test.py',[int]$Timeout=90)
$r=$PSScriptRoot;$env:LOCK_AUTHOR=(Resolve-Path "$r\..\author").Path;$o="$env:TEMP\lockdown_out";$sd=if($env:SHOTS_DIR){$env:SHOTS_DIR}else{"$o\shots"};$env:SHOTS=$sd -replace '\\','/';New-Item -ItemType Directory -Force $sd,"$o\par\touches"|Out-Null
if(-not $env:LOCK_GAMEPROJ){throw 'Definir LOCK_GAMEPROJ'};$log="$o\par\touches\out.log";if(Test-Path $log){Remove-Item $log}
$p=Start-Process 'C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe' -PassThru -ArgumentList "`"$env:LOCK_GAMEPROJ`" /Game/Maps/L_Night1_3D -game -dx12 -windowed -ResX=920 -ResY=518 -WinX=-6000 -WinY=100 -EnablePlugins=PythonScriptPlugin -unattended -nosound -nosplash -nop4 -abslog=`"$log`" -ExecCmds=`"py $("$r\$Script" -replace '\\','/')`""
$null=$p.Handle;if(-not $p.WaitForExit($Timeout*1000)){Stop-Process -Id $p.Id -Force;'TIMEOUT tue'}
Get-Content $log -Encoding UTF8|Select-String 'LogPython: (LK|Error|Traceback)|Fatal error'|%{$_.Line -replace '^.*?LogPython: ',''}
