param([string]$Directory)
Add-Type -AssemblyName System.Drawing
$reviewPageRoot = (Resolve-Path -LiteralPath $Directory).Path
$reviewPages = @(Get-ChildItem -LiteralPath $reviewPageRoot -Filter 'page-*.png' | Sort-Object Name)
for ($reviewStart=0; $reviewStart -lt $reviewPages.Count; $reviewStart+=4) {
 $reviewFirst = [System.Drawing.Image]::FromFile($reviewPages[$reviewStart].FullName)
 $reviewWidth = $reviewFirst.Width
 $reviewHeight = $reviewFirst.Height
 $reviewFirst.Dispose()
 $reviewBitmap = [System.Drawing.Bitmap]::new(2*($reviewWidth+10),2*($reviewHeight+35))
 $reviewGraphics = [System.Drawing.Graphics]::FromImage($reviewBitmap)
 $reviewGraphics.Clear([System.Drawing.Color]::LightGray)
 $reviewFont = [System.Drawing.Font]::new('Arial',12)
 for ($reviewJ=0; $reviewJ -lt 4 -and ($reviewStart+$reviewJ) -lt $reviewPages.Count; $reviewJ++) {
  $reviewImage = [System.Drawing.Image]::FromFile($reviewPages[$reviewStart+$reviewJ].FullName)
  $reviewX = ($reviewJ%2)*($reviewWidth+10)
  $reviewY = [math]::Floor($reviewJ/2)*($reviewHeight+35)
  $reviewGraphics.DrawImage($reviewImage,$reviewX,($reviewY+25),$reviewWidth,$reviewHeight)
  $reviewGraphics.DrawString(('PDF page '+($reviewStart+$reviewJ+1)),$reviewFont,[System.Drawing.Brushes]::Black,($reviewX+5),($reviewY+3))
  $reviewImage.Dispose()
 }
 $reviewDest = Join-Path $reviewPageRoot ('sheet_{0:00}.png' -f (1+$reviewStart/4))
 $reviewBitmap.Save($reviewDest,[System.Drawing.Imaging.ImageFormat]::Png)
 $reviewGraphics.Dispose()
 $reviewFont.Dispose()
 $reviewBitmap.Dispose()
}
Write-Output ('Rendered page count: '+$reviewPages.Count)
