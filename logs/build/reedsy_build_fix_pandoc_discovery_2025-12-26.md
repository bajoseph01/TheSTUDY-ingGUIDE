# Reedsy Build Fix — Pandoc Discovery (2025-12-26)
- Implemented a deterministic lookup in `tools/build_reedsy_import.ps1` so the script now tries the `$env:PANDOC` override, falls back to `%LOCALAPPDATA%\Pandoc\pandoc.exe`, and only then calls `Get-Command pandoc`; every checked location is captured for the error message if none exist.
- The script prints `Using Pandoc: <path>` before conversion and invokes the resolved executable directly (`& $pandocExe ...`), which means it no longer relies on `$env:Path` contents.
- Snippet:
  ```powershell
  $checkedPaths = @()
  if ($env:PANDOC) { ... }
  if (-not $pandocExe) { $localPandoc = Join-Path $env:LOCALAPPDATA "Pandoc\pandoc.exe"; ... }
  if (-not $pandocExe) { $checkedPaths += "Get-Command pandoc"; $command = Get-Command pandoc ... }
  Write-Host "Using Pandoc: $pandocExe"
  & $pandocExe -f gfm -o $exportDocx $exportMd
  ```
- Command run: `powershell -NoProfile -Command "& './tools/build_reedsy_import.ps1'"` (now succeeds and reports the Pandoc path in the terminal).
