# run.ps1 -Jobs 'x.py A=1','y.py' -Max 4 [-Render]  : instances sur la COPIE du projet
param([string[]]$Jobs,[int]$Max=4,[switch]$Render,[int]$Tail=40,[int]$Timeout=100)
$root=$PSScriptRoot;$t=if(Test-Path "$root\t"){@("$root\t")}else{@($root,"$root\..\author")};$o=if($t.Count -eq 1){$root}else{"$env:TEMP\lockdown_out"}   # lance depuis tools\tests : sorties dans %TEMP%\lockdown_out
$env:LOCK_AUTHOR=if($t.Count -eq 1){"$root\author"}else{(Resolve-Path "$root\..\author").Path};if(-not $env:SB_KEEP){$env:SB_OUT="$o\out"};if($t.Count -eq 1 -or -not $env:GLB_DIR){$env:GLB_DIR="$o\glb"};if($t.Count -eq 1 -or -not $env:SIGN_TEX){$env:SIGN_TEX="$o\tex"};$bt=$env:TEMP;$bm=$env:TMP
$exe='C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe';$proj=if($env:LOCK_RUNPROJ){$env:LOCK_RUNPROJ}elseif(Test-Path "$root\proj"){"$root\proj\LockdownExe.uproject"}else{throw "Definir LOCK_RUNPROJ : chemin du .uproject a utiliser (une copie pour un script d ecriture)"}
$env:LOCK_PROJECT=$proj;$run=@()
foreach($j in $Jobs){
  while(@($run|?{-not $_.P.HasExited}).Count -ge $Max){Start-Sleep -Milliseconds 500}
  $a=$j -split ' ';$f=$t|%{"$_\$($a[0])"}|?{Test-Path $_}|select -First 1;if(-not $f){throw "introuvable : $($a[0])"};$name=($j -replace '\.py','' -replace '[^\w]','_');if($name.Length -gt 28){$name=$name.Substring(0,28)};$tmp="$o\par\$name";New-Item -ItemType Directory -Force "$tmp\audit"|Out-Null
  $log="$tmp\out.log";if(Test-Path $log){Remove-Item $log}
  $set=@();foreach($v in $a[1..9]){if($v){$k,$x=$v -split '=',2;$set+=$k;Set-Item "env:$k" $x}}
  $env:TEMP=$tmp;$env:TMP=$tmp
  $rh=if($Render){'-RenderOffscreen -dx12 -ResX=1280 -ResY=720'}else{'-nullrhi'}
  $p=Start-Process $exe -PassThru -WindowStyle Hidden -ArgumentList "`"$proj`" -ExecutePythonScript=`"$f`" -EnablePlugins=PythonScriptPlugin$(if($env:GEO){",GeometryScripting"}) -unattended $rh $(if(-not $env:SON){'-nosound'}) -nosplash -nop4 -abslog=`"$log`""
  $null=$p.Handle;$env:TEMP=$bt;$env:TMP=$bm;foreach($k in $set){Remove-Item "env:$k"}
  $run+=[pscustomobject]@{N=$name;P=$p;L=$log}
}
foreach($r in $run){
  if(-not $r.P.WaitForExit($Timeout*1000)){Stop-Process -Id $r.P.Id -Force;"=== $($r.N) TIMEOUT tue"}else{"=== $($r.N) (code $($r.P.ExitCode))"}
  Get-Content $r.L -Encoding UTF8|Select-String 'LogPython: (LK|Error: (?!\[GENERAL))'|%{$_.Line -replace '^.*?LogPython: ',''}|Select-Object -Last $Tail
}
