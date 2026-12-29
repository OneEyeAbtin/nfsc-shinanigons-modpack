param([string]$targetDir)
$ErrorActionPreference = "Stop"
$scratch = '<SCRATCH_DIR>'
$binRunner = "$scratch\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe"
$nfsms = "$scratch\run_nfsms.py"
$ogvi = "$scratch\OgviAutoRunner\bin\Release\net9.0-windows\OgviAutoRunner.exe"
$eac = '<PROJECT_ROOT>\Shinanigons\_unpacked\elongated automobile catalogue\EAC'

$cars = @(
    '01_Veyron 16.4',
    '02_787B',
    '03_288 GTO',
    '04_Countach 5000 QV',
    '06_R33 GTS',
    '07_Mustang RTR',
    '08_FXX 2005',
    '09_F1 GTR',
    '10_Diablo SV',
    '14_CCXR',
    '15_Reventon',
    '16_M1 Procar',
    '17_GTO Judge',
    '18_F40N'
)

$okCars = 0
foreach ($c in $cars) {
    Write-Output "`n=== Installing EAC $c -> $targetDir ==="
    & $binRunner "$eac\$c\main\binary_setup.end" $targetDir "Install"
    if ($LASTEXITCODE -ne 0) { throw "Binary failed for $c (exit $LASTEXITCODE)" }
    python $nfsms "$eac\$c\main\vlt_setup.nfsms" $targetDir "stuff=install" "--allow-errors"
    if ($LASTEXITCODE -ne 0) { throw "VLT failed for $c (exit $LASTEXITCODE)" }
    $okCars++
}

# Register all 14 EAC car_unlocks inside gameplay rewards/car_unlocks Children (73 -> 87)
$unlocks = @(
    'rewards/car_unlocks/s2u164',
    'rewards/car_unlocks/rr3787',
    'rewards/car_unlocks/tdf288',
    'rewards/car_unlocks/rr3countach',
    'rewards/car_unlocks/j2r33',
    'rewards/car_unlocks/s2urtr',
    'rewards/car_unlocks/s1fxx',
    'rewards/car_unlocks/rr3f1gtr',
    'rewards/car_unlocks/cmwdiablo',
    'rewards/car_unlocks/hp2010ccxr',
    'rewards/car_unlocks/s2ureventon',
    'rewards/car_unlocks/pc15procar',
    'rewards/car_unlocks/j2judge',
    'rewards/car_unlocks/heatf40'
)
$lines = @("resize_field gameplay rewards/car_unlocks Children 87")
for ($i = 0; $i -lt $unlocks.Count; $i++) {
    $idx = 73 + $i
    $lines += "update_field gameplay rewards/car_unlocks Children[$idx] $($unlocks[$i])"
}
$uPath = "$scratch\_eac_14_unlocks.nfsms"
$lines -join "`r`n" | Set-Content -LiteralPath $uPath -Encoding ASCII
& $ogvi $uPath "$targetDir\GLOBAL"
if ($LASTEXITCODE -ne 0) { throw "EAC unlock registration failed!" }

Write-Output "`n=== SUCCESS! Installed all $okCars EAC cars + Career unlocks into $targetDir ==="
