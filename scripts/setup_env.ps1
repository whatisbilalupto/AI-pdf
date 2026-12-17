$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $PSScriptRoot
$ToolsDir = Join-Path $RootDir ".tools"
$DownloadsDir = Join-Path $ToolsDir "_downloads"

New-Item -ItemType Directory -Force -Path $ToolsDir | Out-Null
New-Item -ItemType Directory -Force -Path $DownloadsDir | Out-Null

function Install-ZipTool {
    param(
        [string]$Name,
        [string]$Url,
        [string]$TargetDir,
        [string]$TestBinaryRelPath
    )
    $TestBinary = Join-Path $TargetDir $TestBinaryRelPath
    if (Test-Path $TestBinary) {
        Write-Host "[$Name] Already installed at $TargetDir"
        return
    }

    $ZipPath = Join-Path $DownloadsDir "$Name.zip"
    if (-not (Test-Path $ZipPath)) {
        Write-Host "[$Name] Downloading from $Url ..."
        curl.exe -fL --retry 3 -o $ZipPath $Url
        if ($LASTEXITCODE -ne 0) {
            throw "Failed to download $Name from $Url"
        }
    }

    $ExtractTemp = Join-Path $DownloadsDir "extract_$Name"
    if (Test-Path $ExtractTemp) {
        Remove-Item -Recurse -Force $ExtractTemp
    }
    Write-Host "[$Name] Extracting..."
    Expand-Archive -Path $ZipPath -DestinationPath $ExtractTemp -Force

    if (Test-Path $TargetDir) {
        Remove-Item -Recurse -Force $TargetDir
    }

    $Entries = Get-ChildItem -Path $ExtractTemp
    if ($Entries.Count -eq 1 -and $Entries[0].PSIsContainer) {
        Move-Item -Path $Entries[0].FullName -Destination $TargetDir
    } else {
        New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
        Move-Item -Path (Join-Path $ExtractTemp "*") -Destination $TargetDir
    }
    Remove-Item -Recurse -Force $ExtractTemp -ErrorAction SilentlyContinue

    if (-not (Test-Path $TestBinary)) {
        throw "[$Name] Expected binary not found at $TestBinary"
    }
    Write-Host "[$Name] Installed successfully at $TargetDir"
}

# 1. JDK 17 (if system java 17+ is not available)
$UseSystemJava = $false
if (Get-Command java -ErrorAction SilentlyContinue) {
    $verOut = (& java -version 2>&1) -join "`n"
    if ($verOut -match 'version "(\d+)') {
        $major = [int]$Matches[1]
        if ($major -ge 17) {
            Write-Host "[JDK] Using system Java $major"
            $UseSystemJava = $true
        }
    }
}
if (-not $UseSystemJava) {
    Install-ZipTool `
        -Name "jdk17" `
        -Url "https://api.adoptium.net/v3/binary/latest/17/ga/windows/x64/jdk/hotspot/normal/eclipse" `
        -TargetDir (Join-Path $ToolsDir "jdk") `
        -TestBinaryRelPath "bin\java.exe"
}

# 2. Apache Maven 3.9.9 (if system mvn is not available)
if (Get-Command mvn -ErrorAction SilentlyContinue) {
    Write-Host "[Maven] Using system Maven"
} else {
    Install-ZipTool `
        -Name "maven" `
        -Url "https://archive.apache.org/dist/maven/maven-3/3.9.9/binaries/apache-maven-3.9.9-bin.zip" `
        -TargetDir (Join-Path $ToolsDir "maven") `
        -TestBinaryRelPath "bin\mvn.cmd"
}

# 3. DITA-OT 4.4.2
Install-ZipTool `
    -Name "dita-ot-4.4.2" `
    -Url "https://github.com/dita-ot/dita-ot/releases/download/4.4.2/dita-ot-4.4.2.zip" `
    -TargetDir (Join-Path $ToolsDir "dita-ot") `
    -TestBinaryRelPath "bin\dita.bat"

# Clean up downloads zip cache to save space
if (Test-Path $DownloadsDir) {
    Remove-Item -Recurse -Force $DownloadsDir -ErrorAction SilentlyContinue
}

# 4. Python 3.10+ Virtual Environment (.venv)
$VenvDir = Join-Path $RootDir ".venv"
$VenvPython = Join-Path $VenvDir "Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    Write-Host "[Python] Creating virtual environment at $VenvDir..."
    python -m venv $VenvDir
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to create Python venv"
    }
}

Write-Host "[Python] Installing packages from requirements.txt..."
& $VenvPython -m pip install --upgrade pip --quiet
& $VenvPython -m pip install -r (Join-Path $RootDir "requirements.txt") --quiet
if ($LASTEXITCODE -ne 0) {
    throw "Failed to install Python packages"
}

Write-Host "--- Verification ---"
$ErrorActionPreference = "Continue"
if (Test-Path (Join-Path $ToolsDir "jdk\bin\java.exe")) {
    $env:JAVA_HOME = Join-Path $ToolsDir "jdk"
    $env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
}
if (Test-Path (Join-Path $ToolsDir "maven\bin\mvn.cmd")) {
    $env:PATH = (Join-Path $ToolsDir "maven\bin") + ";$env:PATH"
}
$env:PATH = (Join-Path $ToolsDir "dita-ot\bin") + ";$env:PATH"

cmd /c "java -version 2>&1"
cmd /c "mvn -version 2>&1" | Select-Object -First 3
cmd /c "`"$(Join-Path $ToolsDir 'dita-ot\bin\dita.bat')`" --version 2>&1"
& $VenvPython -c "import pypdf, pdfplumber, fitz, tiktoken, cryptography, pytest, matplotlib, pandas, requests; print('Python packages OK:', fitz.__doc__.splitlines()[0] if fitz.__doc__ else 'pymupdf')"
