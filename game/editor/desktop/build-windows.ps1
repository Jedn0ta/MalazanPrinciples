param([string]$OutputName = 'MalazEditor-Windows-x64', [string]$WebViewPackage = (Join-Path $env:USERPROFILE '.nuget\packages\microsoft.web.webview2\1.0.3719.77'))
$ErrorActionPreference = 'Stop'
$editorRoot = Split-Path $PSScriptRoot -Parent
$packageRoot = Join-Path $editorRoot (Join-Path 'release' $OutputName)
$compiler = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$coreDll = Join-Path $WebViewPackage 'lib\net462\Microsoft.Web.WebView2.Core.dll'
$formsDll = Join-Path $WebViewPackage 'lib\net462\Microsoft.Web.WebView2.WinForms.dll'
$loaderDll = Join-Path $WebViewPackage 'runtimes\win-x64\native\WebView2Loader.dll'
foreach ($required in @($compiler,$coreDll,$formsDll,$loaderDll)) { if (!(Test-Path -LiteralPath $required)) { throw "Chybi: $required" } }
New-Item -ItemType Directory -Force $packageRoot,(Join-Path $packageRoot 'app'),(Join-Path $packageRoot 'licenses') | Out-Null
Copy-Item -LiteralPath $coreDll,$formsDll,$loaderDll -Destination $packageRoot -Force
Copy-Item -Path (Join-Path $editorRoot 'dist\*') -Destination (Join-Path $packageRoot 'app') -Recurse -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'MalazEditor.exe.config'),(Join-Path $PSScriptRoot 'CTI_ME.txt') -Destination $packageRoot -Force
Copy-Item -LiteralPath (Join-Path $WebViewPackage 'LICENSE.txt') -Destination (Join-Path $packageRoot 'licenses\WebView2-LICENSE.txt') -Force
Copy-Item -LiteralPath (Join-Path $WebViewPackage 'NOTICE.txt') -Destination (Join-Path $packageRoot 'licenses\WebView2-NOTICE.txt') -Force
& $compiler /nologo /target:winexe /platform:x64 /optimize+ /codepage:65001 /utf8output "/out:$packageRoot\MalazEditor.exe" "/win32manifest:$PSScriptRoot\app.manifest" "/reference:$coreDll" "/reference:$formsDll" /reference:System.dll /reference:System.Core.dll /reference:System.Drawing.dll /reference:System.Windows.Forms.dll /reference:System.Web.Extensions.dll (Join-Path $PSScriptRoot 'MalazEditor.cs')
if ($LASTEXITCODE -ne 0) { throw 'Kompilace selhala.' }
Write-Output "Built: $packageRoot\MalazEditor.exe"
