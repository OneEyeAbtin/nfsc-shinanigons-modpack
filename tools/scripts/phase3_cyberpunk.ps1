$ErrorActionPreference = "Stop"
$binRunner = "<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe"
$nfsmsRunner = "<SCRATCH_DIR>\run_nfsms.py"
$omtRunner = "<SCRATCH_DIR>\run_omt.py"
$verA = "<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"
$u = "<PROJECT_ROOT>\Shinanigons\_unpacked"
$raw = "<PROJECT_ROOT>\raw\Need for Speed Carbon"

Write-Output "=== VER A - 1a. Cyberdized Projekt Part 1 (OMT) ==="
python $omtRunner "$u\Cyberdized Projekt\Main Files\Launch-Part-1-(OMT).omt" $verA
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "`n=== VER A - 1b. Cyberdized Projekt Part 2 (Binary - TexWizard) ==="
& $binRunner "$u\Cyberdized Projekt\Main Files\Launch-Part-2-(Binary).end" $verA "TexWizard" "Install"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "`n=== VER A - 1c. Cyberdized Projekt Misc (Binary: Logo, Skip Plates, Flares, Frontend, Soundtrack) ==="
& $binRunner "$u\Cyberdized Projekt\Miscellaneous\Launch-Misc-(Binary).end" $verA "Install" "Skip" "Install" "Install" "Install"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "`n=== VER A - 1d. Cyberdized Projekt Misc (VLT: Custom Lamppost Flares + Custom Trax) ==="
python $nfsmsRunner "$u\Cyberdized Projekt\Miscellaneous\Launch-Misc-(VLT).nfsms" $verA base=none ecardef=none camshake=none flarefx=inst trax=inst
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "`n=== VER A - 2a. 8K HDRI Skyboxes Part 1 (OMT) ==="
python $omtRunner "$u\8K HDRI Skyboxes\NFSC-8KHDRI\NFSC-8KHDRI (PART 1).omt" $verA
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Output "`n=== VER A - 2b. 8K HDRI Skyboxes Part 2 (Binary - Style 1) ==="
& $binRunner "$u\8K HDRI Skyboxes\NFSC-8KHDRI\NFSC-8KHDRI (PART 2).end" $verA "Style 1"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# Guardrails check
Copy-Item -LiteralPath "$raw\dinput8.dll" -Destination "$verA\dinput8.dll" -Force
Write-Output "`n=== VER A (CYBERPUNK) VERIFICATION ==="
Write-Output "TexWizard.asi: $(Test-Path -LiteralPath "$verA\scripts\TexWizard.asi")"
Write-Output "TexWizard.json: $(Get-Content -LiteralPath "$verA\scripts\TexWizard.json" -Raw)"
Write-Output "Cyberdized pack files: $((Get-ChildItem -LiteralPath "$verA\TRACKS\TexturePacks\Cyberdized" -Recurse -File).Count)"
Write-Output "CB_MUS_0.mus size: $((Get-Item -LiteralPath "$verA\SOUND\PFDATA\CB_MUS_0.mus").Length / 1MB) MB"
$verASize = (Get-ChildItem -LiteralPath $verA -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1GB
$freeGB = (Get-Item .).PSDrive.Free / 1GB
Write-Output ("Cyberpunk Size: {0:N2} GB | Disk Free: {1:N2} GB" -f $verASize, $freeGB)
