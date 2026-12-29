$ErrorActionPreference = "Stop"
$binRunner = "<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe"
$nfsmsRunner = "<SCRATCH_DIR>\run_nfsms.py"
$verB = "<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
$u = "<PROJECT_ROOT>\Shinanigons\_unpacked"
$raw = "<PROJECT_ROOT>\raw\Need for Speed Carbon"

function Run-Bin($label, $script, [string[]]$choices = @()) {
    Write-Output "`n================ $label ================"
    & $binRunner $script $verB @choices
    if ($LASTEXITCODE -ne 0) { throw "$label failed with exit $LASTEXITCODE" }
}

function Run-Nfsms($label, $script, [string[]]$extra = @()) {
    Write-Output "`n================ $label ================"
    python $nfsmsRunner $script $verB @extra
    if ($LASTEXITCODE -ne 0) { throw "$label failed with exit $LASTEXITCODE" }
}

# 1. Project Palmont (PP v1.6.2 FIX: Binary + 3 VLT + DXVK; TexWizard skipped since TexturePacks\PP_v1.6.2 not present)
# (1a Binary & 1b BetterWindEffect already succeeded cleanly!)
Run-Nfsms "VER B - 1c. Project Palmont FIX - Better_flames (VLT)" "$u\project palmont\FIX\Addition installations\Better_flames.nfsms" @("--allow-errors")
Run-Nfsms "VER B - 1d. Project Palmont FIX - PP_flares (VLT)" "$u\project palmont\FIX\Addition installations\PP_flares.nfsms" @("--allow-errors")
Copy-Item -LiteralPath "$u\project palmont\FIX\d3d9.dll" -Destination "$verB\d3d9.dll" -Force
Copy-Item -LiteralPath "$u\project palmont\FIX\dxvk.conf" -Destination "$verB\dxvk.conf" -Force
Write-Output "Copied Project Palmont FIX DXVK (d3d9.dll + dxvk.conf)"

# 2. SCPhysics
Copy-Item -LiteralPath "$u\scphysics\SpeedCarbonPHYSHZ\SpeedCarbonPhys.asi" -Destination "$verB\scripts\SpeedCarbonPhys.asi" -Force
Copy-Item -LiteralPath "$u\scphysics\SpeedCarbonPHYSHZ\SpeedCarbonPhys.ini" -Destination "$verB\scripts\SpeedCarbonPhys.ini" -Force
Write-Output "`n================ VER B - 2. SCPhysics ================"
Write-Output "Copied SpeedCarbonPhys.asi + SpeedCarbonPhys.ini (PhysicsHZ = 120)"

# 3. Carbon Daytime Rockport
Copy-Item -LiteralPath "$u\carbon daytime rockport\CarbonDaytimeRockport\SpeedCarbonDaytimeRockport.asi" -Destination "$verB\scripts\SpeedCarbonDaytimeRockport.asi" -Force
Copy-Item -LiteralPath "$u\carbon daytime rockport\CarbonDaytimeRockport\SpeedCarbonDaytime.ini" -Destination "$verB\scripts\SpeedCarbonDaytime.ini" -Force
Write-Output "`n================ VER B - 3. Carbon Daytime Rockport ================"
Write-Output "Copied SpeedCarbonDaytimeRockport.asi + SpeedCarbonDaytime.ini"

# 4. SunRise 1.3 (Binary - Vanilla map)
Run-Bin "VER B - 4. SunRise 1.3 (Binary)" "$u\sunrise\SunRise\install.end" @("Vanilla map")
# Set ShaderReload = 35 (END key) in SunRise.ini per Next Gen FX README
$srIni = "$verB\scripts\SunRise.ini"
$srTxt = Get-Content -LiteralPath $srIni -Raw
$srTxt = [regex]::Replace($srTxt, '(?im)^(\s*ShaderReload\s*=\s*)\S+', '${1}35')
Set-Content -LiteralPath $srIni -Value $srTxt -NoNewline
Write-Output "Updated SunRise.ini: ShaderReload = 35 (END key)"

# 5. Time of Night 1.1 (Binary - Blend filters)
Run-Bin "VER B - 5. Time of Night 1.1 (Binary)" "$u\time of night\install.end" @("Blend filters")

# 6. Next Gen FX 2.1 (SUNRISE & REDUX install + Bonus Flares + Emitter Overhaul 1-3)
Write-Output "`n================ VER B - 6a. Next Gen FX 2.1 (SUNRISE & REDUX files) ================"
if (Test-Path -LiteralPath "$verB\FX") { Remove-Item -LiteralPath "$verB\FX" -Recurse -Force }
Copy-Item -LiteralPath "$u\next gen fx\SUNRISE & REDUX\FX" -Destination "$verB\FX" -Recurse -Force
Get-ChildItem -LiteralPath "$u\next gen fx\SUNRISE & REDUX\SCRIPTS" -File | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination (Join-Path "$verB\scripts" $_.Name) -Force
    Write-Output "  Copied scripts\$($_.Name)"
}
Run-Bin "VER B - 6b. Next Gen FX 2.1 - Bonus Flares (Binary)" "$u\next gen fx\Flares\Binary Install.end"
Run-Nfsms "VER B - 6c. Next Gen FX 2.1 - Emitter Overhaul 1 (emitterdata)" "$u\next gen fx\Emitter Overhaul\1. emitterdata.nfsms" @("--allow-errors")
Run-Nfsms "VER B - 6d. Next Gen FX 2.1 - Emitter Overhaul 2 (emittergroup)" "$u\next gen fx\Emitter Overhaul\2. emittergroup.nfsms" @("--allow-errors")
Run-Nfsms "VER B - 6e. Next Gen FX 2.1 - Emitter Overhaul 3 (simsurface)" "$u\next gen fx\Emitter Overhaul\3. simsurface.nfsms" @("--allow-errors")

# Guardrails
Copy-Item -LiteralPath "$raw\dinput8.dll" -Destination "$verB\dinput8.dll" -Force
Copy-Item -LiteralPath "$u\unlimiter\Binary\scripts\NFSCUnlimiter.asi" -Destination "$verB\scripts\NFSCUnlimiter.asi" -Force

Write-Output "`n=== VER B (DODI) VERIFICATION ==="
Write-Output "d3d9.dll (DXVK): $(Test-Path -LiteralPath "$verB\d3d9.dll") | dxvk.conf: $(Test-Path -LiteralPath "$verB\dxvk.conf")"
Write-Output "FX files: $((Get-ChildItem -LiteralPath "$verB\FX" -Recurse -File).Count) | shaders files: $((Get-ChildItem -LiteralPath "$verB\shaders" -File).Count)"
Write-Output "Version B .asi scripts:"
Get-ChildItem -LiteralPath "$verB\scripts" -Filter "*.asi" | ForEach-Object { Write-Output "  $($_.Name) ($($_.Length) B)" }
$verBSize = (Get-ChildItem -LiteralPath $verB -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1GB
$freeGB = (Get-Item .).PSDrive.Free / 1GB
Write-Output ("Dodi Size: {0:N2} GB | Disk Free: {1:N2} GB" -f $verBSize, $freeGB)
