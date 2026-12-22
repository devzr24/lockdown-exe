Add-Type -AssemblyName System.Drawing
$S=$env:MENU_ART
function Get-Col($a,$r,$g,$b){[System.Drawing.Color]::FromArgb($a,$r,$g,$b)}
function New-Base {
  $bmp=New-Object System.Drawing.Bitmap 1920,1080
  $gr=[System.Drawing.Graphics]::FromImage($bmp)
  $gr.SmoothingMode='AntiAlias';$gr.InterpolationMode='HighQualityBicubic'
  $gr.Clear((Get-Col 255 8 18 25))
  return @($bmp,$gr)
}
function Add-Frame($gr){
  $pen=New-Object System.Drawing.Pen (Get-Col 8 194 229 236),1.5
  for($x=95;$x -lt 1920;$x+=96){$gr.DrawLine($pen,$x,0,$x,1080)}
  for($y=95;$y -lt 1080;$y+=96){$gr.DrawLine($pen,0,$y,1920,$y)}
  $gr.DrawRectangle((New-Object System.Drawing.Pen (Get-Col 41 107 163 174),1.5),42,42,1836,996)
}
function Add-Fade($gr,$x,$y,$w,$h,$c1,$c2,$angle){
  $r=New-Object System.Drawing.Rectangle $x,$y,$w,$h
  $br=New-Object System.Drawing.Drawing2D.LinearGradientBrush $r,$c1,$c2,([single]$angle)
  $br.WrapMode='TileFlipXY'
  $gr.FillRectangle($br,$r)
}
# Menu : voile transparent a droite, pour laisser voir la camera de L_MainMenu
$bmp=New-Object System.Drawing.Bitmap 1920,1080,([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
$gr=[System.Drawing.Graphics]::FromImage($bmp);$gr.Clear((Get-Col 0 8 18 25))
$gr.CompositingMode='SourceCopy';$gr.FillRectangle((New-Object System.Drawing.SolidBrush (Get-Col 244 8 18 25)),0,0,710,1080);$gr.CompositingMode='SourceOver'
Add-Fade $gr 710 0 520 1080 (Get-Col 244 8 18 25) (Get-Col 0 8 18 25) 0
Add-Fade $gr 0 780 1920 300 (Get-Col 0 8 18 25) (Get-Col 215 8 18 25) 90
Add-Frame $gr
$bmp.Save("$S\T_UI_MenuBackdrop.png",[System.Drawing.Imaging.ImageFormat]::Png)
$gr.Dispose();$bmp.Dispose()
# Autres ecrans : halo, quadrillage, cadre
$b=New-Base;$bmp=$b[0];$gr=$b[1]
$path=New-Object System.Drawing.Drawing2D.GraphicsPath
$path.AddEllipse(540,-600,1800,1400)
$pb=New-Object System.Drawing.Drawing2D.PathGradientBrush $path
$pb.CenterColor=(Get-Col 255 25 52 60);$pb.SurroundColors=@((Get-Col 0 25 52 60))
$gr.FillPath($pb,$path)
Add-Frame $gr
$bmp.Save("$S\T_UI_ScreenBackdrop.png",[System.Drawing.Imaging.ImageFormat]::Png)
$gr.Dispose();$bmp.Dispose()
"ok"
