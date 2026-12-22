# Lance plusieurs scripts dans le jeu (-game, hors ecran, Slate reel) sur la COPIE, en parallele. -Jobs 'x.py A=1','y.py' ; journal par\g_<nom>\out.log ; captures dans shots\
param([string[]]$Jobs,[string]$Map='/Game/Maps/L_Night1_3D',[int]$Max=3,[int]$Timeout=85,[int]$W=920,[int]$H=518,[int]$Tail=40)
$r=$PSScriptRoot;$t=if(Test-Path "$r\t"){@("$r\t")}else{@($r,"$r\..\author")};$o=if($t.Count -eq 1){$r}else{"$env:TEMP\lockdown_out"}   # lance depuis tools\tests : sorties dans %TEMP%\lockdown_out
$env:LOCK_AUTHOR=if($t.Count -eq 1){"$r\author"}else{(Resolve-Path "$r\..\author").Path};$env:GAME='1';$sd=if($env:SHOTS_DIR){$env:SHOTS_DIR}else{"$o\shots"};$env:SHOTS=$sd -replace '\\','/';New-Item -ItemType Directory -Force $sd|Out-Null;$run=@()
$proj=if($env:LOCK_GAMEPROJ){$env:LOCK_GAMEPROJ}elseif(Test-Path "$r\proj"){"$r\proj\LockdownExe.uproject"}else{throw "Definir LOCK_GAMEPROJ : chemin du .uproject a utiliser (une copie pour un script d ecriture)"}
foreach($j in $Jobs){
  while(@($run|?{-not $_.P.HasExited}).Count -ge $Max){Start-Sleep -Milliseconds 500}
  $a=$j -split ' ';$f=$t|%{"$_\$($a[0])"}|?{Test-Path $_}|select -First 1;if(-not $f){throw "introuvable : $($a[0])"};$n='g_'+($j -replace '\.py','' -replace '[^\w]','_');if($n.Length -gt 40){$n=$n.Substring(0,40)};New-Item -ItemType Directory -Force "$o\par\$n"|Out-Null;$log="$o\par\$n\out.log";if(Test-Path $log){Remove-Item $log}
  $set=@();foreach($v in $a[1..12]){if($v){$k,$x=$v -split '=',2;$set+=$k;Set-Item "env:$k" $x}}
  $p=Start-Process 'C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe' -PassThru -WindowStyle Hidden -ArgumentList "`"$proj`" $Map -game -RenderOffscreen -dx12 -windowed -ResX=$W -ResY=$H -EnablePlugins=PythonScriptPlugin -unattended -nosound -nosplash -nop4 -abslog=`"$log`" -ExecCmds=`"py $($f -replace '\\','/')`""
  $null=$p.Handle;foreach($k in $set){Remove-Item "env:$k"};$run+=[pscustomobject]@{N=$n;P=$p;L=$log}
}
foreach($x in $run){
  if(-not $x.P.WaitForExit($Timeout*1000)){Stop-Process -Id $x.P.Id -Force;"=== $($x.N) TIMEOUT tue"}else{"=== $($x.N) (code $($x.P.ExitCode))"}
  Get-Content $x.L -Encoding UTF8|Select-String 'LogPython: (LK|Error|Traceback)|Fatal error'|%{$_.Line -replace '^.*?LogPython: ',''}|select -Last $Tail
}
Remove-Item env:GAME
