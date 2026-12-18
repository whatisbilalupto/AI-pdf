$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $PSScriptRoot
$PluginId = "io.github.whatisbilalupto.pdf-ai-trust"
$Version = "1.0.0"
$ZipName = "$PluginId-$Version.zip"

$DitaHome = Join-Path $RootDir ".tools\dita-ot"
$DitaBat = Join-Path $DitaHome "bin\dita.bat"
$ConfigProps = Join-Path $DitaHome "config\configuration.properties"
$VenvPython = Join-Path $RootDir ".venv\Scripts\python.exe"
$TmpRegDir = Join-Path $RootDir "tmp-local-registry"
$SmokeOut = Join-Path $RootDir "out\smoke-registry"

# Ensure Java 17 & Maven from .tools are on PATH if present
if (Test-Path (Join-Path $RootDir ".tools\jdk\bin\java.exe")) {
    $env:JAVA_HOME = Join-Path $RootDir ".tools\jdk"
    $env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
}
if (Test-Path (Join-Path $RootDir ".tools\maven\bin\mvn.cmd")) {
    $env:PATH = (Join-Path $RootDir ".tools\maven\bin") + ";$env:PATH"
}

Write-Host "[1/6] Building PDFBox 3.0.8 embedder & packaging $ZipName ..."
mvn -f (Join-Path $RootDir "embedder\pom.xml") -B clean package
if ($LASTEXITCODE -ne 0) { throw "Maven build failed" }

$PluginLib = Join-Path $RootDir "plugins\$PluginId\lib"
New-Item -ItemType Directory -Force -Path $PluginLib | Out-Null
Copy-Item (Join-Path $RootDir "embedder\target\pdf-ai-trust-embedder.jar") (Join-Path $PluginLib "pdf-ai-trust-embedder.jar") -Force

& $VenvPython (Join-Path $RootDir "scripts\package_plugin.py")
if ($LASTEXITCODE -ne 0) { throw "package_plugin.py failed" }

# Validate JSON syntax
& $VenvPython -m json.tool (Join-Path $RootDir "registry\$PluginId.json") | Out-Null
if ($LASTEXITCODE -ne 0) { throw "Invalid registry JSON" }

# Pick a free TCP port
$Listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, 0)
$Listener.Start()
$Port = $Listener.LocalEndpoint.Port
$Listener.Stop()

# Stage local HTTP registry directory
if (Test-Path $TmpRegDir) { Remove-Item -Recurse -Force $TmpRegDir }
New-Item -ItemType Directory -Force -Path $TmpRegDir | Out-Null
Copy-Item (Join-Path $RootDir "dist\$ZipName") (Join-Path $TmpRegDir $ZipName) -Force

# Rewrite registry JSON URL to point to local HTTP server
$RegJson = Get-Content (Join-Path $RootDir "registry\$PluginId.json") -Raw | ConvertFrom-Json
$RegJson[0].url = "http://127.0.0.1:$Port/$ZipName"
$RegJsonText = ConvertTo-Json -InputObject @($RegJson) -Depth 6
[System.IO.File]::WriteAllText((Join-Path $TmpRegDir "$PluginId.json"), $RegJsonText, [System.Text.UTF8Encoding]::new($false))

$OrigProps = Get-Content $ConfigProps -Raw
$ServerProc = $null

try {
    Write-Host "[2/6] Starting local HTTP registry on http://127.0.0.1:$Port/ ..."
    $ServerProc = Start-Process -FilePath $VenvPython -ArgumentList "-m", "http.server", "$Port", "--bind", "127.0.0.1", "--directory", $TmpRegDir -PassThru -WindowStyle Hidden
    Start-Sleep -Seconds 2

    Write-Host "[3/6] Pointing DITA-OT registry to http://127.0.0.1:$Port/ ..."
    $UpdatedProps = $OrigProps -replace '(?m)^registry\s*=.*$', "registry = http://127.0.0.1:$Port/"
    [System.IO.File]::WriteAllText($ConfigProps, $UpdatedProps, [System.Text.UTF8Encoding]::new($false))

    # Remove old plugin IDs cleanly if installed
    foreach ($OldId in @("com.bilal.dita.pdf-ai-trust", $PluginId)) {
        if (Test-Path (Join-Path $DitaHome "plugins\$OldId")) {
            cmd /c "`"$DitaBat`" uninstall $OldId" 2>$null | Out-Null
        }
    }

    Write-Host "[4/6] Installing $PluginId from local registry ..."
    cmd /c "`"$DitaBat`" --install=$PluginId --force"
    if ($LASTEXITCODE -ne 0) { throw "dita --install=$PluginId failed" }

    Write-Host "[5/6] Building smoke-test PDF (01-simple-narrative) ..."
    if (Test-Path $SmokeOut) { Remove-Item -Recurse -Force $SmokeOut }
    New-Item -ItemType Directory -Force -Path $SmokeOut | Out-Null
    cmd /c "`"$DitaBat`" -i `"$RootDir\test-corpus\01-simple-narrative\policy.ditamap`" -f pdf-ai-trust -o `"$SmokeOut`""
    if ($LASTEXITCODE -ne 0) { throw "DITA-OT smoke build failed" }

    Write-Host "[6/6] Verifying smoke-test PDF with VerificationGateway ..."
    & $VenvPython (Join-Path $RootDir "gateway\verify_gateway.py") (Join-Path $SmokeOut "policy.pdf") --pubkey (Join-Path $RootDir "keys\ai-trust-public.pem")
    if ($LASTEXITCODE -ne 0) { throw "VerificationGateway failed on smoke-test PDF" }
    Write-Host "[PASS] Local registry install, smoke PDF build, and TRUSTED verification succeeded!"
}
finally {
    if ($ServerProc -and -not $ServerProc.HasExited) {
        Stop-Process -Id $ServerProc.Id -Force -ErrorAction SilentlyContinue
    }
    [System.IO.File]::WriteAllText($ConfigProps, $OrigProps, [System.Text.UTF8Encoding]::new($false))
    if (Test-Path $TmpRegDir) {
        Remove-Item -Recurse -Force $TmpRegDir -ErrorAction SilentlyContinue
    }
    Write-Host "[cleanup] Restored configuration.properties and cleaned tmp-local-registry/."
}
