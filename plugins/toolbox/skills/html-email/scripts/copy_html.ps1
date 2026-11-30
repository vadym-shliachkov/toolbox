# Put an HTML email on the Windows clipboard as rich HTML (plus a plain-text fallback),
# so it can be pasted straight into Spark / Gmail / Outlook with Ctrl+V.
# Usage: powershell -NoProfile -STA -File copy_html.ps1 path\to\email.html
param([Parameter(Mandatory = $true)][string]$Path)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms

$html = [System.IO.File]::ReadAllText((Resolve-Path $Path), [System.Text.Encoding]::UTF8)

# Paste only what is inside <body>; mail composers ignore <head>.
$m = [regex]::Match($html, '(?is)<body[^>]*>(.*)</body>')
$fragment = if ($m.Success) { $m.Groups[1].Value } else { $html }

# Build the CF_HTML clipboard format; offsets are UTF-8 byte positions.
$headerTemplate = "Version:0.9`r`nStartHTML:{0:D10}`r`nEndHTML:{1:D10}`r`nStartFragment:{2:D10}`r`nEndFragment:{3:D10}`r`n"
$pre  = "<html><body><!--StartFragment-->"
$post = "<!--EndFragment--></body></html>"
$utf8 = [System.Text.Encoding]::UTF8
$headerLen = $utf8.GetByteCount(($headerTemplate -f 0, 0, 0, 0))
$startHtml = $headerLen
$startFrag = $startHtml + $utf8.GetByteCount($pre)
$endFrag   = $startFrag + $utf8.GetByteCount($fragment)
$endHtml   = $endFrag + $utf8.GetByteCount($post)
$cfHtml = ($headerTemplate -f $startHtml, $endHtml, $startFrag, $endFrag) + $pre + $fragment + $post

# Plain-text fallback: strip tags, keep line breaks.
$text = $fragment -replace '(?i)<br\s*/?>', "`n" -replace '(?i)</(p|tr|li|h\d)>', "`n" -replace '<[^>]+>', ''
$text = [System.Net.WebUtility]::HtmlDecode($text) -replace "[ `t]+", ' ' -replace "(\s*`n){3,}", "`n`n"

$data = New-Object System.Windows.Forms.DataObject
# .NET Framework expects the CF_HTML string; it encodes it as UTF-8 itself.
$data.SetData([System.Windows.Forms.DataFormats]::Html, $cfHtml)
$data.SetData([System.Windows.Forms.DataFormats]::UnicodeText, $text.Trim())
[System.Windows.Forms.Clipboard]::SetDataObject($data, $true)
Write-Output "Copied $Path to the clipboard as HTML. Paste it into a new Spark message with Ctrl+V."
