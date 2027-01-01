param([string]$Out,[int]$W,[int]$H,[string[]]$In)
Add-Type -A System.Drawing; $rows=[math]::Ceiling($In.Count/2); $b=New-Object Drawing.Bitmap (2*($W+5)),($rows*($H+5)); $g=[Drawing.Graphics]::FromImage($b); $g.InterpolationMode='HighQualityBicubic'
for($i=0;$i -lt $In.Count;$i++){$m=[Drawing.Image]::FromFile((Resolve-Path $In[$i])); $g.DrawImage($m,($i%2)*($W+5),[math]::Floor($i/2)*($H+5),$W,$H); $m.Dispose()}; $g.Dispose(); $b.Save($Out)
