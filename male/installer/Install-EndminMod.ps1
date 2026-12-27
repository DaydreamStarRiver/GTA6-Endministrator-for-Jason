[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Vodka,
    [string]$Python = "python",
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$tool = Join-Path $PSScriptRoot 'manage.py'
$extra = @()
if ($DryRun) { $extra += '--dry' }
& $Python -I -B $tool install --app $Vodka @extra
if ($LASTEXITCODE -ne 0) { throw "Endministrator install failed ($LASTEXITCODE)" }
