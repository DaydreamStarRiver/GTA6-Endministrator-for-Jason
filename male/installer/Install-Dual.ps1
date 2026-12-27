[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Vodka,
    [Parameter(Mandatory=$true)][string]$SiZip,
    [string]$Python = "python",
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$tool = Join-Path $PSScriptRoot 'dual\pair.py'
$extra = @()
if ($DryRun) { $extra += '--dry' }
& $Python -I -B $tool --si $SiZip --app $Vodka @extra
if ($LASTEXITCODE -ne 0) { throw "Dual install failed ($LASTEXITCODE)" }
