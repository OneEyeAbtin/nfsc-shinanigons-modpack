$ErrorActionPreference = "Stop"
$binRunner = "<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe"
$nfsmsRunner = "<SCRATCH_DIR>\run_nfsms.py"
$customDir = "<SCRATCH_DIR>\custom_cars"
$base = "<PROJECT_ROOT>\Shinanigons\BASE_NFSC"
$u = "<PROJECT_ROOT>\Shinanigons\_unpacked"
$raw = "<PROJECT_ROOT>\raw\Need for Speed Carbon"

function Run-Bin($label, $script, [string[]]$choices = @()) {
    Write-Output "`n================ $label ================"
    & $binRunner $script $base @choices
    if ($LASTEXITCODE -ne 0) { throw "$label failed with exit $LASTEXITCODE" }
}

function Run-Nfsms($label, $script, [string[]]$extra = @()) {
    Write-Output "`n================ $label ================"
    python $nfsmsRunner $script $base @extra
    if ($LASTEXITCODE -ne 0) { throw "$label failed with exit $LASTEXITCODE" }
}

# Stage SECONDARY_LOGO_TERZO.dds next to custom Binary script (using -LiteralPath!)
Copy-Item -LiteralPath "$u\Lamborghini Terzo Millennio[+ADDON]\ADDON\Resources\NFSC\FrontEnd\FrontEndTextures\8D08770D\SECONDARY_LOGO_TERZO.dds" -Destination "$customDir\SECONDARY_LOGO_TERZO.dds" -Force

# 1. Koenigsegg Agera (Binary + VLT + EC config)
Run-Bin "CAR 1a. Koenigsegg Agera (Binary)" "$u\agera\AGERA MOD\binary-install.end" @("Install")
Run-Nfsms "CAR 1b. Koenigsegg Agera (VLT)" "$u\agera\AGERA MOD\OGVI-install.nfsms" @("agera=install")
New-Item -ItemType Directory -Path "$base\scripts\ExtendedCustomizationCars" -Force | Out-Null
Copy-Item -LiteralPath "$u\agera\AGERA MOD\ExtendedCustomizationCars\AGERA" -Destination "$base\scripts\ExtendedCustomizationCars\AGERA" -Force
Write-Output "Copied Agera EC config -> scripts\ExtendedCustomizationCars\AGERA"

# 2. Mazda RX-7 4.0 (EC replacer for vanilla RX7)
Run-Bin "CAR 2a. Mazda RX-7 4.0 (Binary)" "$u\mazda rx7\RX7\install.end"
Run-Nfsms "CAR 2b. Mazda RX-7 4.0 (VLT)" "$u\mazda rx7\RX7\isntall.nfsms"

# 3 & 4. Lamborghini Terzo Millennio (+ADDON) & Mazda RX-7 RZ Rocketbunny (+ADDON)
Run-Bin "CAR 3a+4a. Terzo Millennio + RX7RZ (Binary 2.9.0 non-destructive)" "$customDir\terzo_rx7rz_launch.end"
Run-Nfsms "CAR 3b. Lamborghini Terzo Millennio (VLT + Files)" "$u\Lamborghini Terzo Millennio[+ADDON]\ADDON\Install.nfsms"
# Copy RX7RZ Rocketbunny files + VLT
New-Item -ItemType Directory -Path "$base\CARS\RX7RZ" -Force | Out-Null
Copy-Item -LiteralPath "$u\Mazda RX7RZ (ADDON) + Rocketbunny kit\RZ Version 2.0\CARS\RX7RZ\GEOMETRY.bin" -Destination "$base\CARS\RX7RZ\GEOMETRY.BIN" -Force
Copy-Item -LiteralPath "$u\Mazda RX7RZ (ADDON) + Rocketbunny kit\RZ Version 2.0\CARS\RX7RZ\TEXTURES.bin" -Destination "$base\CARS\RX7RZ\TEXTURES.BIN" -Force
Copy-Item -LiteralPath "$u\Mazda RX7RZ (ADDON) + Rocketbunny kit\RZ Version 2.0\CARS\RX7RZ\VINYLS.BIN" -Destination "$base\CARS\RX7RZ\VINYLS.BIN" -Force
Write-Output "Copied RX7RZ Rocketbunny GEOMETRY/TEXTURES/VINYLS -> CARS\RX7RZ\"
Run-Nfsms "CAR 4b. Mazda RX-7 RZ Rocketbunny (VLT)" "$customDir\rx7rz_addon.nfsms"

# 5. Elongated Automobile Catalogue — 19_Zonda F update (EC Zonda F upgrade)
Run-Bin "CAR 5a. EAC Pagani Zonda F (Binary)" "$u\elongated automobile catalogue\EAC\19_Zonda F update\main\binary_setup.end" @("Install")
Run-Nfsms "CAR 5b. EAC Pagani Zonda F (VLT)" "$u\elongated automobile catalogue\EAC\19_Zonda F update\main\vlt_setup.nfsms" @("stuff=install")

# 6. Rybetasz's Addon Car Pack (10 addon cars)
Run-Bin "CAR 6a. Rybetasz's Addon Car Pack (Binary)" "$u\Rybetasz's Addon Car Pack\rybetasz's car pack\install.end"
Run-Nfsms "CAR 6b. Rybetasz's Addon Car Pack (VLT + Files)" "$u\Rybetasz's Addon Car Pack\rybetasz's car pack\install.nfsms"

# Final Base Guardrail Check
Copy-Item -LiteralPath "$raw\dinput8.dll" -Destination "$base\dinput8.dll" -Force
Copy-Item -LiteralPath "$u\unlimiter\Binary\scripts\NFSCUnlimiter.asi" -Destination "$base\scripts\NFSCUnlimiter.asi" -Force
Write-Output "`n=== ALL ADD-ON CARS INSTALLED! ==="
Get-ChildItem -LiteralPath "$base\CARS" -Directory | Where-Object { $_.Name -in @('AGERA','TERZO','RX7','RX7RZ','ZONDA','VEYRON','R8LMS','BMWM3CSL','BMWM6','VANTAGE','CONSS10','GTIMK1','911RSR','200SX','2000GTR') } | Select-Object Name
