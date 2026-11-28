<#
.SYNOPSIS
Installs RoundTable into a project folder (Windows PowerShell).

.DESCRIPTION
Copies the core and the modules of one language into <Target>\roundtable,
then creates or extends CLAUDE.md (and optionally AGENTS.md and the Cursor rule)
so the AI reads the core once per session. It never overwrites an existing
file unless you pass -Force, uses no network and deletes nothing.

.EXAMPLE
.\install.ps1 -Lang pt-br -Target C:\projects\my-app

.EXAMPLE
.\install.ps1 -Lang en -Tools all -DryRun
#>
param(
  [string]$Target = (Get-Location).Path,
  [ValidateSet('en', 'pt-br', 'es')][string]$Lang = 'en',
  [string[]]$Tools = @('claude'),
  [switch]$DryRun,
  [switch]$Force
)

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $here $Lang
if (-not (Test-Path (Join-Path $src 'CORE.md'))) { throw "Language folder not found: $src" }
if (-not (Test-Path $Target -PathType Container)) { throw "Target folder not found: $Target" }
$Target = (Resolve-Path $Target).Path
if ($Tools -contains 'all') { $Tools = @('claude', 'agents', 'cursor') }
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Say($message) { Write-Host $message }
function Read-Lf($path) { [IO.File]::ReadAllText($path) -replace "`r`n", "`n" }
function Write-Lf($path, $text) {
  if ($DryRun) { return }
  $dir = Split-Path $path -Parent
  if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
  [IO.File]::WriteAllText($path, $text, $utf8)
}

if ($DryRun) { Say 'Dry run: nothing will be written.' }

# 1) core and modules
$dest = Join-Path $Target 'roundtable'
if ((Test-Path $dest) -and -not $Force) {
  Say 'roundtable/ already exists and was left as it is (use -Force to update it).'
} else {
  $files = Get-ChildItem $src -Recurse -File | Where-Object { $_.FullName -notmatch '[\\/]adapters[\\/]' }
  foreach ($f in $files) {
    $rel = $f.FullName.Substring($src.Length).TrimStart('\', '/')
    Write-Lf (Join-Path $dest $rel) (Read-Lf $f.FullName)
  }
  Say "roundtable/ installed ($Lang, $(@($files).Count) files)."
}

# 2) adapters
function Add-Pointer($file, $adapter) {
  $name = Split-Path $file -Leaf
  $text = Read-Lf $adapter
  if (Test-Path $file) {
    $current = Read-Lf $file
    if ($current -match 'roundtable/CORE\.md') { Say "$name already points to RoundTable."; return }
    $body = (($text -split "`n") | Where-Object { $_ -notmatch '^# ' }) -join "`n"
    Write-Lf $file ($current.TrimEnd() + "`n`n" + $body.Trim() + "`n")
    Say "$name existed: the RoundTable lines were added at the end."
  } else {
    Write-Lf $file $text
    Say "$name created."
  }
}

if ($Tools -contains 'claude') { Add-Pointer (Join-Path $Target 'CLAUDE.md') (Join-Path $src 'adapters\CLAUDE.md') }
if ($Tools -contains 'agents') { Add-Pointer (Join-Path $Target 'AGENTS.md') (Join-Path $src 'adapters\AGENTS.md') }
if ($Tools -contains 'cursor') {
  $rule = Join-Path $Target '.cursor\rules\roundtable.mdc'
  if ((Test-Path $rule) -and -not $Force) { Say 'Cursor rule already exists and was left as it is.' }
  else { Write-Lf $rule (Read-Lf (Join-Path $src 'adapters\cursor\roundtable.mdc')); Say 'Cursor rule created.' }
}

Say ''
Say 'Done. Open your AI tool in this folder and work as usual: it reads roundtable/CORE.md once per session.'
