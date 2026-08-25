param(
  [Parameter(ValueFromRemainingArguments = $true)]
  [string[]]$Args
)

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Resolve-Path (Join-Path $ScriptDir '..')
$Python = $null
$Candidates = @()
if ($env:PYTHON) {
  $Candidates += $env:PYTHON
}
$PythonCommand = Get-Command python -ErrorAction SilentlyContinue
if ($PythonCommand) {
  $Candidates += $PythonCommand.Source
}
$PyCommand = Get-Command py -ErrorAction SilentlyContinue
if ($PyCommand) {
  $Candidates += $PyCommand.Source
}
foreach ($Candidate in $Candidates) {
  & $Candidate --version *> $null
  if ($LASTEXITCODE -eq 0) {
    $Python = $Candidate
    break
  }
}
if (-not $Python) {
  Write-Error 'Python was not found. Set $env:PYTHON or install python on PATH.'
  exit 127
}

& $Python (Join-Path $ScriptDir 'commune_skills.py') --repo $RepoRoot @Args
exit $LASTEXITCODE
