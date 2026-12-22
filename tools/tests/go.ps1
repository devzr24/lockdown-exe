# go.ps1 : run.ps1 avec sortie courte. -M motif des lignes gardees en plus de PASS/FAIL/BAD
param([string[]]$Jobs,[string]$Map="/Game/Maps/L_Night1_3D",[int]$Max=5,[int]$Timeout=95,[string]$M='zzz',[switch]$Render,[switch]$Game,[int]$Tail=60)
$t=Get-Date;$r=$PSScriptRoot;$run=if(Test-Path "$r\run_copie.ps1"){"$r\run_copie.ps1"}else{"$r\run.ps1"}
$o=if($Game){& "$r\gamep.ps1" -Map $Map -Jobs $Jobs -Max $Max -Timeout $Timeout -Tail $Tail}else{& $run -Jobs $Jobs -Max $Max -Timeout $Timeout -Render:$Render -Tail $Tail}
$o|?{$_ -match "BAD|FAIL|PASS|===|Error|Traceback|Fatal|$M"}|%{if($_.Length -gt 700){$_.Substring(0,200)+' ... '+$_.Substring($_.Length-450)}else{$_}}|Out-String -Width 900
"{0:N0} s" -f ((Get-Date)-$t).TotalSeconds
