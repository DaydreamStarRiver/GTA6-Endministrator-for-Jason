[CmdletBinding()]
param(
    [string]$Python = "python"
)
$ErrorActionPreference = 'Stop'
$tool = Join-Path $PSScriptRoot 'manage.py'
& $Python -I -B $tool verify
if ($LASTEXITCODE -ne 0) { throw "Endministrator verify failed ($LASTEXITCODE)" }
