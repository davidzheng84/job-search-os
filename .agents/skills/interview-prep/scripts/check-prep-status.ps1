#Requires -Version 5.1
param(
    [string]$TrackerPath = (Join-Path (Get-Location) 'data/job-tracker.md'),
    [string]$ApplicationsRoot = (Join-Path (Get-Location) 'data/applications'),
    [switch]$Json
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $TrackerPath)) {
    throw "Job tracker not found: $TrackerPath"
}
if (-not (Test-Path -LiteralPath $ApplicationsRoot)) {
    throw "Applications folder not found: $ApplicationsRoot"
}

$tracker = Get-Content -LiteralPath $TrackerPath -Raw
$activeSection = if ($tracker -match '(?s)## Active Applications\s*\r?\n(.*?)(?=## |\z)') { $Matches[1] } else { '' }
$rows = @()

foreach ($line in $activeSection -split "`r?`n") {
    if ($line -match '^\|\s*\d+\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*\*?\*?([^|]*?)\*?\*?\s*\|') {
        $rows += [pscustomobject]@{
            Date = $Matches[1].Trim()
            Company = $Matches[2].Trim()
            Role = $Matches[3].Trim()
            Source = $Matches[4].Trim()
            Status = ($Matches[5] -replace '\*', '').Trim()
        }
    }
}

$attentionStatuses = @('Phone Screen', 'Interview', 'Final Round')
$folders = Get-ChildItem -LiteralPath $ApplicationsRoot -Directory -ErrorAction SilentlyContinue
$issues = @()

foreach ($row in $rows) {
    if ($attentionStatuses -notcontains $row.Status) { continue }
    $token = $row.Company -replace '[^A-Za-z0-9]', ''
    $folder = $folders | Where-Object { ($_.Name -replace '[^A-Za-z0-9]', '') -match [regex]::Escape($token) } | Select-Object -First 1
    if (-not $folder) {
        $issues += [pscustomobject]@{ Type='NO_FOLDER'; Company=$row.Company; Role=$row.Role; Status=$row.Status; Message='Create or reconcile the application folder.' }
        continue
    }

    $prep = Join-Path $folder.FullName 'interview-prep'
    $brief = Join-Path $prep 'brief.md'
    if (-not (Test-Path -LiteralPath $brief)) {
        $issues += [pscustomobject]@{ Type='NEEDS_BRIEF'; Company=$row.Company; Role=$row.Role; Status=$row.Status; Message="Run interview-prep prep for $($folder.Name)." }
        continue
    }

    $age = (Get-Date) - (Get-Item -LiteralPath $brief).LastWriteTime
    if ($age.TotalDays -gt 14) {
        $issues += [pscustomobject]@{ Type='STALE_BRIEF'; Company=$row.Company; Role=$row.Role; Status=$row.Status; Message="Brief is $([math]::Round($age.TotalDays)) days old." }
    }
}

if ($Json) {
    @($issues) | ConvertTo-Json -Depth 3
} elseif ($issues.Count -eq 0) {
    Write-Output 'No interview-prep gaps found.'
} else {
    $issues | ForEach-Object { Write-Output "[$($_.Type)] $($_.Company) / $($_.Role): $($_.Message)" }
}
