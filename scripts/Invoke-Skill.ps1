<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-mobile-thumb-zone-ergonomics.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-mobile-thumb-zone-ergonomics'
)

$ErrorActionPreference = 'Stop'
$SkillId = '286'
$SkillSlug = 'uxd-mobile-thumb-zone-ergonomics'
$RepoUrl = 'https://github.com/vbc-official/uxd-mobile-thumb-zone-ergonomics.git'

$RequiredInputs = @(
    @{ Field = 'Platform Targets'; Detail = 'Mobile web (Safari/Chrome), iOS native, Android native, or cross-platform (React Native/Flutter).' },
    @{ Field = 'Key Mobile Flows'; Detail = 'Primary screens, bottom navigation, sticky CTAs, modals, and form inputs.' },
    @{ Field = 'Device Viewport Range'; Detail = 'Smallest supported width (e.g., 320px/360px) up to large phablets and foldables.' },
    @{ Field = 'Context of Use'; Detail = 'Seated browsing vs. on-the-move one-handed use or gloved/outdoor conditions.' }
)
$Checklist = @(
    'Thumb-zone audit map showing Natural, Stretch, and Hard-to-Reach placement of all primary actions.',
    'Touch-target specification confirming >= 44-48px hit areas and >= 8px gaps across all components.',
    'Safe-area and virtual-keyboard docking spec using env(safe-area-inset-*) and dvh units.',
    'Hover-elimination and gesture-safety checklist for mobile parity.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Touch Target Sizing, Safe Areas, and One-Handed Mobile Ergonomics'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
