# Lancement environnement de developpement (Windows PowerShell)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot

Write-Host "[1/2] Demarrage backend FastAPI..."
$backend = Start-Process -PassThru -WindowStyle Normal `
    -WorkingDirectory (Join-Path $root "backend") `
    -FilePath "uvicorn" -ArgumentList "app.main:app", "--reload", "--port", "8000"

Start-Sleep -Seconds 2

Write-Host "[2/2] Demarrage frontend Vite..."
Push-Location (Join-Path $root "frontend")
npm run dev
Pop-Location

# Stop backend si on quitte
Stop-Process -Id $backend.Id -ErrorAction SilentlyContinue
