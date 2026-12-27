[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Build,
    [Parameter(Mandatory=$true)][string]$AdminFCharacter,
    [Parameter(Mandatory=$true)][string]$Snapshot,
    [Parameter(Mandatory=$true)][string]$OutDir,
    [string]$Python='python'
)
$ErrorActionPreference='Stop'
& $Python -B (Join-Path $PSScriptRoot 'release.py') $Build $AdminFCharacter $Snapshot $OutDir
if ($LASTEXITCODE) { throw 'Build failed. Do not distribute partial output.' }
