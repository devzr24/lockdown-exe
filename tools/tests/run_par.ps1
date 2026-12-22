# Lance plusieurs tests en parallele (lecture seule : jamais un script qui sauvegarde un asset).
# Exemple : run_par.ps1 -Jobs 'end_texts_test.py C=miss','b_test.py SCN=early' -Max 5
param([string[]]$Jobs,[int]$Max=5)
$root="$env:TEMP\lockdown_s4";$env:LOCK_AUTHOR="$env:TEMP\lockdown_author_58";$base=$env:TEMP
$exe='C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
$proj=(Resolve-Path "$PSScriptRoot\..\..\LockdownExe\LockdownExe.uproject").Path
$run=@()
foreach($j in $Jobs){
  while(@($run|Where-Object{-not $_.P.HasExited}).Count -ge $Max){Start-Sleep -Milliseconds 500}
  $a=$j -split ' ';$name=($j -replace '\.py','' -replace '[ =]','_')
  $tmp="$root\par\$name";New-Item -ItemType Directory -Force $tmp|Out-Null
  $log="$tmp\out.log";if(Test-Path $log){Remove-Item $log}
  $set=@();foreach($v in $a[1..9]){if($v){$k,$x=$v -split '=';$set+=$k;Set-Item "env:$k" $x}}
  $env:TEMP=$tmp;$env:TMP=$tmp   # chaque instance a ses fichiers temporaires
  $p=Start-Process $exe -PassThru -WindowStyle Hidden -ArgumentList "`"$proj`" -ExecutePythonScript=`"$root\$($a[0])`" -EnablePlugins=PythonScriptPlugin -unattended -nullrhi -nosound -nosplash -nop4 -abslog=`"$log`""
  $null=$p.Handle;$env:TEMP=$base;$env:TMP=$base;foreach($k in $set){Remove-Item "env:$k"}
  $run+=[pscustomobject]@{N=$name;P=$p;L=$log}
}
foreach($r in $run){
  $r.P.WaitForExit()
  "=== $($r.N) (code $($r.P.ExitCode))"
  Get-Content $r.L -Encoding UTF8|Select-String 'LogPython: (LK|Error: (?!\[GENERAL))'|ForEach-Object{$_.Line -replace '^.*?LogPython: ',''}|Select-Object -Last 14
}
