Add-Type -AssemblyName System.Drawing

function Generate-CodeKidIcon {
    param (
        [int]$Size,
        [string]$OutputPath,
        [bool]$IsMaskable = $false
    )

    $bitmap = New-Object System.Drawing.Bitmap($Size, $Size, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic

    # Background
    $rect = New-Object System.Drawing.Rectangle(0, 0, $Size, $Size)
    $bgColor = [System.Drawing.ColorTranslator]::FromHtml("#0b1f2b")
    $bgBrush = New-Object System.Drawing.SolidBrush($bgColor)
    $graphics.FillRectangle($bgBrush, $rect)

    # Gradient circle in center
    $scale = if ($IsMaskable) { 0.72 } else { 0.85 }
    $innerSize = [int]($Size * $scale)
    $innerOffset = [int](($Size - $innerSize) / 2)
    $innerRect = New-Object System.Drawing.Rectangle($innerOffset, $innerOffset, $innerSize, $innerSize)

    $gradStart = [System.Drawing.ColorTranslator]::FromHtml("#184554")
    $gradEnd = [System.Drawing.ColorTranslator]::FromHtml("#29718a")
    $gradBrush = New-Object System.Drawing.Drawing2D.LinearGradientBrush(
        $innerRect,
        $gradStart,
        $gradEnd,
        45.0
    )
    $graphics.FillEllipse($gradBrush, $innerRect)

    # Border ring
    $borderPen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml("#ffb47b"), [float]($Size * 0.02))
    $graphics.DrawEllipse($borderPen, $innerRect)

    # Inner symbol: Stylized Rocket / Code brackets
    # Let's draw stylized code brackets < / > and rocket or star
    $fontFamily = New-Object System.Drawing.FontFamily("Arial Black")
    if ($null -eq $fontFamily) {
        $fontFamily = [System.Drawing.FontFamily]::GenericSansSerif
    }

    # Draw CodeKid text or monogram
    # Upper bracket symbol
    $fontSize = [float]($Size * 0.17)
    $font = New-Object System.Drawing.Font($fontFamily, $fontSize, [System.Drawing.FontStyle]::Bold)
    $textBrushWhite = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml("#ffffff"))
    $textBrushAccent = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml("#ffb47b"))

    $format = New-Object System.Drawing.StringFormat
    $format.Alignment = [System.Drawing.StringAlignment]::Center
    $format.LineAlignment = [System.Drawing.StringAlignment]::Center

    # Top line: "< / >"
    $codeSymbolRect = New-Object System.Drawing.RectangleF(0, ($Size * 0.22), $Size, ($Size * 0.22))
    $codeFont = New-Object System.Drawing.Font($fontFamily, [float]($Size * 0.14), [System.Drawing.FontStyle]::Bold)
    $graphics.DrawString("</>", $codeFont, $textBrushAccent, $codeSymbolRect, $format)

    # Middle line: "Code"
    $titleRect1 = New-Object System.Drawing.RectangleF(($Size * 0.08), ($Size * 0.44), ($Size * 0.44), ($Size * 0.20))
    $formatRight = New-Object System.Drawing.StringFormat
    $formatRight.Alignment = [System.Drawing.StringAlignment]::Far
    $formatRight.LineAlignment = [System.Drawing.StringAlignment]::Center
    $graphics.DrawString("Code", $font, $textBrushWhite, $titleRect1, $formatRight)

    # Middle line: "Kid"
    $titleRect2 = New-Object System.Drawing.RectangleF(($Size * 0.52), ($Size * 0.44), ($Size * 0.40), ($Size * 0.20))
    $formatLeft = New-Object System.Drawing.StringFormat
    $formatLeft.Alignment = [System.Drawing.StringAlignment]::Near
    $formatLeft.LineAlignment = [System.Drawing.StringAlignment]::Center
    $graphics.DrawString("Kid", $font, $textBrushAccent, $titleRect2, $formatLeft)

    # Bottom dot / accent
    $dotSize = [int]($Size * 0.04)
    $dotOffset = [int](($Size - $dotSize) / 2)
    $dotRect = New-Object System.Drawing.Rectangle($dotOffset, [int]($Size * 0.68), $dotSize, $dotSize)
    $graphics.FillEllipse($textBrushAccent, $dotRect)

    # Clean up and save
    $bitmap.Save($OutputPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose()
    $bitmap.Dispose()
    Write-Output "Generated: $OutputPath ($Size x $Size)"
}

$publicDir = "C:\codkid\frontend\public"
Generate-CodeKidIcon -Size 512 -OutputPath "$publicDir\pwa-512x512.png" -IsMaskable $false
Generate-CodeKidIcon -Size 512 -OutputPath "$publicDir\pwa-maskable-512x512.png" -IsMaskable $true
Generate-CodeKidIcon -Size 192 -OutputPath "$publicDir\pwa-192x192.png" -IsMaskable $false
Generate-CodeKidIcon -Size 180 -OutputPath "$publicDir\apple-touch-icon.png" -IsMaskable $false
