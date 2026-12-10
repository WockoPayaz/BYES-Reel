param([string]$FFmpeg = 'C:\Program Files\Krita (x64)\bin\ffmpeg.exe')
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot)
Add-Type -AssemblyName System.Drawing
$directory = 'previews/captioned'
New-Item -Force -Type Directory $directory | Out-Null
$words = [ordered]@{ '1'='just'; '8'='one'; '16'='order.'; '33'=''; '41'='HUSS!'; '49'=''; '57'='HUSS!'; '65'=''; '73'='HUSS!'; '83'=''; '96'='one?'; '119'='' }
$font = [Drawing.FontFamily]::new('Arial')
$outline = [Drawing.Pen]::new([Drawing.Color]::FromArgb(248,19,16,19),4)
$outline.LineJoin = 'Round'
foreach ($frame in 1..120) {
    $file = 'pack_{0:d4}.png' -f $frame
    $bmp = [Drawing.Bitmap]::new((Resolve-Path "previews/frames/$file").Path)
    $g = [Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = 'AntiAlias'
    if ($words.Contains([string]$frame)) { $word = $words[[string]$frame] }
    if ($word) {
        $path = [Drawing.Drawing2D.GraphicsPath]::new()
        $path.AddString($word,$font,1,23,[Drawing.PointF]::new(0,0),[Drawing.StringFormat]::GenericTypographic)
        $bounds = $path.GetBounds()
        $move = [Drawing.Drawing2D.Matrix]::new()
        $move.Translate(180-$bounds.X-$bounds.Width/2,371-$bounds.Y-$bounds.Height/2)
        $path.Transform($move)
        $g.DrawPath($outline,$path)
        $g.FillPath([Drawing.Brushes]::White,$path)
        $move.Dispose()
        $path.Dispose()
    }
    $bmp.Save("$directory/$file",[Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose()
    $bmp.Dispose()
}
& $FFmpeg -hide_banner -loglevel warning -y -framerate 24 -start_number 1 -i "$directory/pack_%04d.png" -frames:v 120 -c:v libopenh264 -b:v 1800k -pix_fmt yuv420p -movflags +faststart previews/Packing.mp4
if ($LASTEXITCODE) { throw 'Preview encoding failed' }
foreach ($frame in 16,41,100) {
    Copy-Item ("$directory/pack_{0:d4}.png" -f $frame) "previews/still-$frame.png" -Force
}
