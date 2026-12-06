param([string]$OutputName = 'MalazEditor-Windows-x64')
$ErrorActionPreference = 'Stop'
$editorRoot = Split-Path $PSScriptRoot -Parent
$packageRoot = Join-Path $editorRoot (Join-Path 'release' $OutputName)
$destination = Join-Path $editorRoot 'release\MalazEditor-Windows-x64.zip'
# Use an explicit allowlist. Never distribute WebView profiles or diagnostic projects.
$names = @('MalazEditor.exe','MalazEditor.exe.config','Microsoft.Web.WebView2.Core.dll','Microsoft.Web.WebView2.WinForms.dll','WebView2Loader.dll','CTI_ME.txt','app','licenses')
$paths = $names | ForEach-Object { Join-Path $packageRoot $_ }
foreach ($required in $paths) { if (!(Test-Path -LiteralPath $required)) { throw "Chybi: $required" } }
Compress-Archive -LiteralPath $paths -DestinationPath $destination -Force
Get-FileHash -LiteralPath $destination -Algorithm SHA256
