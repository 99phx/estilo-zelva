# Instala a skill animacao-cel-3d num workspace do Google Antigravity (Windows).
#   powershell -ExecutionPolicy Bypass -File instalar.ps1 -Workspace C:\caminho\do\workspace
#   powershell -ExecutionPolicy Bypass -File instalar.ps1 -Global
param([string]$Workspace = (Get-Location).Path, [switch]$Global)
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$skills = Join-Path $aqui "..\..\plugin\skills"
if ($Global) {
  $destS = Join-Path $HOME ".gemini\config\skills"; $destR = Join-Path $HOME ".gemini\config\rules"
} else {
  $destS = Join-Path $Workspace ".agents\skills"; $destR = Join-Path $Workspace ".agents\rules"
}
New-Item -ItemType Directory -Force -Path $destS, $destR | Out-Null
Get-ChildItem -Directory $skills | ForEach-Object {
  $alvo = Join-Path $destS $_.Name
  if (Test-Path $alvo) { Remove-Item -Recurse -Force $alvo }
  Copy-Item -Recurse $_.FullName $alvo
  Write-Output "skill: $alvo"
}
Copy-Item (Join-Path $aqui "regra_animacao_cel_3d.md") (Join-Path $destR "animacao-cel-3d.md") -Force
Write-Output "regra: $(Join-Path $destR 'animacao-cel-3d.md')"
Write-Output "Pronto. No Antigravity, peca: 'use a skill animacao-cel-3d e rode o exemplo do vidro'."
