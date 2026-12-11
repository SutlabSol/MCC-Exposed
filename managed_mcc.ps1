param(
    [string]$Steam = 'C:\Program Files (x86)\Steam\steamapps\common',
    [string]$IlSpy = '',
    [string]$Destination = $PSScriptRoot
)

$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($IlSpy)) {
    $cmd = Get-Command ilspycmd -ErrorAction SilentlyContinue
    if ($cmd) {
        $IlSpy = $cmd.Source
    } else {
        $IlSpy = Join-Path $env:USERPROFILE '.dotnet\tools\ilspycmd.cmd'
    }
}
if (-not (Test-Path -LiteralPath $IlSpy)) {
    throw "ilspycmd not found. Install it via: dotnet tool install -g ilspycmd"
}

function Invoke-IlSpyExport {
    param(
        [string]$Kit,
        [string]$RelativeBinary,
        [string]$Stem,
        [string[]]$ExtraRefDirs = @()
    )
    $installation = Join-Path $Steam $Kit
    $binaryPath = Join-Path $installation $RelativeBinary
    if (-not (Test-Path -LiteralPath $binaryPath)) {
        throw "Missing binary: $binaryPath"
    }
    $output = Join-Path $Destination "$Kit\Decompiler\$Stem"
    $project = Join-Path $output 'managed-csharp'
    New-Item -ItemType Directory -Force -Path $project | Out-Null
    $logPath = Join-Path $output 'ilspy.log'

    $refArgs = @('--referencepath', (Join-Path $installation 'bin'))
    foreach ($relRef in $ExtraRefDirs) {
        $fullRef = Join-Path $installation $relRef
        if (Test-Path -LiteralPath $fullRef) {
            $refArgs += @('--referencepath', $fullRef)
        }
    }

    & $IlSpy --disable-updatecheck --nested-directories --project --outputdir $project @refArgs $binaryPath *> $logPath
    $fileCount = @(Get-ChildItem -LiteralPath $project -Recurse -File -Filter '*.cs' -ErrorAction SilentlyContinue).Count
    if ($LASTEXITCODE -ne 0 -or $fileCount -eq 0) {
        & $IlSpy --disable-updatecheck --nested-directories --outputdir $project @refArgs $binaryPath *> $logPath
        $fileCount = @(Get-ChildItem -LiteralPath $project -Recurse -File -Filter '*.cs' -ErrorAction SilentlyContinue).Count
    }
    if ($LASTEXITCODE -ne 0 -or $fileCount -eq 0) {
        throw "ILSpy did not export $Kit/$Stem. See $logPath."
    }
    "$fileCount C# files" | Set-Content (Join-Path $output 'managed-status.txt')
    Write-Output "$Kit/$Stem $fileCount C# files"
}

foreach ($kit in 'H3EK', 'H3ODSTEK') {
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\ManagedBlam.dll' -Stem 'ManagedBlam'
}

$bonoboRefs = @('bin\tools\bonobo', 'bin\tools\bonobo\BlamPlugin', 'bin\tools\bonobo\BonoboManagedBlamInterfaces')
foreach ($kit in 'H2AMPEK', 'H4EK', 'HREK') {
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'Foundation.exe' -Stem 'Foundation'
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'MegaloEdit.exe' -Stem 'MegaloEdit'
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\ManagedBlam.dll' -Stem 'ManagedBlam'
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\ManagedMegalo.dll' -Stem 'ManagedMegalo'
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\BlamPlugin\BlamPlugin.dll' -Stem 'BlamPlugin' -ExtraRefDirs $bonoboRefs
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\BonoboManagedBlamInterfaces\BonoboManagedBlamInterfaces.dll' -Stem 'BonoboManagedBlamInterfaces' -ExtraRefDirs $bonoboRefs
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\TAE.Shared.Tags.dll' -Stem 'TAE.Shared.Tags' -ExtraRefDirs $bonoboRefs
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\TAE.Shared.Tags.ManagedBlam.dll' -Stem 'TAE.Shared.Tags.ManagedBlam' -ExtraRefDirs $bonoboRefs
}

Invoke-IlSpyExport -Kit 'HREK' -RelativeBinary 'bin\tools\bonobo\Bungie.Schema.Blam.dll' -Stem 'Bungie.Schema.Blam' -ExtraRefDirs $bonoboRefs
Invoke-IlSpyExport -Kit 'HREK' -RelativeBinary 'bin\tools\bonobo\Bungie.Blam.dll' -Stem 'Bungie.Blam' -ExtraRefDirs $bonoboRefs
foreach ($kit in 'H2AMPEK', 'H4EK') {
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\Corinth.Schema.Blam.dll' -Stem 'Corinth.Schema.Blam' -ExtraRefDirs $bonoboRefs
    Invoke-IlSpyExport -Kit $kit -RelativeBinary 'bin\tools\bonobo\Corinth.Blam.dll' -Stem 'Corinth.Blam' -ExtraRefDirs $bonoboRefs
}
