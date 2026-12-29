# Headless Tooling Setup (`tools/`)

All `.csproj` files inside `tools/` have had local machine paths replaced with placeholders so this repository stays portable and public-safe:

- `<BINARY_DIR>` → path to your local **Binary v2.9.0** directory (containing `Endscript.dll`, `Nikki.dll`, `CoreExtensions.dll`, `ILWrapper.dll`).
- `<OGVI_DIR>` → path to your local **OGVI / Attribulator.CLI v2.0.0** directory (containing `Attribulator.API.dll`, `VaultLib.Core.dll`, `plugins\...`).

## Contents

- **`BinaryAutoRunner/`** (`net9.0-windows`, `x64`): Headless runner for Binary `.end` endscripts using `Endscript.dll` + `Nikki.dll`.
- **`OgviAutoRunner/`** (`net9.0-windows`, `x86`): Headless runner for OGVI/Attribulator `.nfsms` ModScripts. Automatically promotes `GLOBAL\main\*` output back into `GLOBAL\*` (working around `CarbonProfile.SaveFiles()` behavior).
- **`cs_helpers/`**: Standalone C# inspection/diff helpers (`AuditBug`, `DiffLighting`, `DiffTpk`, `InspectAll`, `InspectRegera`, `InspectVlt`, `inspect_bin`, `inspect_ogvi`). Source files only (`bin/` and `obj/` excluded).
- **`scripts/`**: Reusable Python (`.py`), PowerShell (`.ps1`), and ModScript (`.nfsms`) automation scripts covering audits, TPK/DDS rebuilding, JDLZ safe compression, ReShade preset generation, and VLT patches.

## Running

1. Replace `<BINARY_DIR>` and `<OGVI_DIR>` in the `.csproj` files with your local tool directories.
2. Replace `<PROJECT_ROOT>` and `<USER_HOME>` placeholders in any script you intend to run.
3. Build with `dotnet build` (`net9.0-windows` SDK required).
4. **Always back up** your target game files (`GLOBAL\`, `FRONTEND\`, `CARS\`, `LANGUAGES\`, `SAVE\`) before running any mutating script.
