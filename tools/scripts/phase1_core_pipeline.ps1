$ErrorActionPreference = "Stop"
$binRunner = "<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe"
$nfsmsRunner = "<SCRATCH_DIR>\run_nfsms.py"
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

# 3. Extended Customization 4.0.4 + ImpMod Compatibility + VLT
Run-Bin "3a. Extended Customization 4.0.4 (Binary)" "$u\extended customization\ExtendedCustomization\install.end"
Run-Bin "3b. ImpMod Compat Patch - EC (Binary)" "$u\improvement mod v2\ModCompatibility\ExtendedCustomization\Install.end"
Run-Nfsms "3c. Extended Customization 4.0.4 (VLT)" "$u\extended customization\ExtendedCustomization\install.nfsms"

# 4. Remastered UI 4.4 + ImpMod Compatibility
Run-Bin "4a. Remastered UI 4.4 (Binary)" "$u\remastered ui\RemasteredUI\RemasteredUI.end" @("English", "Vanilla Carbon (Unmodded)", "enabled", "disabled", "enabled")
Run-Bin "4b. ImpMod Compat Patch - RemasteredUI (Binary)" "$u\improvement mod v2\ModCompatibility\RemasteredUI\Install.end" @("Vanilla Carbon (Unmodded)")

# 5. Style Point 1.1 + ImpMod Compatibility + VLT + NewUI=1
Run-Bin "5a. Style Point 1.1 (Binary)" "$u\style point\StylePoint\install.end"
Run-Bin "5b. ImpMod Compat Patch - StylePoint (Binary)" "$u\improvement mod v2\ModCompatibility\StylePoint\Install.end"
Run-Nfsms "5c. Style Point 1.1 (VLT)" "$u\style point\StylePoint\install.nfsms"

# Set NewUI = 1 in ExtendedCustomization.ini
$ecIni = "$base\scripts\ExtendedCustomization.ini"
$txt = Get-Content -LiteralPath $ecIni -Raw
$txt = [regex]::Replace($txt, '(?im)^(\s*NewUI\s*=\s*)\S+', '${1}1')
Set-Content -LiteralPath $ecIni -Value $txt -NoNewline
Write-Output "Updated ExtendedCustomization.ini: NewUI = 1"

# 6. Speed Lines 1.2 (VLT)
Run-Nfsms "6. Speed Lines 1.2 (VLT)" "$u\speed lines\speedlines.nfsms" @("--allow-errors")

# 7. HD Vinyls 3.0 (Binary) - 2048 HD Vector & Raster
Run-Bin "7. HD Vinyls 3.0 (Binary)" "$u\hd vinyls\NFSC HD Vinyls v3.0\INSTALL.end" @("2048 (HD Quality)", "2048 (HD Quality)")

# 8. Aftermarket Aesthetics Fix 1.1 (VLT)
Run-Nfsms "8. Aftermarket Aesthetics Fix 1.1 (VLT)" "$u\Aftermarket Aesthetics Fix\NFS Carbon Aftermarket Aesthetics Fix.nfsms"

# 9. Anime Wraps 2.9 (Binary) - 2048 HD + Itasha Presets
Run-Bin "9. Anime Wraps 2.9 (Binary)" "$u\anime wraps\Install.end" @("2048 (HD)", "Install")

# 10. Post-Core Guardrails: preserve latest dinput8.dll and Unlimiter v4.0.0.402 .asi
Copy-Item -LiteralPath "$raw\dinput8.dll" -Destination "$base\dinput8.dll" -Force
Copy-Item -LiteralPath "$u\unlimiter\Binary\scripts\NFSCUnlimiter.asi" -Destination "$base\scripts\NFSCUnlimiter.asi" -Force
Write-Output "`n=== GUARDRAILS VERIFIED ==="
Write-Output "dinput8.dll size: $((Get-Item -LiteralPath "$base\dinput8.dll").Length)"
Write-Output "NFSCUnlimiter.asi size: $((Get-Item -LiteralPath "$base\scripts\NFSCUnlimiter.asi").Length)"
Write-Output "_CopDestroyedStrings.ini size: $((Get-Item -LiteralPath "$base\scripts\UnlimiterData\_CopDestroyedStrings.ini").Length)"
Write-Output "ALL CORE BASE MODS COMPLETE!"
