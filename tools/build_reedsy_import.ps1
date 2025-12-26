param()

$chapters = 1..10 | ForEach-Object { "manuscript/chapters/ch$('{0:D2}' -f $_).md" }
$exportMd = "exports/_reedsy_import.md"
$exportDocx = "exports/The STUDY(ing) Guide.docx"

function Resolve-FrontMatter {
    param([string]$text)
    $lines = $text -split "`r?`n"
    if ($lines.Count -eq 0) { return $text }
    if ($lines[0].Trim() -ne "---") {
        return $text
    }

    $endIndex = -1
    for ($i = 1; $i -lt $lines.Count; $i++) {
        if ($lines[$i].Trim() -eq "---") {
            $endIndex = $i
            break
        }
    }
    if ($endIndex -lt 0) {
        return $text
    }

    $remaining = $lines[($endIndex + 1)..($lines.Count - 1)]
    while ($remaining.Count -gt 0 -and $remaining[0].Trim() -eq "") {
        $remaining = $remaining[1..($remaining.Count - 1)]
    }
    return ($remaining -join "`n").TrimStart("`n")
}

$checkedPaths = @()
$pandocExe = $null

Write-Host "Running Reedsy stop-ship checks..."
python tools/reedsy_stopship.py
if ($LASTEXITCODE -ne 0) {
    Write-Error "Stop-ship checks failed."
    exit $LASTEXITCODE
}

if ($env:PANDOC) {
    $checkedPaths += $env:PANDOC
    if (Test-Path $env:PANDOC -PathType Leaf) {
        $pandocExe = (Resolve-Path $env:PANDOC).Path
    }
}

if (-not $pandocExe) {
    $localPandoc = Join-Path $env:LOCALAPPDATA "Pandoc\pandoc.exe"
    $checkedPaths += $localPandoc
    if (Test-Path $localPandoc -PathType Leaf) {
        $pandocExe = (Resolve-Path $localPandoc).Path
    }
}

if (-not $pandocExe) {
    $checkedPaths += "Get-Command pandoc"
    $command = Get-Command pandoc -ErrorAction SilentlyContinue
    if ($command) {
        $pandocExe = $command.Source
    }
}

if (-not $pandocExe) {
    Write-Error "Pandoc is required but not installed. Checked: $($checkedPaths -join ', ')"
    exit 1
}

Write-Host "Using Pandoc: $pandocExe"

foreach ($file in $chapters) {
    if (-not (Test-Path $file)) {
        Write-Error "Chapter file not found: $file"
        exit 1
    }
}

$builder = New-Object System.Text.StringBuilder

for ($i = 0; $i -lt $chapters.Count; $i++) {
    $content = Get-Content $chapters[$i] -Raw -Encoding UTF8
    if ($builder.Length -gt 0) {
        $builder.AppendLine()
        $builder.AppendLine("\\pagebreak")
        $builder.AppendLine()
    }
    $cleanContent = Resolve-FrontMatter $content
    $builder.AppendLine($cleanContent.Trim())
}

$builder.ToString() | Set-Content -Path $exportMd -Encoding UTF8

& $pandocExe -f gfm -o $exportDocx $exportMd

Write-Host "Reedsy import assembled at $exportDocx"
