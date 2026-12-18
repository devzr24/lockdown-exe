param([string]$Script)
$env:LOCK_AUTHOR="$env:TEMP\lockdown_author_58"
$log="$env:TEMP\lockdown_s4\"+[IO.Path]::GetFileNameWithoutExtension($Script)+".log"
& "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "C:\Users\6336749\Desktop\lockdown-exe\LockdownExe\LockdownExe.uproject" "-ExecutePythonScript=$env:TEMP\lockdown_s4\$Script" -EnablePlugins=PythonScriptPlugin -unattended -nullrhi -nosound -nosplash -nop4 "-abslog=$log" | Out-Null
Get-Content $log | Select-String "LogPython: (LK|Error)" | Select-Object -First 80
