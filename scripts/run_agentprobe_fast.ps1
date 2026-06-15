$ErrorActionPreference = "Stop"

Push-Location (Split-Path -Parent $PSScriptRoot)
try {
  python -m agentprobe --heuristic --print
} finally {
  Pop-Location
}
