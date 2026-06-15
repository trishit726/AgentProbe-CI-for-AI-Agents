$ErrorActionPreference = "Stop"

Push-Location (Split-Path -Parent $PSScriptRoot)
try {
  python -m agentprobe --print
} finally {
  Pop-Location
}
