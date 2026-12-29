$asm = [System.Reflection.Assembly]::LoadFrom("<PROJECT_ROOT>\installed\save patcher\NFSC-SavePatcher\NFSC-SavePatcher.exe")
foreach ($t in $asm.GetTypes()) {
    if ($t.Name -notlike "<*" -and $t.Namespace -notlike "*Properties*") {
        Write-Host "TYPE: $($t.FullName)"
        foreach ($m in $t.GetMethods([System.Reflection.BindingFlags]::Public -bor [System.Reflection.BindingFlags]::NonPublic -bor [System.Reflection.BindingFlags]::Instance -bor [System.Reflection.BindingFlags]::Static -bor [System.Reflection.BindingFlags]::DeclaredOnly)) {
            $ps = ($m.GetParameters() | ForEach-Object { $_.ParameterType.Name + " " + $_.Name }) -join ", "
            Write-Host "  $($m.ReturnType.Name) $($m.Name)($ps)"
        }
    }
}
