# Pilote une fenetre du jeu : verifie avant CHAQUE entree que la fenetre active est celle du processus vise.
# Coordonnees en pixels de la zone cliente. N'envoie jamais Echap.
# Usage : . .\ui_drive.ps1 ; Set-Target <pid> ; Invoke-Click x y ; Send-Key Down ; Save-Shot chemin.png
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class W32 {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L,T,R,B; }
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X,Y; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int c);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out uint pid);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h,out RECT r);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h,ref PT p);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f,int x,int y,uint d,IntPtr e);
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk,byte sc,uint f,IntPtr e);
  [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint code,uint type);
}
"@
[W32]::SetProcessDPIAware() | Out-Null
$script:Target = 0
function Set-Target([int]$ProcId) { $script:Target = $ProcId }
function Get-Win {
  $p = Get-Process -Id $script:Target -ErrorAction Stop
  if ($p.MainWindowHandle -eq 0) { throw "pas de fenetre pour $($script:Target)" }
  $p.MainWindowHandle
}
function Test-Active {
  $h = [W32]::GetForegroundWindow(); $id = 0
  [W32]::GetWindowThreadProcessId($h, [ref]$id) | Out-Null
  $id -eq $script:Target
}
function Set-Active {
  if (-not (Test-Active)) {
    $h = Get-Win
    # une pression Alt autorise le changement de premier plan
    [W32]::keybd_event(0x12,0,0,[IntPtr]::Zero); [W32]::keybd_event(0x12,0,2,[IntPtr]::Zero)
    [W32]::ShowWindow($h,9) | Out-Null; [W32]::SetForegroundWindow($h) | Out-Null
    Start-Sleep -Milliseconds 400
  }
  if (-not (Test-Active)) { throw "la fenetre du jeu n'est pas active : entree annulee" }
}
function Get-Client {
  $h = Get-Win; $r = New-Object W32+RECT; $p = New-Object W32+PT
  [W32]::GetClientRect($h,[ref]$r) | Out-Null; [W32]::ClientToScreen($h,[ref]$p) | Out-Null
  [pscustomobject]@{ X=$p.X; Y=$p.Y; W=$r.R; H=$r.B }
}
function Invoke-Click([int]$x,[int]$y) {
  Set-Active; $c = Get-Client
  [W32]::SetCursorPos($c.X+$x-2,$c.Y+$y) | Out-Null; [W32]::mouse_event(1,1,0,0,[IntPtr]::Zero); [W32]::mouse_event(1,1,0,0,[IntPtr]::Zero)
  Start-Sleep -Milliseconds 120
  if (-not (Test-Active)) { throw "fenetre perdue avant le clic" }
  [W32]::mouse_event(2,0,0,0,[IntPtr]::Zero); Start-Sleep -Milliseconds 80; [W32]::mouse_event(4,0,0,0,[IntPtr]::Zero)
  Start-Sleep -Milliseconds 500
}
$script:Keys = @{ Up=0x26; Down=0x28; Left=0x25; Right=0x27; Enter=0x0D; Tab=0x09; Space=0x20; E=0x45 }
function Send-Key([string]$Name, [int]$HoldMs = 80) {
  if (-not $script:Keys.ContainsKey($Name)) { throw "touche non autorisee : $Name" }
  Set-Active; $vk = [byte]$script:Keys[$Name]; $sc = [byte][W32]::MapVirtualKey($vk,0)
  $ext = 0; if ($vk -ge 0x25 -and $vk -le 0x28) { $ext = 1 }
  [W32]::keybd_event($vk,$sc,$ext,[IntPtr]::Zero); Start-Sleep -Milliseconds $HoldMs; [W32]::keybd_event($vk,$sc,($ext -bor 2),[IntPtr]::Zero)
  Start-Sleep -Milliseconds 400
}
function Save-Shot([string]$Path) {
  Set-Active; $c = Get-Client
  $b = New-Object System.Drawing.Bitmap $c.W,$c.H
  $g = [System.Drawing.Graphics]::FromImage($b)
  $g.CopyFromScreen($c.X,$c.Y,0,0,(New-Object System.Drawing.Size $c.W,$c.H))
  $b.Save($Path,[System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $b.Dispose()
  "shot $($c.W)x$($c.H) $Path"
}
# Le .exe du paquet lance UnrealGame.exe (projet Blueprint) : on vise ce processus, dans le dossier du paquet.
function Start-Game([string]$Exe,[int]$W,[int]$H) {
  $dir = Split-Path $Exe
  # F10 ouvre la console pour cet essai seulement (option de lancement, rien n'est ecrit dans le projet)
  Start-Process $Exe -ArgumentList "-windowed","-ResX=$W","-ResY=$H",'-ini:Input:[/Script/Engine.InputSettings]:+ConsoleKeys=F10' | Out-Null
  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.Elapsed.TotalSeconds -lt 60) {
    Start-Sleep -Milliseconds 500
    $p = Get-Process UnrealGame -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$dir\*" -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1
    if ($p) { Set-Target $p.Id; Start-Sleep -Seconds 8; return $p.Id }
  }
  throw "le jeu n'a pas ouvert de fenetre"
}

# Console du paquet Development (evite Echap) : ex. Send-Console 'ke * OpenPause'
Add-Type -AssemblyName System.Windows.Forms
function Send-Console([string]$Cmd) {
  Set-Active
  # touche console : F10 (ajoutee par Start-Game)
  $vk = [byte]$script:ConsoleVk; $sc = [byte][W32]::MapVirtualKey($vk,0)
  [W32]::keybd_event($vk,$sc,0,[IntPtr]::Zero); Start-Sleep -Milliseconds 60; [W32]::keybd_event($vk,$sc,2,[IntPtr]::Zero)
  Start-Sleep -Milliseconds 500
  if (-not (Test-Active)) { throw "fenetre perdue avant la saisie" }
  [System.Windows.Forms.SendKeys]::SendWait(($Cmd -replace '([+^%~(){}\[\]])','{$1}'))
  Start-Sleep -Milliseconds 300; Send-Key Enter
}
$script:ConsoleVk = 0x79
