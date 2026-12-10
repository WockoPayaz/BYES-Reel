param([string]$FFmpeg = 'C:\Program Files\Krita (x64)\bin\ffmpeg.exe')
Set-Location (Split-Path $PSScriptRoot)
Add-Type -AssemblyName System.Drawing
foreach ($n in 1,2) {
    $step = @(72,90)[$n-1]
    $count = @(22,26)[$n-1]
    $rows = [int][math]::Ceiling($count/6)
    $raw = "analysis/reference$n.jpg"
    & $FFmpeg -loglevel error -y -i "references/reference$n.mp4" -vf "select='not(mod(n,$step))',scale=140:248,tile=6x$rows" -frames:v 1 $raw
    if ($LASTEXITCODE) { throw 'Contact sheet extraction failed' }
    $source = [Drawing.Bitmap]::new((Resolve-Path $raw).Path)
    $sheet = [Drawing.Bitmap]::new(840,(272*$rows+40))
    $g = [Drawing.Graphics]::FromImage($sheet)
    $g.Clear([Drawing.Color]::FromArgb(22,29,40))
    $font = [Drawing.Font]::new('Arial',10)
    $g.DrawString(@('01   BURGER WRAPPING   /   24 FPS','02   BASKETBALL   /   30 FPS')[$n-1],$font,[Drawing.Brushes]::White,8,10)
    for ($i=0; $i -lt $count; $i++) {
        $x=140*($i%6)
        $row=[int][math]::Floor($i/6)
        $y=40+272*$row
        $g.DrawImage($source,[Drawing.Rectangle]::new($x,$y,140,248),[Drawing.Rectangle]::new($x,(248*$row),140,248),[Drawing.GraphicsUnit]::Pixel)
        $g.DrawString(('{0:d2}:{1:d2}' -f [int][math]::Floor($i*3/60),(($i*3)%60)),$font,[Drawing.Brushes]::White,($x+5),($y+250))
    }
    $sheet.Save("analysis/contact-$n.jpg",[Drawing.Imaging.ImageFormat]::Jpeg)
    $g.Dispose()
    $sheet.Dispose()
    $source.Dispose()
    $font.Dispose()
}
