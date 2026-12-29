# Project Shinanigons — Build Log

- **Project Root:** `<PROJECT_ROOT>`
- **Build Root:** `<PROJECT_ROOT>\Shinanigons`
- **Started:** 2026-12-15
- **Untouched Sources Verified:** `raw\Need for Speed Carbon`, `raw\<BASE_GAME_ARCHIVE>`, `finilized\`, `mods\`

---

## Phase 0 — Unpack & Audit (Completed 2026-12-15)

### Environment & Tooling Check
- **Extractors:** 7-Zip 23.01 (`C:\Program Files (x86)\7-Zip\7z.exe`), WinRAR/UnRAR (`C:\Program Files\WinRAR\UnRAR.exe`), Python 3.12.
- **Unpack Result:** All 31 mod folders extracted/copied into `Shinanigons\_unpacked\` with **0 failures**.
  - Verified `Cyberdized Projekt\drive-download-20260213T232750Z-1-001.zip` + `-002.zip` (65 files, 2.88 GB) are 100% identical duplicates of `Cyberdized Projekt\Main Files` + `Miscellaneous`; removed duplicate `_unpacked\Cyberdized Projekt\_zips` (+2.88 GB reclaimed).
- **Disk Space:** 32.51 GB free (`raw` base game = 5.03 GB; `_unpacked` = 10.79 GB).
- **Raw Base Check (`raw\Need for Speed Carbon`):**
  - `NFSC.exe` PE header `Characteristics = 0x012F` → **`IMAGE_FILE_LARGE_ADDRESS_AWARE = True`** (4GB patch already applied!).
  - `dinput8.dll` = 2,209,280 B (latest Ultimate ASI Loader — newer than all bundled copies in script mods; DO NOT overwrite with older copies).
  - `scripts\NFSCarbon.WidescreenFix.asi` + `.ini` already present; `ImproveGamepadSupport = 0` already set.
  - `NFSC-SavePatcher` (`installed\save patcher\NFSC-SavePatcher`) is MaxHwoy's savegame editor for adding addon cars to *old* saves (`Config\` is empty); NOT an executable crash patch. New saves get addon cars automatically.
- **Installed Modding Tools (`<TOOLS_DIR>\`):**
  - `Binary` v2.9.0 (`Binary.exe`) — GUI User Mode `.end` runner.
  - `OGVI` + `Attribulator.CLI` v2.0.0 (`Attribulator.CLI.exe`, supports `apply-script-bin -p CARBON` for non-interactive `.nfsms` scripts!).
  - `NFS-VltEd` v4.6 (`NFS-VltEd.exe`).
- **Missing Tools / Files Flagged:**
  1. **OMT (Object Modifier Tool)** — required for Phase 3 (`Cyberdized Projekt` Part 1 & `8K HDRI Skyboxes` Part 1). Not found in `<TOOLS_DIR>`.
  2. **Ed - The Car Dealer (`Ed.exe`)** — required for `Lamborghini Terzo Millennio[+ADDON]` (`ADDON` variant). Not found in `<TOOLS_DIR>`.
  3. **Project Palmont v1.6.2 Main Texture Pack** — `mods\project palmont\PP v1.6.2 FIX.7z` (120.95 MB) is only the FIX patch; its `TexWizard.json` references `TexturePacks\PP_v1.6.2`, which is not included in the archive.

### Complete 31-Mod Classification

| # | Mod Folder | Target | Actual Install Method | Key Findings / Dependencies |
|---|---|---|---|---|
| 1 | `unlimiter` (v4.0.0.402) | BASE | **Binary** (`_NFSC-Unlimiter-Binary.end`) | Must install first. Keep v4.0.0.402 `.asi` (249 KB) if ImpMod overwrites with older 240 KB version. |
| 2 | `extra options` (v3.0.1.1338) | BASE | **Pure copy** (`scripts\*`) | Keep newer `dinput8.dll`. Set `ShowAllCarsInFE = 0` (mandatory for ImpMod), `ShowSpecialVinyls = 1` (for ImpMod/Anime Wraps). No FPS limit key exists here. |
| 3 | `hud adapter` | BASE | **Pure copy** (`NFSCHUDAdapter.asi` → `scripts\`) | Single `.asi`. |
| 4 | `motion blur control` (v1.5) | BASE | **Pure copy** (`Install\scripts\*`) | Keep newer `dinput8.dll`. |
| 5 | `Infinite Autosculpt Sliders` | BASE | **Pure copy** (`Files\scripts\NFSCASSliders.asi`) | Keep newer `dinput8.dll`. README notes known audio-settings bug. |
| 6 | `xinput` (Xtended Input) | BASE | **Pure copy** (`GLOBAL\*`, `scripts\*`) | Keep newer `dinput8.dll`. Requires WidescreenFix `ImproveGamepadSupport = 0`. |
| 7 | `custom hud` (v1.8.3) | BASE | **Pure copy** (`Install\CARS\*`, `Install\scripts\*`) | Keep newer `dinput8.dll`. |
| 8 | `NFS 2015 Speedo for Custom Hud mod` | BASE | **Pure copy** (`NFS15-C\` → `scripts\CustomHUD\NFS15-C\`) | Edit `scripts\CustomHud.ini`: `HUDpath = CustomHUD\NFS15-C\` (NOT `CustomHUD\skins`). |
| 9 | `hd reflections` | BASE | **Pure copy** (`NFSCHDReflections\scripts\*`) | Copy Carbon subfolder only. |
| 10 | `improvement mod v2` (2025-05-16) | BASE | **Binary** + **OGVI/VltEd** (interactive) | NOT drag-and-drop! Has bundled EC v4 checkbox — **UNCHECK** to install standalone EC 4.0.4 instead (per `ModCompatibility\Readme.txt`). Includes `ModCompatibility` Binary patches for EC, Remastered UI, and Style Point. |
| 11 | `extended customization` (v4.0.4) | BASE | **Binary** (`install.end`) + **OGVI** (`install.nfsms`, direct) | Install after Unlimiter & ImpMod V2, then apply ImpMod `ModCompatibility\ExtendedCustomization\Install.end`. |
| 12 | `remastered ui` (v4.4) | BASE | **Binary** (`RemasteredUI.end`) | Choose `Vanilla Carbon (Unmodded)`. Installs `NFSCHDContentSupport.asi`. Apply ImpMod `ModCompatibility\RemasteredUI\Install.end` after. |
| 13 | `style point` (v1.1) | BASE | **Binary** (`install.end`) + **OGVI/VltEd** (`install.nfsms`, direct) + `.ini` | Requires Remastered UI + EC first. Set `NewUI = 1` in `ExtendedCustomization.ini`. Apply ImpMod `ModCompatibility\StylePoint\Install.end` after. |
| 14 | `speed lines` (v1.2) | BASE | **OGVI/VltEd** (`speedlines.nfsms`, direct) | Requires Extended Customization first. Optional color `.nfsms` files available. |
| 15 | `hd vinyls` (v3.0) | BASE | **Binary** (`INSTALL.end`) | NOT drag-and-drop! Installs `NFSCHDVinyls.asi` + HD vinyl textures. |
| 16 | `Aftermarket Aesthetics Fix` (v1.1) | BASE | **OGVI/VltEd** (`*.nfsms`, direct) | NOT Binary! Pure `.nfsms` ModScript, explicitly compatible with Improvement Mod V2. |
| 17 | `anime wraps` (v2.9) | BASE | **Binary** (`Install.end`) | NOT drag-and-drop! Requires EC + `ShowSpecialVinyls = 1`. Options: 2048 vs 4096 res, optional Itasha presets. |
| 18 | `agera` | BASE | **Binary** (`binary-install.end`) + **OGVI** (`OGVI-install.nfsms`, interactive) + copy `ExtendedCustomizationCars\AGERA` | Install after ImpMod V2 + EC. |
| 19 | `Lamborghini Terzo Millennio[+ADDON]` | BASE | **Ed - The Car Dealer** + **VltEd/OGVI** (`ADDON`) OR `GALLARDO` replacer | **Blocker:** `ADDON` requires `Ed.exe` (missing). Awaiting user choice. |
| 20 | `elongated automobile catalogue` (EAC) | BASE | **Binary** + **OGVI/VltEd** (per car) | Contains 16 cars (15 addons + `19_Zonda F update` replacer requiring EC). Note `01_Veyron 16.4` conflicts with Rybetasz's `VEYRON`. Awaiting user choice (Zonda F only vs selected cars). |
| 21 | `mazda rx7` (`[NFSC]MazdaRX7_4.0`) | BASE | **Binary** (`RX7\install.end`) + **OGVI/VltEd** (`RX7\isntall.nfsms`, direct) | Complete replacer for vanilla `RX7`, requires EC. |
| 22 | `Mazda RX7RZ (ADDON) + Rocketbunny kit` | BASE? | **Incomplete update patch** (`CARS\RX7RZ\*.bin` only) | **Conflict/Missing Base:** Update v2.0 only; requires RX7RZ v1.0 base addon (not present). Recommend SKIP. |
| 23 | `Rybetasz's Addon Car Pack` | BASE | **Binary** (`install.end`) + **OGVI/VltEd** (`install.nfsms`, direct) | Adds 10 addon cars (`200SX`, `2000GTR`, `BMWM3CSL`, `BMWM6`, `R8LMS`, `VEYRON`, `VANTAGE`, `CONSS10`, `GTIMK1`, `911RSR`). |
| 24 | `Cyberdized Projekt` (v2.5) | VER A | **OMT** (`Launch-Part-1-(OMT).omt`) + **Binary** (`Launch-Part-2-(Binary).end`) + optional Misc (Binary + VLT) | **Blocker:** Requires OMT. Has TexWizard vs Stream mode in Binary; `Miscellaneous` has optional custom soundtracks, camera, flares. |
| 25 | `8K HDRI Skyboxes` (v2.0) | VER A | **OMT** (`NFSC-8KHDRI (PART 1).omt`) + **Binary** (`NFSC-8KHDRI (PART 2).end`) | **Blocker:** Requires OMT. Compatible with Version A. |
| 26 | `project palmont` (`PP v1.6.2 FIX`) | VER B | **Incomplete FIX only** (Binary + 3 `.nfsms` + DXVK + TexWizard) | **Blocker:** Missing main `TexturePacks\PP_v1.6.2` pack. Also contains `NFSC.exe` (verify LAA before ever touching). |
| 27 | `scphysics` | VER B | **Pure copy** (`SpeedCarbonPhys.asi` + `.ini` → `scripts\`) | Default `PhysicsHZ = 120`. Real WidescreenFix conflict key is `SimRate` (not `LimitFrameRate`). |
| 28 | `carbon daytime rockport` (Update 2) | VER B | **Pure copy** (`SpeedCarbonDaytimeRockport.asi` + `.ini` → `scripts\`) | Forces daytime & disables headlights. |
| 29 | `sunrise` (v1.3) | VER B | **Binary** (`install.end`, select `Vanilla map`) | Installs `SunRise.asi`, `shaders\`, and `SUN_RISE.bin` TPK. |
| 30 | `time of night` (v1.1) | VER B | **Binary** (`install.end`, filter choice) | Installs `NFSCTimeOfNight.asi` + `.ini` + optional `NFSCHDReflections.ini` & `FILTER2.dds`. |
| 31 | `next gen fx` (v2.1) | VER B | **Pure copy** (`SUNRISE & REDUX\FX` + `SCRIPTS`) + optional **Binary** (`Flares`) + **OGVI** (`Emitter Overhaul` 1-3) | Use `SUNRISE & REDUX` folder (NOT `VANILLA`, NOT `Filter` Binary when paired with SunRise). Keep newer `dinput8.dll`. |

### Key Config Findings
- **Framerate Limiter Key:** Neither `NFSCarbon.WidescreenFix.ini` nor `NFSCExtraOptionsSettings.ini` contains `LimitFrameRate`.
  - Real key in `NFSCarbon.WidescreenFix.ini` is **`SimRate = -1`** (`0 = Disabled | -1 = Monitor Refresh Rate | -2 = Double Monitor Refresh Rate`).
  - `SpeedCarbonPhys.ini` sets `PhysicsHZ = 120`. If Version B has flying-car/physics bugs, set `SimRate = 0` in `NFSCarbon.WidescreenFix.ini` (and/or tune `PhysicsHZ` / DXVK `d3d9.maxFrameRate`).
- **`NFSCExtraOptionsSettings.ini` required settings:** `ShowAllCarsInFE = 0` (Improvement Mod V2 crashes Car Lot if `1`), `ShowSpecialVinyls = 1` (needed for Improvement Mod V2 + Anime Wraps).
- **`ExtendedCustomization.ini` required setting:** `NewUI = 1` under `[MODS]` (required by Style Point).
- **`CustomHud.ini` required setting:** `HUDpath = CustomHUD\NFS15-C\` (for NFS 2015 Speedo).

---

## Phase 1 — Build Common Base (`Shinanigons\BASE_NFSC`)

### Step 1A — Base Copy, Pure-Copy Scripts & Tool Staging (Automated)
- Unpacked user-supplied tools:
  - `Ed - The Car Dealer` (`Ed v1.0.0.800.7z`) → `Shinanigons\_tools\Ed\` (pre-staged `Lamborghini Terzo Millennio[+ADDON]\ADDON\Config` & `Resources`).
  - `OMT 0.5b` (`85807d-OMT.zip`) → `Shinanigons\_tools\OMT\` (ready for Phase 3).
- Copied `raw\Need for Speed Carbon` → `Shinanigons\BASE_NFSC`.
- Verified `BASE_NFSC\NFSC.exe` PE `Characteristics = 0x012F` (`LAA = True`) and preserved latest `dinput8.dll` (2,209,280 B).
- Installed pure-copy scripts (preserving newer `dinput8.dll`):
  - `extra options` (`NFSCExtraOptions.asi` + `.ini`, set `ShowAllCarsInFE = 0`, `ShowSpecialVinyls = 1`)
  - `hud adapter` (`NFSCHUDAdapter.asi`)
  - `motion blur control` (`NFSCMBlurControl.asi` + `.ini`)
  - `Infinite Autosculpt Sliders` (`NFSCASSliders.asi`)
  - `xinput` (`GLOBAL\` + `scripts\NFS_XtendedInput.*`; verified `WidescreenFix.ini` `ImproveGamepadSupport = 0`, `SimRate = -1`)
  - `custom hud` (`CARS\` + `scripts\CustomHud.*` + `scripts\CustomHUD\*`)
  - `NFS 2015 Speedo` (`scripts\CustomHUD\NFS15-C\*`; updated `CustomHud.ini` `HUDpath = CustomHUD\NFS15-C\`)
  - `hd reflections` (`NFSCHDReflections.asi` + `.ini`)
- Disk free after `BASE_NFSC` copy: **27.06 GB**.
- **Pausing for User GUI Batch 1** (Core Binary + Interactive OGVI for Improvement Mod V2).

### Step 1B — Headless Core Base & Add-on Cars (Fully Automated)
Built headless wrappers directly against the official tool libraries (`BinaryAutoRunner` via `Endscript.dll` + `Nikki.dll` v2.9.0; `OgviAutoRunner` + `run_nfsms.py` via OGVI's `Attribulator` + `VaultLib` + `hashes.txt`).

#### Core Base Content Installed (Exact Dependency Order)
1. **NFSC Unlimiter v4.0.0.402** (`_NFSC-Unlimiter-Binary.end`, `New Installation`) — 580 commands, **0 errors**.
2. **Improvement Mod V2 (2025-05-16)**:
   - Part 1 Binary (`Install Mod - Part 1 - Binary.end`, logo=`disabled`, bundled EC=`disabled`) — 11,433 commands, **0 errors**.
   - Part 2 VLT (`Files\Main_Attribulator.nfsms`) — 41,438 commands, **0 errors**.
3. **Extended Customization v4.0.4**:
   - Binary (`install.end`) — 2,830 commands, **0 errors**.
   - ImpMod Compatibility Patch (`ModCompatibility\ExtendedCustomization\Install.end`) — 5 commands, **0 errors**.
   - VLT (`install.nfsms`) — 311 commands, **0 errors**.
4. **Remastered UI v4.4**:
   - Binary (`RemasteredUI.end`: `English`, `Vanilla Carbon (Unmodded)`, modern plate=`enabled`, 2015 minimap=`disabled`, 60FPS barriers=`enabled`) — 787 commands, **0 errors**.
   - ImpMod Compatibility Patch (`ModCompatibility\RemasteredUI\Install.end`, `Vanilla Carbon (Unmodded)`) — 15 commands, **0 errors**.
5. **Style Point v1.1**:
   - Binary (`install.end`) — 44 commands, **0 errors**.
   - ImpMod Compatibility Patch (`ModCompatibility\StylePoint\Install.end`) — 25 commands, **0 errors**.
   - VLT (`install.nfsms`) — 10 commands, **0 errors**.
   - Configured `scripts\ExtendedCustomization.ini`: **`NewUI = 1`**.
6. **Speed Lines v1.2** (`speedlines.nfsms`) — 79/81 VLT ok (2 expected `already exists` per README).
7. **HD Vinyls v3.0** (`INSTALL.end`: `2048 (HD Quality)` vector & raster) — 76 commands, **0 errors**.
8. **Aftermarket Aesthetics Fix v1.1** (`NFS Carbon Aftermarket Aesthetics Fix.nfsms`) — 1,598/1,830 VLT ok (skipped only non-installed optional cars such as `cobaltss`).
9. **Anime Wraps v2.9** (`Install.end`: `2048 (HD)`, Itasha presets=`Install`) — 224 commands, **0 errors**.

#### Add-on & Upgraded Cars Installed
10. **Koenigsegg Agera** (`binary-install.end` 61 cmds / 0 err; `OGVI-install.nfsms` 232 cmds / 0 err; copied `scripts\ExtendedCustomizationCars\AGERA`).
11. **Mazda RX-7 4.0** (EC replacer for vanilla `RX7`: `install.end` 979 cmds / 0 err; `isntall.nfsms` 8 cmds / 0 err).
12. **Lamborghini Terzo Millennio (+ADDON)** — Installed non-destructively via Binary 2.9.0 (`CarTypeInfos`, `Collisions`, `DBModelParts`, `CARNAME_LAMBORGHINI_TERZO`, `SECONDARY_LOGO_TERZO.dds`) instead of 2019 `Ed.exe` (which would have rebuilt & wiped `GLOBALB.LZC` / `FRONTB1.LZC`), then applied `ADDON\Install.nfsms` (315 VLT cmds / **0 errors** + `CARS\TERZO\*`).
13. **Mazda RX-7 RZ Rocketbunny (+ADDON)** — Built full `RX7RZ` addon entry via Binary 2.9.0 + VLT (cloned from `RX7`, 6 VLT cmds / **0 errors**) + copied `RZ Version 2.0\CARS\RX7RZ\*` (`GEOMETRY.BIN`, `TEXTURES.BIN`, `VINYLS.BIN`).
14. **Elongated Automobile Catalogue — 19_Zonda F update** (`binary_setup.end` 95 cmds / 0 err; `vlt_setup.nfsms` 73 cmds / 0 err).
15. **Rybetasz's Addon Car Pack (10 cars)** — `2000GTR`, `200SX`, `911RSR`, `BMWM3CSL`, `BMWM6`, `CONSS10`, `GTIMK1`, `R8LMS`, `VANTAGE`, `VEYRON` (`install.end` 63 cmds, 3 benign already-exists on `BMWM3CSL` from ImpMod V2; `install.nfsms` 1,174/1,175 VLT cmds ok — only 1 author typo `200sx_end` skipped + 34 model/sound files copied).

#### Final Phase 1 Verification
- Preserved latest `dinput8.dll` (2,209,280 B) and `NFSCUnlimiter.asi` v4.0.0.402 (249,856 B) + Improvement Mod `_CopDestroyedStrings.ini` (1,638 B).
- Verified all 14 `.asi` scripts in `BASE_NFSC\scripts\` and all 15 car folders in `BASE_NFSC\CARS\`.
- **`BASE_NFSC` Size:** 5.40 GB | **Disk Free:** 24.75 GB.
- **STOP & Checkpoint:** Awaiting user launch verification of `BASE_NFSC\NFSC.exe` before Phase 2 cloning.

---

## Phase 2 — Clone Base Into Two Builds (Completed 2026-12-15)
- User confirmed `BASE_NFSC` boots and looks clean.
- Cloned `Shinanigons\BASE_NFSC` (5.40 GB) into:
  - `<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk` (Version A)
  - `<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi` (Version B)
- Disk free after cloning: **14.91 GB**.

---

## Phase 3 — Version A: `Shinanigons - Cyberpunk` (Completed 2026-12-15)
Built headless OMT runner (`run_omt.py`) verified byte-for-byte against `OMT 0.5b` (`omt__main__.pyc`).

1. **Cyberdized Projekt (v2.5)**:
   - Part 1 OMT (`Main Files\Launch-Part-1-(OMT).omt`): appended 8 hologram models (`XSU_HOLOGRAMVERT_1X_01..08.BIN`) to `GLOBAL\InGameA.bun`; replaced 32 hash rules (**232** occurrences) in `TRACKS\STREAML5RA.BUN` — **0 errors**.
   - Part 2 Binary (`Main Files\Launch-Part-2-(Binary).end`, method=`TexWizard`, `Install`): 320 commands, **0 errors**. Installed `scripts\TexWizard.asi`, `scripts\TexWizard.json` (3 packs: `Cyberdized`, `Holograms\1`, `Holograms\2`), and 6 pack files in `TRACKS\TexturePacks\Cyberdized\`.
   - Misc Binary (`Miscellaneous\Launch-Misc-(Binary).end`: Splash Logo=`Install`, Plates=`Skip`, Flares=`Install`, Frontend=`Install`, Custom Soundtracks=`Install`): 120 commands, **0 errors**. Installed `SOUND\PFDATA\CB_MUS_0.mus` (348.76 MB) + `.mpf`.
   - Misc VLT (`Miscellaneous\Launch-Misc-(VLT).nfsms`: `flarefx=inst`, `trax=inst`): 96 commands, **0 errors**.
2. **8K HDRI Skyboxes (v2.0)**:
   - Part 1 OMT (`NFSC-8KHDRI (PART 1).omt`): appended `assets\skybox\GEOMETRY.BIN` (+17,920 B) to `GLOBAL\InGameA.bun`; replaced `82BA85ED` → `E07A2BB6` (**5** occurrences) in `TRACKS\STREAML5RA.BUN` — **0 errors**.
   - Part 2 Binary (`NFSC-8KHDRI (PART 2).end`, choice=`Style 1`): 206 commands, **0 errors**.
3. **Verification:** Preserved latest `dinput8.dll` (2,209,280 B). Total size: **6.83 GB**. Disk free: **12.48 GB**.

---

## Phase 4 — Version B: `Shinanigons - Dodi` (Completed 2026-12-15)
Installed in exact guide layering order:

1. **Project Palmont (`PP v1.6.2 FIX`)**:
   - Binary (`FIX\Addition installations\Binary Install.end`): 18 commands, **0 errors**.
   - VLT: `BetterWindEffect.nfsms` (38 cmds, **0 errors**), `Better_flames.nfsms` (2/4 ok; 2 non-existent `emcar_shift_fire*` skipped), `PP_flares.nfsms` (11 cmds, **0 errors**).
   - Copied DXVK `d3d9.dll` + `dxvk.conf` (`d3d9.samplerAnisotropy = 16`, `d3d9.maxFrameRate = 120`). Verified `PP FIX\NFSC.exe` has identical SHA-256 (`590239474994`, `LAA=True`) to `BASE_NFSC\NFSC.exe`.
   - *Note:* Did **not** install `PP FIX\SCRIPTS\TexWizard.asi/json` because main `TexturePacks\PP_v1.6.2` pack was not present in the archive. If you download the full main Project Palmont v1.6.2 texture pack later, place `PP_v1.6.2` inside `Shinanigons - Dodi\TexturePacks\` and copy `TexWizard.asi` + `TexWizard.json` from `_unpacked\project palmont\FIX\SCRIPTS\` into `Shinanigons - Dodi\scripts\`.
2. **SCPhysics**: Copied `SpeedCarbonPhys.asi` + `SpeedCarbonPhys.ini` (`PhysicsHZ = 120`).
   - *Physics / Flying-car Note:* Neither `NFSCarbon.WidescreenFix.ini` nor `NFSCExtraOptionsSettings.ini` has `LimitFrameRate`. If cars fly or drift physics bugs out, open `Shinanigons - Dodi\scripts\NFSCarbon.WidescreenFix.ini` and set **`SimRate = 0`** (and/or adjust `PhysicsHZ` in `SpeedCarbonPhys.ini` or `d3d9.maxFrameRate` in `dxvk.conf`).
3. **Carbon Daytime Rockport (Update 2)**: Copied `SpeedCarbonDaytimeRockport.asi` + `SpeedCarbonDaytime.ini`.
4. **SunRise v1.3**: Binary (`install.end`, choice=`Vanilla map`): 35 commands, **0 errors**. Updated `scripts\SunRise.ini`: `ShaderReload = 35` (`END` key, per Next Gen FX README).
5. **Time of Night v1.1**: Binary (`install.end`, choice=`Blend filters`): 16 commands, **0 errors**.
6. **Next Gen FX v2.1**:
   - Removed any prior `FX\`; copied `SUNRISE & REDUX\FX\` (9 files) and `SUNRISE & REDUX\SCRIPTS\` (`NFSCarbon.XboxRainDroplets.asi/.ini`, `NFSCHDReflections.ini`, `NFSCRoadReflectionControl.asi/.ini`, `Texture_Shader_Loader.asi`), preserving newer `dinput8.dll`.
   - Bonus Flares Binary (`Flares\Binary Install.end`): 6 commands, **0 errors** (skipped `Filter` per README for SunRise).
   - Emitter Overhaul VLT: `1. emitterdata.nfsms` (319 cmds, **0 errors**), `2. emittergroup.nfsms` (113 cmds, **0 errors**), `3. simsurface.nfsms` (1,120 cmds, **0 errors**).
7. **Verification:** Preserved latest `dinput8.dll` (2,209,280 B) and `NFSCUnlimiter.asi` v4.0.0.402 (249,856 B). Verified all 21 `.asi` scripts, `d3d9.dll`, `dxvk.conf`, `FX\` (9 files), and `shaders\` (9 files).
   - *VRAM Note (RTX 4060 Laptop 8 GB):* HD Vinyls was installed at 2048 (not 4096) for headroom; if stutter/VRAM pressure ever appears in Version B, disable `scripts\NFSCHDVinyls.asi` (rename to `.asi.bak`) or run `hd vinyls\UNINSTALL.end` first.
- **Total Size:** **5.54 GB** | **Disk Free:** **12.35 GB**.
- **Awaiting User Verification** of both `Shinanigons - Cyberpunk` and `Shinanigons - Dodi` before Phase 5 optional cleanup.

---

## Controller Configuration (`NFS_XtendedInput` — PS4 DualShock 4)
- Detected connected controller: **Sony DualShock 4 (`VID_054C / PID_05C4`)** via Bluetooth (`Steam` running).
- Updated `scripts\NFS_XtendedInput.ini` across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`:
  - `ControllerIconMode = 1` (PS4 icons: Cross/Circle/Square/Triangle/L1/R1/L2/R2)
  - `FirstControlDevice = 1` (start in controller mode)
  - `XInputOmniMode = 1` (reads all 4 XInput ports so Bluetooth/Steam/DS4Windows virtual controllers on Port 2+ work automatically)
  - `PercentLS = 0.14`, `PercentRS = 0.14` (tighter, more responsive stick deadzones than default 0.24)
  - `Percent_AnalogTriggerDigital = 0.10` (crisp L2/R2 trigger response)
- Verified `WidescreenFix.ini` `ImproveGamepadSupport = 0` on all 3 builds (required for XtendedInput).

---

## Hotfix — Version B (`Shinanigons - Dodi`)
- **Issue:** `Sun Rise 1.3` (`SunRise.asi`) explicitly blocks `NFSCTimeOfNight.asi` at startup (`"NFSCTimeOfNight.asi is not compatible, please remove it."`) because SunRise 1.3 supersedes Time of Night (verified inside `SunRise.asi` binary: only `NFSCTimeOfNight.asi` and `XNFS-ShaderLoader-Carbon.asi` are blocked).
- **Fix:** Removed `NFSCTimeOfNight.asi` and `NFSCTimeOfNight.ini` from `Shinanigons - Dodi\scripts\`. (Note: `Shinanigons - Cyberpunk` never had either file.)

---

## Hotfix — Native Resolution & DPI Crash (`0x00730B1A` / `1707x1067` Fullscreen Failure)
- **Root Cause (verified via `CrashDumps\NFSC.exe.*.log` + `NFSC_d3d9.log`):**
  - Primary monitor is native **2560x1600 @ 165 Hz** with **150% Windows DPI scaling** (`1707x1067` logical).
  - With `ResX = 0` / `ResY = 0` and `WindowedMode = 0`, WidescreenFix passed `1707x1067` to Direct3D9 exclusive fullscreen, causing `EnterFullscreenMode: Failed to change display mode` → `CreateDevice` returned `NULL` → access violation at `NFSC.exe+0x330b1a`.
- **Fix Applied (across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`):**
  - `ResX = 2560`
  - `ResY = 1600`
  - `WindowedMode = 4` (Borderless Fullscreen — native crisp 2560x1600 with no exclusive fullscreen mode-switch crash and instant Alt-Tab).

---

## Hotfix — Skip Black Intro FMVs, Isolate Clean Saves & Controller Startup
- **Findings:**
  1. `<USER_HOME>\Documents\NFS Carbon\` contained old Feb 2026 saves (`<SAVE_1>`, `<SAVE_2>`, `<SAVE_3>`, `<SAVE_4>`, `<SAVE_5>`) from a prior install — incompatible with Improvement Mod V2 + Extended Customization.
  2. `SkipIntro = 0` / `SkipMovies = 0` attempted to play VP6 intro movies (which commonly show a black screen on Windows 11 + DXVK).
  3. `PassConnStatus = 1` + `FirstControlDevice = 1` in `NFS_XtendedInput.ini` can block/hide UI prompts when DS4Windows/Steam Input isn't active (`DS4Windows.exe` crashed with `0xc0000005` in Event Viewer).
- **Fixes Applied (across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`):**
  - `NFSCarbon.WidescreenFix.ini`: set `SkipIntro = 1` and `CustomUserFilesDirectoryInGameDir = save` (each build now has its own clean isolated `save\` folder).
  - `NFSCExtraOptionsSettings.ini`: set `SkipMovies = 1`.
  - `NFS_XtendedInput.ini`: set `PassConnStatus = 0` and `FirstControlDevice = 0` (still keeps `ControllerIconMode = 1` PS4 icons + `XInputOmniMode = 1` + `UseDynamicFEngSwitching = 1`, auto-switching to PS4 icons the instant you press a controller button).

---

## Hotfix — Black Car Paints, Controller (`XInputOmniMode`), & 99M Starting Cash
1. **Black Car Paints Fixed:** Found `NFSC.exe`'s active VirtualStore registry key (`HKCU:\Software\Classes\VirtualStore\MACHINE\SOFTWARE\WOW6432Node\Electronic Arts\Need for Speed Carbon`) had `g_ShaderDetailLevel = 1`, `g_CarEnvironmentMapEnable = 0`, `g_RoadReflectionEnable = 0`, `g_VisualTreatment = 0`, `g_ShadowDetail = 0` — causing Extended Customization / SunRise custom car shaders (`IDI_CAR_FX`) to render pure black. Updated VirtualStore registry to High (`g_ShaderDetailLevel = 2`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_VisualTreatment = 1`, `g_ShadowDetail = 2`, `g_TextureFiltering = 2`, `g_PerformanceLevel = 5`).
2. **Controller Fixed (`DS4Windows` Xbox 360 Emulation):** Confirmed live `xinput1_4.dll` **Port 0 = CONNECTED** (DS4Windows virtual Xbox 360 controller). Changed `XInputOmniMode = 0` (fixing the multi-port polling conflict with disconnected Ports 1–3) and `FirstControlDevice = 1`, `PassConnStatus = 0`, `ControllerIconMode = 1` across all 3 builds.
3. **Instant Cash:** Set `StartingCash = 99999999` in `scripts\NFSCExtraOptionsSettings.ini` across all 3 builds (+ `F5` unlocks everything in-game).

---

## Hotfix — Career Crash (`0x00767FE7`) & Proactive Stability Fixes
- **Root Cause of Career Crash (`NFSC.exe+0x367fe7`, `FEPlayerCarDB::GetCarRecordByHandle(0)` → `NULL`):**
  1. `UnlockAllThings = 1` (`F5`) was toggled ON **before** starting Career on the new save (`<PROFILE_NAME>`). In NFS Carbon, having `UnlockAllThings = 1` active before picking a starter car marks Career as unlocked, skipping the Cross Chase & Starter Car selection and dropping the player into the Safehouse with **0 cars** (`CarHandle = 0`), causing an immediate `0xC0000005` crash when entering the world.
  2. `UnlimitedPresetCars = 0` in `NFSCUnlimiterSettings.ini` capped PresetRides at 45 while Improvement Mod V2 (90) + Anime Wraps (13) add 103+ PresetRides.
  3. `SkipMovies = 1` in ExtraOptions skips career cutscenes; `WidescreenFix`'s `SkipIntro = 1` already safely skips boot logos alone.
- **Proactive Fixes Applied (across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`):**
  - `NFSCUnlimiterSettings.ini`: set `UnlimitedPresetCars = 1`, `RimPaintFix = 1` (40+ add-on cars), `LightMaterialCrashFix = 1`, and `ExpandMemoryPools = 1` (per Improvement Mod V2 README).
  - `NFSCExtraOptionsSettings.ini`: reset Gameplay `UnlockAllThings = 0` (keeping `F5` hotkey = `116`), set `SkipMovies = 0`, kept `StartingCash = 99999999`, `ShowAllCarsInFE = 0`, `ShowSpecialVinyls = 1`.

---

## Hotfix — Missing Speedometer (`CustomHUD` v1.8.3 vs Old `NFS15-C` Skin Format)
- **Cause:** `NFS 2015 Speedo for Custom Hud mod` (`NFS15-C\hud.ini`) used legacy CustomHUD v1.0 section/key names (`[TACHOMETER]`, `[SPEEDOMETER]`, `TextureBackground`, etc.), which `CustomHud.asi` v1.8.3 ignored while hiding the vanilla tachometer.
- **Fix Applied (across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`):**
  - Converted `scripts\CustomHUD\NFS15-C\hud.ini` to native `CustomHud` v1.8.3 syntax (`[TACHOMETER_GAUGE]`, `[SPEEDOMETER_DIGITAL]`, `[GEAR]`, `[UNITS]`, `[BOOST_GAUGE]`, `[NOS_GAUGE]`, `[SPEEDBREAK_GAUGE]`, `[NOS_COUNT]`) preserving `NFS15-C`'s Carbon cyan/red color scheme and gauge textures, plus copied v1.8.3 `gear.dds` and `digits_hd.dds` from `CustomHUD\NFS15\`.
  - Enabled `HotReloadKey = 120` (`F9`) in `scripts\CustomHud.ini`.

---

## Hotfix — Custom Controller Bindings, Speedometer Contrast/Alignment & Missing Safehouse Prompts
Applied across `BASE_NFSC`, `Shinanigons - Cyberpunk`, and `Shinanigons - Dodi`:
1. **Controller Bindings** (updated `scripts\NFS_XtendedInput.default.ini` AND all existing `scripts\XtendedInputMaps\*\NFS_XtendedInput.usermap.ini`):
   - `L1` (`LEFT_SHOULDER`) = Shift Down | `R1` (`RIGHT_SHOULDER`) = Shift Up *(kept `L2` = Brake/Reverse & `R2` = Gas to avoid braking on upshift)*
   - `✕` (`A`) = NOS | `○` (`B`) = Handbrake
   - `Right Stick Up` = Change Camera | `Right Stick Down` = Look Back
2. **Speedometer Polish (`scripts\CustomHUD\NFS15-C\hud.ini`):**
   - Changed `[SPEEDOMETER_DIGITAL]` `Color` from light cyan (`0xFF96E3FF`) to dark navy (`0xFF0C1A30`) so digits are crisp against the white box; re-centered `[GEAR]`, `[SPEEDOMETER_DIGITAL]`, `[UNITS]`, and aligned side mini-gauges.
3. **Missing Safehouse / Engage Event / Dialog Prompts:**
   - Set `UseDynamicFEngSwitching = 0` in `scripts\NFS_XtendedInput.ini` so XtendedInput stops hiding the PC/StylePoint prompt text bars (`Enter Safehouse`, `Confirm/Cancel`, `Engage Event`).

---

## Hotfix — Version B (`Shinanigons - Dodi`) Daytime Lighting & Native FX Resolution
- **Why Version B was dark nighttime:** `scripts\SunRise.ini` defaulted to `CareerTime = 0.0` (Midnight), overriding Daytime Rockport at Career start.
- **Fixes Applied in `Shinanigons - Dodi`:**
  - Updated `scripts\SunRise.ini`: `InitialTime = 0.48`, `CareerTime = 0.48` (bright daytime/midday sun at start while keeping day/night cycle; set `ForceTime = 0.48` if permanent daytime is desired).
  - Updated `FX\visualtreatment.fx`: `#define SCREEN_HEIGHT 1600.0f` (was `1440.0f`) to match native `2560×1600`.
- **Textures Note:** `mods\project palmont\PP v1.6.2 FIX.7z` is only the 31.9 MB FIX patch (missing the main `TexturePacks\PP_v1.6.2` world/road pack).

---

## Rebuild — Version B (`Shinanigons - Dodi`) With Authentic Dodi Remaster Visuals + NFS Heat Speedometer
- Switched `scripts\CustomHud.ini` across **all 3 builds** (`BASE_NFSC`, `Shinanigons - Cyberpunk`, `Shinanigons - Dodi`) to **`HUDpath = CustomHUD\NFS_HEAT\`** (exact glowing cyan/red NFS Heat speedometer + vertical blue NOS bar from user's Dodi screenshots).
- Rebuilt `Shinanigons - Dodi` fresh from `BASE_NFSC` (preserving existing `save\` and `XtendedInputMaps\` + all Phase 1 cars/mods/controller bindings/fixes), then copied the authentic Dodi Remaster visual stack (strictly **read-only** from `finilized\Need For Speed Carbon Remastered`, leaving `finilized\` untouched):
  - `TRACKS\STREAML5RA.BUN` (1.24 GB Dodi HD Palmont City world/road/building stream)
  - `mods\` (`SPHTSHADERS.BUN`, `WorldFiltersAndSky-Xan1242.bun` Cloudy Sky + `Day Sky` / `Night Sky` swap folders)
  - `IDI_SKY_FX` + `scripts\XNFSModFiles.asi/.ini` + `scripts\XNFS-ShaderLoader-Carbon.asi`
  - `scripts\NFSCHDReflections.ini` (Dodi glossy reflection settings)
  - ReShade (`d3d9.dll`, `d3d9.ini` with fixed `IntermediateCachePath` & `FPSLimit=0`, `RESHADE_V1.ini`, `RESHADE_V1_DAYTIME.ini`, `RESHADE_V2.ini`, `reshade-shaders\`)
  - `SCPhysics` (`SpeedCarbonPhys.asi/.ini`)
- Verified 17 `.asi` plugins cleanly loaded with zero conflicts (`SunRise.asi` / `NextGenFX` removed so `XNFS-ShaderLoader-Carbon.asi` + ReShade run cleanly). Disk Free: **13.11 GB**.

---

## Hotfix — Matched Dodi `TRACKS\L5RA.BUN` Chunk Index (`0x006AD8D8` Crash Fix)
- **Root Cause:** `finilized\TRACKS\L5RA.BUN` had the exact same byte size (`1,068,712 B`) as vanilla `L5RA.BUN` but a different MD5 hash (updated chunk offsets for Dodi's 1.238 GB `STREAML5RA.BUN`), causing `TrackStreamer` to crash at `NFSC.exe+0x2ad8d8` when loading the world.
- **Fix Applied:** Copied matching `TRACKS\L5RA.BUN` (read-only from `finilized\`) into `Shinanigons - Dodi\TRACKS\L5RA.BUN` (MD5 verified) and confirmed zero Project Palmont / SunRise / Next Gen FX files remain in `Shinanigons - Dodi`.


### Phase 4 Hotfix 2 — Dodi Sky & Color Filter Fix (`Shinanigons - Dodi`)
- **Root Cause Found:**
  1. `GLOBAL\GLOBALB.LZC` (`GLOBALTEXTURESPC`) contained Remastered UI's `512x512` vanilla-style green-channel cloud mask (`SKY_NIGHT_CLOUDS_02`, `avgRGB=(130, 249, 123)` — literal neon yellow-green) and vanilla `FILTER0..3`. Because `GLOBALB.LZC` took precedence over `mods\WorldFiltersAndSky-Xan1242.bun` in the expanded modded base, Xan1242's `IDI_SKY_FX` shader (which samples `SKY_NIGHT_CLOUDS_02` directly as full RGB) rendered the green-yellow mask directly across the sky and car reflections instead of Dodi's dark stormy clouds (`avgRGB=(58, 63, 78)`).
  2. `scripts\NFSCHDReflections.ini` had been copied from `finilized`'s older `253 KB` v1 plugin schema while `Shinanigons - Dodi` runs the newer `262 KB` v2 `NFSCHDReflections.asi`.
- **Fixes Applied:**
  1. Extracted Dodi's exact `SKY_NIGHT_CLOUDS_02` (dark stormy clouds, cleanly bicubic-resized from `4912x3264` to power-of-two `2048x2048` `TEXCOMP_32BIT` RGBA32, `avgRGB=(58, 63, 77)`) and exact byte-for-byte `FILTER0`, `FILTER1`, `FILTER2`, `FILTER3` (`32x1024` `TEXCOMP_32BIT`) from `finilized\Need For Speed Carbon Remastered\mods\WorldFiltersAndSky-Xan1242.bun` and injected them directly into `Shinanigons - Dodi\GLOBAL\GLOBALB.LZC` (`Errors=0`, reloaded & verified).
  2. Restored the matching v2 `scripts\NFSCHDReflections.ini` (`AutoRes = 1`, `RestoreSkybox = 1`, `ReflectionContrast = 1`, `ReplaceVisualTreatmentIG = 0`) and set `RainSize = 0.02` in `scripts\NFSCExtraOptionsSettings.ini` to match `finilized`.


### Phase 4 Hotfix 3 — Dodi Better Paints Shaders + HD Texture Packs (`Shinanigons - Dodi`)
- **Full Audit of `finilized\Need For Speed Carbon Remastered` vs Vanilla `raw`:**
  - Verified `TRACKS\STREAML5RA.BUN`, `L5RA.BUN`, `STREAML5RB.BUN`, `L5RB.BUN`, and `GLOBAL\attributes.bin` lighting/weather classes are 100% identical to vanilla.
  - Verified Dodi's complete visual/lighting/texture stack consists of:
    1. `IDI_SKY_FX` + `XNFS-ShaderLoader-Carbon.asi` (already installed)
    2. `SKY_NIGHT_CLOUDS_02` + `FILTER0..3` (injected directly into `GLOBAL\GLOBALB.LZC` in Hotfix 2)
    3. `mods\SPHTSHADERS.BUN` — SpeedyHeart's Better Paints (27 car paint shader materials)
    4. ReShade 4.9.1 (`d3d9.dll`, `d3d9.ini`, `RESHADE_V1.ini`, `RESHADE_V1_DAYTIME.ini`, `RESHADE_V2.ini`, `reshade-shaders\`) (already installed)
    5. `TEXTURES MOD\v1\CarbonRemasteredTextures.tpf` (184 MB, Xplay) & `TEXTURES MOD\v2\ApexTextures.tpf` (231 MB, Strelitzia) + `EasyTexMod.exe` & `Texmod.exe`
- **Changes Applied:**
  1. Injected all 27 SpeedyHeart Better Paints materials (38 shader properties each) from `SPHTSHADERS.BUN` directly into `Shinanigons - Dodi\GLOBAL\GLOBALB.LZC` (`Errors=0`) so they cannot be overridden by `GLOBALB.LZC`.
  2. Copied `TEXTURES MOD\` (`v1\CarbonRemasteredTextures.tpf` & `v2\ApexTextures.tpf`), `Texmod.exe`, and `EasyTexMod.exe` (read-only copy from `finilized\`) into `Shinanigons - Dodi\`.


### Phase 4 Hotfix 4 — Audio Mute, Taillight Flares/Trails, Speedometer Redline & San Juan Safehouse Loop (Both Builds)
- **Engine Audio Mute at Max RPM & Taillight Trail/Flare Fixes:**
  - `Shinanigons - Dodi\d3d9.ini`: set `FPSLimit = 60` (matching `finilized`, preventing uncapped 200+ FPS Miles Sound System buffer overflow and trail stretching).
  - `Shinanigons - Dodi\scripts\SpeedCarbonPhys.ini`: set `PhysicsHZ = 60` and `NFSCarbon.WidescreenFix.ini`: set `SimRate = 0` (eliminates `WidescreenFix` 165 Hz vs `SCPhysics` 120 Hz conflict) + `FixNOSTrailPosition = 1`.
  - `Shinanigons - Cyberpunk\scripts\NFSCarbon.WidescreenFix.ini`: set `SimRate = 60` + `FixNOSTrailPosition = 1`.
  - Both `scripts\NFSCHDReflections.ini`: enabled `DisableFlareRotation = 1` and `TrueFlareSize = 1` (prevents rotating/oversized taillight & headlight flares).
- **Speedometer Redline Color Fix (`scripts\CustomHUD\NFS_HEAT\hud.ini` in both builds):**
  - Changed `NumbersMaxColor = 0xFFFFFFFF` → `0xFFFF1E1E` (bright red) and fixed typo `ArrowMaxThreshold` → `ArrowMaskedMaxColor = 0xFFFF1E1E` + `ArrowMaskedMaxThreshold = 0.2`.
- **Career Car Lot / 3-Starter-Car Safehouse Loop Fix:**
  - Reset `UnlockAllThings = 0` in both `scripts\NFSCExtraOptionsSettings.ini` (pressing `F5` before completing the San Juan intro tutorial causes the San Juan Safehouse to loop back to the 3-starter-car menu; `F5` should only be toggled AFTER entering Palmont City).


### Phase 4 Hotfix 5 — New Career Alias Invisible Letters (`NFS_XtendedInput.ini`, Both Builds)
- Set `FirstControlDevice = 0` and `UseDynamicFEngSwitching = 1` (matching `finilized`, while keeping `ControllerIconMode = 1` PS4 icons, `XInputOmniMode = 0`, `PassConnStatus = 0`) in both `Shinanigons - Dodi` and `Shinanigons - Cyberpunk`. Fixes controller-locked UI hiding PC keyboard text entry on the Create Alias screen.


### Phase 4 Hotfix 6 — 100% Save (`<SAVE_5>`), Exact `finilized` HD Reflections & Shadows
- **100% Save Installed (`<SAVE_5>`):**
  - Copied user's existing `Documents\NFS Carbon\<SAVE_5>` (the exact post-tutorial Palmont City 100% save used in `finilized`) into both `Shinanigons - Dodi\save\NFS Carbon\<SAVE_5>` and `Shinanigons - Cyberpunk\save\NFS Carbon\<SAVE_5>`.
- **Exact `finilized` Lighting & Reflections Parity:**
  - Now that `NFSC.exe` was closed, synced `finilized`'s exact `scripts\NFSCHDReflections.asi` (`253,440 B`) + `scripts\NFSCHDReflections.ini` (`ImproveReflectionLOD = 2`, `XB360Reflections = 1`, `RestoreSkybox = 1`, `ReplaceVisualTreatment = 0` disabled so all 4 Dodi district filters `FILTER0..3` work natively instead of forcing `FILTER0`).
  - Enabled `g_ShadowDetail = 2` (was `0`) in VirtualStore registry so shadows match maximum graphics per DODI NFO.
- **Verified DODI Official Texture Delivery (`dodi-repacks.site` + TPF inspection):**
  - Confirmed `TEXTURES MOD\v1\CarbonRemasteredTextures.tpf` (507 HD textures, Xplay) and `v2\ApexTextures.tpf` (65 HD textures, Strelitzia) are TexMod `.tpf` archives that require launching via `Texmod.exe` (both packs + `Texmod.exe` + `EasyTexMod.exe` are already installed in `Shinanigons - Dodi\`).


### Phase 4 Hotfix 7 — Removed Incompatible `finilized` `<SAVE_5>` Save
- Verified in `Improvement Mod V2\Readme.txt` & `Install.txt` that saves from vanilla or other modpacks (`finilized`) corrupt Career Car Lots and garage customization/textures (and `<SAVE_5>\Presets\` carried 132 incompatible `finilized` Presitter `.bin` files).
- Removed `save\NFS Carbon\<SAVE_5>` from both `Shinanigons - Dodi` and `Shinanigons - Cyberpunk`. Verified `WORLDMAPMAIN` FNG in `GLOBALB.LZC` matches `Improvement Mod V2\ModCompatibility\RemasteredUI\Files\GLOBALB\Vanilla\WorldMapMain.bin` (`MD5 FB815D8C303556B94A8B73C390100B61`) and verified every car folder in `CARS\` has valid `GEOMETRY.BIN` + `TEXTURES.BIN`.


### Phase 4 Hotfix 8 — Missing Story & Tutorial Cutscenes (`MOVIES\*_english_ntsc.vp6`, Both Builds)
- **Root Cause Found:** The vanilla v1.4 EU base (`raw\Need for Speed Carbon\MOVIES\`) named all 47 English story/crew/boss/tutorial FMVs `*_english_pal.vp6`, while the US v1.4 `NFSC.exe` looks for `*_english_ntsc.vp6` — causing the game to silently skip every cutscene (`seq01_opening`, `seq02_busted`, `crew_neville`, `seq05_safehouse`, `tutorial_territory`, `tutorial_drift`, `tutorial_canyon`, and all boss/flashback scenes).
- **Fixed:** Created 47 zero-byte-overhead NTFS hard links (`*_english_ntsc.vp6` → `*_english_pal.vp6`) in both `Shinanigons - Dodi\MOVIES\` and `Shinanigons - Cyberpunk\MOVIES\`.


### Phase 4 Hotfix 9 — Fixed `OgviAutoRunner` `GLOBAL\main\` Save Bug — All 84 New Vehicles Now Live!
- **Root Cause Found:** `Attribulator`'s `CarbonProfile.SaveFiles()` saves output files into `GLOBAL\main\` instead of `GLOBAL\`, so all VLT `.nfsms` installs had never promoted into `GLOBAL\{attributes.bin, FE_ATTRIB.bin, gameplay.bin, gameplay.lzc}`.
- **Fixed:**
  1. Patched `OgviAutoRunner\Program.cs` to promote `GLOBAL\main\*` directly into `GLOBAL\*` (preserving exact filename casing) and remove `main\`.
  2. Re-seeded `BASE_NFSC\GLOBAL\` with Improvement Mod V2 Part 1's 4 base VLT files and re-ran all 11 base VLT scripts in exact order (`Improvement Mod V2` 42,220 ok/0 err, `EC 4.0.4`, `Style Point 1.1`, `Speed Lines 1.2`, `Aftermarket Aesthetics Fix 1.1` 1,830 ok/0 err, `Agera` 232 ok/0 err, `RX-7 4.0` 8 ok/0 err, `Terzo Millennio` 315 ok/0 err, `RX-7 RZ Rocketbunny` 6 ok/0 err, `EAC Zonda F` 73 ok/0 err, `Rybetasz's Addon Car Pack` 1,149 ok with `darius`→`murcielago` compat fix).
  3. Verified **238 total `pvehicle` entries (+84 vs vanilla RAW)**: all 14 add-on cars (`agera`, `terzo`, `zonda`, `rx7rz`, `2000gtr`, `200sx`, `911rsr`, `bmwm3csl`, `bmwm6`, `conss10`, `gtimk1`, `r8lms`, `vantage`, `veyron`) + 71 Improvement Mod V2 vehicles confirmed present!
  4. Synced all 4 rebuilt VLT files + Rybetasz `.gin` engine sounds to `Shinanigons - Cyberpunk` and re-applied `Cyberdized Projekt Misc VLT` (96 ok/0 err).
  5. Pending: `Shinanigons - Dodi\GLOBAL\FE_ATTRIB.bin` was locked by running `NFSC.exe` (PID 36336) — waiting for user to close `NFSC.exe` to complete the 1-second final file copy.

- **Completed:** Copied all 4 rebuilt VLT files (`attributes.bin` 1,258,608 B, `FE_ATTRIB.bin` 166,464 B, `gameplay.bin` 1,578,944 B, `gameplay.lzc` 1,578,960 B, MD5 `MATCH=True`) into `Shinanigons - Dodi\GLOBAL\`, reset `UnlockAllThings = 0`, and verified **238 total `pvehicle` entries (+84 vs vanilla)** live in BOTH `Shinanigons - Dodi` and `Shinanigons - Cyberpunk`.


### Phase 4 Hotfix 10 — TexMod + ReShade Chain-Loading (`scripts\ReShade.asi`)
- Backed up `d3d9.dll`, `d3d9.ini`, `RESHADE_V1.ini`, and `RESHADE_V2.ini` into `Shinanigons - Dodi\_reshade_backup\`.
- Converted ReShade 4.9.1 from root `d3d9.dll` → `scripts\ReShade.asi` (loaded via Ultimate ASI Loader `dinput8.dll`) and wrote `ReShade.ini` + `scripts\ReShade.ini` with absolute paths to `reshade-shaders\` and `RESHADE_V1.ini` (`FPSLimit=60`).
- Leaves DirectX 9 (`d3d9.dll`) completely unobstructed for `Texmod.exe` to inject `TEXTURES MOD\v1\CarbonRemasteredTextures.tpf` (507 HD textures) or `v2\ApexTextures.tpf` (65 HD textures) while keeping ReShade, Dodi stormy sky, Better Paints, HD Reflections, and all 84 new cars active simultaneously.


### Phase 4 Hotfix 11 — Native `CarbonRemasteredTextures.tpf` → `TexWizard` Pack, Speedometer Box Fix & Complete Car Unlocks
- **Dodi Remastered World Textures (`CarbonRemasteredTextures.tpf` → Native `TexWizard` Pack):**
  - Decrypted & extracted all 274 unique textures (177 DDS, 88 PNG, 5 BMP, 4 TGA) from `finilized\TEXTURES MOD\v1\CarbonRemasteredTextures.tpf` and converted all 97 non-DDS images to power-of-two `A8R8G8B8` DDS (0 failures).
  - Matched inverted CRC32 (`~CRC32(level0)`) against `raw\TRACKS\STREAML5RA.BUN`, `STREAML5RB.BUN`, and `GLOBAL\GLOBALB.LZC` (`252/274` hashes matched → **258 unique Carbon world textures**, excluding `SKY_NIGHT_CLOUDS_02` and `FILTER0..3` so Dodi stormy sky & lighting remain intact).
  - Packed **257 matched HD world textures** into `Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN` (`183,666,560 B`, `Errors=0`) + `meta.json` and installed `scripts\TexWizard.asi` + `scripts\TexWizard.json`. Loads **automatically** alongside `ReShade.asi`, 4GB LAA, and all 84 new cars with **zero `TexMod.exe` required**!
- **Speedometer Frosted Square Fix (Both Builds):**
  - Set `BackgroundColor = 0x00000000` under `[SPEEDBREAK_GAUGE]` in `scripts\CustomHUD\NFS_HEAT\hud.ini` to eliminate the `600×600` semi-transparent rectangle behind `COST TO STATE` and the tachometer while preserving the blue speedbreaker arc.
- **Career Car Unlock Hooks Completed (`BASE_NFSC`, `Dodi`, `Cyberpunk`):**
  - Added `gameplay/rewards/car_unlocks/{agera,terzo,rx7rz}` + resized `rewards/car_unlocks Children` to `73` (`ok=10, errors=0` in all 3 builds) so all 14 add-on cars + 71 Improvement Mod V2 cars have complete Career Car Lot unlock entries. Reset `UnlockAllThings = 0` in Dodi.


### Phase 4 Hotfix 12 — Disabled Speedometer Frosted Square + 14 Additional EAC Add-On Cars
- **Speedometer Frosted Square Fix (Both Builds):**
  - Disabled `[SPEEDBREAK_GAUGE]` (`Enabled = 0`) in `scripts\CustomHUD\NFS_HEAT\hud.ini` (both `Shinanigons - Dodi` and `Shinanigons - Cyberpunk`) to eliminate the `600×600` DXT1 quad behind `COST TO STATE` and the tachometer (Speedbreaker remains visible on the left minimap).
- **14 Additional EAC Add-On Cars (`_unpacked\elongated automobile catalogue\EAC\`):**
  - Installed all 14 remaining EAC add-on cars (`01_Veyron 16.4`, `02_787B`, `03_288 GTO`, `04_Countach 5000 QV`, `06_R33 GTS`, `07_Mustang RTR`, `08_FXX 2005`, `09_F1 GTR`, `10_Diablo SV`, `14_CCXR`, `15_Reventon`, `16_M1 Procar`, `17_GTO Judge`, `18_F40N`) + all 14 Career `rewards/car_unlocks` entries (`Children` resized `73 → 87`, `ok=15, errors=0`) into `Shinanigons - Cyberpunk` (**252 total vehicles = +98 vs vanilla**).
  - Pending: `Shinanigons - Dodi` waiting for user to close running `NFSC.exe` (PID 34980) to run the exact same `install_eac_14.ps1` script.

- **Completed on `Shinanigons - Dodi`:** Installed all 14 remaining EAC add-on cars + Career `rewards/car_unlocks` (`ok=15, errors=0`) into `Shinanigons - Dodi` (**252 total vehicles = +98 vs vanilla**) and reset `UnlockAllThings = 0`. Both `Shinanigons - Dodi` and `Shinanigons - Cyberpunk` now have full feature & car parity!

---

## Batch 2 Expansion — Camera Mods, +29 Standalone Add-On Cars (incl. Koenigsegg Regera), & Career Garage Limit 6 → 10 (Both Builds)

### 1. Camera Scripts Installed (Both Builds)
- `CameraToolkit_1.1` → `scripts\NFSCCameraToolkit.asi` + `scripts\NFSCCameraToolkit.ini`
- `OrbitCamera_1.1.1` (Carbon build) → `scripts\NFSCOrbitCamera.asi` + `scripts\NFSCOrbitCamera.ini`

### 2. +29 Standalone Add-On Cars Installed (Zero Existing Cars Overwritten)
- **BMW M3 GTR 2012** (`M3GTR12`) — Binary + VLT + `ExtendedCustomizationCars\M3GTR12`
- **Acura Pack (5 cars)** — `INTEGRATYPER`, `NSX` (fixed missing `pvehicle/nsx.frontend Class frontend`), `NSX17`, `RLASPEC`, `TSX`
- **2020 Ford Mustang Shelby GT500** (`SHELBY500`) — Fixed 2 upstream installer bugs (`MUSTANGGT` → `SHELBY500` manufacturer typo & `TPKBlocks DEFAULT` → `FRONTENDTEXTURES`), filtered language files to installed languages, installed custom `.gin` engine/exhaust audio
- **Mazda MX-5 Miata (NA)** (`MX5MIATA`) — Coexists cleanly with existing `MX5`
- **Nissan Skyline R32 GT-R** (`SKYLINER32`) — Coexists cleanly with existing VW Golf `R32`; installed `ExtendedCustomizationCars` config; fixed `SKYLINER32`'s hardcoded `car_unlocks` resize (70) by restoring the 17 truncated earlier unlocks (`agera`, `terzo`, `rx7rz`, 14 EAC cars) and appending all new cars (`Children = 115`)
- **BMW Pack (19 brand-new cars; skipped 3 existing duplicates `BMWM3`, `BMWM3CSL`, `BMWM6`)** — `128I`, `135I`, `2002TURBO`, `335E92`, `850CSI`, `BMWM3E30`, `BMWM3E36`, `BMWM3E92`, `BMWM3GTS`, `BMWM5`, `BMWM5E34`, `BMWM5E60`, `BMWM5F10` (fixed upstream `bmwm5f10.end` `DBModelParts`→`CarTypeInfos` typo), `BMWM6F13`, `M635CSI`, `X5`, `X6M`, `Z4`, `Z8`
- **Koenigsegg Regera (`REGERA`) — Ported Standalone from `finilized\Need For Speed Carbon Remastered`** (read-only source):
  - Decompressed JDLZ `GEOMETRY.BIN` (61 `R8_*` meshes) and `TEXTURES.BIN` (8 `R8_*` textures), renamed every solid/texture/material-hash prefix `R8_*` → `REGERA_*`, re-sorted lookup tables by `BinHash`, re-encoded JDLZ with roundtrip verification
  - Extracted `SECONDARY_LOGO_R8` (256×64 Regera badge) from `finilized\FRONTEND\FRONTB1.LZC` → `SECONDARY_LOGO_REGERA`
  - Ported exact `finilized` `ecar/r8` wheel fitment (`TireOffsets`, `RideHeight=-0.8`, camber, wheel well) and Koenigsegg hypercar handling/sound under `frontend/koenigsegg/regera`
  - Vanilla Audi `R8` (`R8`, `R8LMS`, `R8PROD`) remains 100% untouched!

### 3. Skipped Archives (Protected Existing Mods / No Mod Files)
- `rybetaszscarpack.rar` — 100% duplicate of already-installed Rybetasz's 10-Car Pack
- `7d3f1b-NFSMW Car Pack (Palmont Imports).rar` — Contains only `.url` / `readme.txt` download links (Google Drive & Mega), no car files
- `FastFuriousCarPack.zip` — Replacer pack overwriting 10 existing cars (`RX7` [would overwrite Mazda RX-7 4.0], `350Z`, `ECLIPSEGT`, `G35`, `IMPREZAWRXSTI`, `LANCEREVO9`, `MONARO`, `R32`, `SKYLINE`, `SUPRA`)
- `SilviaS15Spec.R.rar` — Legacy replacer (`setup.exe`) overwriting vanilla Infiniti `G35`

### 4. Career Safehouse Garage Capacity Extended: 6 → 10 Cars (Both Builds)
- Reverse-engineered `FEPlayerCarDB` in `NFSC.exe`: verified exact savegame array layout (`CarTable[200]`, `CustomizationRecords[75]`, `CareerRecords[10]` at `+0x15C70`).
- Patched both callers of `FEPlayerCarDB::GetNumCareerCars` (`0x004AD940`) from `cmp eax, 6` → `cmp eax, 10` (`0x06` → `0x0A` at file offsets `0x0B2AD0` [Car Lot buy check] and `0x0C8063` [pink slip/reward check]); clean 6-slot backup saved at `Shinanigons\_tools\NFSC.exe.6slot.bak`.

### 5. Post-Install Verification (Both Builds)
- `CarTypeInfos = 182` (safely under 200 CarLot & 255 byte limit), `Collisions = 180`, `DBModelParts = 209`
- **29/29** new cars verified across Binary + `CARS\` + VLT; **12/12** existing key cars preserved untouched; `rewards/car_unlocks.Children = 115`
- `Shinanigons - Dodi` visual stack intact (`SKY_NIGHT_CLOUDS_02`, 27 Better Paints / `Materials = 189`, `TexWizard` `DodiRemastered` pack)

### 6. Startup Crash Fix (`Out of Fastmem memory` at `0x0060BAB7`) — Both Builds
- **Root Cause:** Crash dump [NFSC.exe.20261216012943.log](<PROJECT_ROOT>) showed deliberate assert crash at `0x0060BAB7` (`"Out of Fastmem memory\n"` at `0x009D7D70`) while loading the expanded VLT database (`attributes.bin` + `FE_ATTRIB.bin` with 182 cars). Vanilla `NFSC.exe` only allocated `0x00232000` (2.19 MB) for `gFastMem` at `0x00698FBE`, and `NFSCUnlimiter.asi` did not expand `gFastMem`.
- **Fix:** Patched `gFastMem` allocation size at file offset `0x298FBE` (VA `0x00698FBE`) from `0x00232000` (2.19 MB) → **`0x01000000` (16 MB)** in both `Shinanigons - Cyberpunk\NFSC.exe` and `Shinanigons - Dodi\NFSC.exe`.
- **Follow-up Root Cause (`AttribAllocator` pool overflow):** The exact crashing pool was the separate `AttribAllocator` `FastMem` instance constructed at `0x006A87DE` (`push 0x00088400` = **545 KB**); the 182-car VLT load hit `EDX = 0x00088550` (336 bytes over 545 KB). Patched `0x2A87DF` (VA `0x006A87DF`) from `0x00088400` (545 KB) → **`0x00800000` (8 MB)** in both `Shinanigons - Cyberpunk\NFSC.exe` and `Shinanigons - Dodi\NFSC.exe`.

### 7. Quick Race Infinite Loading Fix (`REGERA` JDLZ End-of-Stream Underflow) — Both Builds
- **Root Cause:** Tracing `NFSC.exe`'s real `JDLZDecompress` (`0x0069C5CB`) revealed that when a decompressed block length is a multiple of 8 (`n % 8 == 0`, true for all 70 Regera solid/texture blocks), `NFSC.exe` performs one final `f1 == 1` refill byte read *after* the last literal byte without checking `ebx == 0`, causing `ebx` to underflow `0 → 0xFFFFFFFF` and infinite-loop whenever `REGERA` was loaded (as player car or AI opponent).
- **Fix:** Updated [build_regera_bins.py](<USER_HOME>) to append the required trailing `0x00` flag byte whenever `n % 8 == 0`, verified all **62/62** geometry solids + **8/8** textures against an exact replica of `NFSC.exe`'s x86 JDLZ loop, and deployed the fixed `CARS\REGERA\{GEOMETRY.BIN, TEXTURES.BIN}` to both `Shinanigons - Cyberpunk` and `Shinanigons - Dodi`.

### 8. Authentic Dodi `NFSH` Speedometer Installed (Fixed Frosted Square & Missing Blue Ring) — Both Builds
- **Root Cause:** `CustomHud.asi` v2.x (`326 KB`) rendered `[TACHOMETER_GAUGE]`'s `ArrowMaskedTexture`/`NumbersMaskedTexture` via a semi-opaque offscreen render target, creating the faint square box around the speedometer; disabling `[SPEEDBREAK_GAUGE]` also hid the blue outer ring.
- **Fix:** Copied authentic Dodi Remastered `CustomHud.asi` v1 (`420 KB`) + `CustomHUD\NFSH\` skin + `CustomHud.ini` (`HUDpath = CustomHUD\NFSH\`) from `finilized` (read-only) into both `Shinanigons - Dodi\scripts\` and `Shinanigons - Cyberpunk\scripts\`.

### 9. Fixed Corrupted Road Textures, AI Missing Car Bodies, & World Map Event Select Menu
- **Track Road Textures (`Shinanigons - Dodi`):** Found 88 `TEXCOMP_32BIT` road/world textures in `TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN` (including `TRN_CONCRETEHORIZCUT_*`, `TRN_PAVA_*`, `TRN_PAVB_*`, `TRN_CONC_*`) that were truncated by 4 bytes during Nikki import (rendering as blinding solid white lanes & vertical grey stripes) plus 16 non-power-of-2 textures. Re-encoded all **120** affected textures directly from clean extracted TPF originals into power-of-2, full-mipmap `DXT1`/`DXT5` DDS, removed 16 shared car/UI textures so `DodiRemastered` never interferes with car materials, and rebuilt `DodiRemastered\TEXTURES.BIN` (`241` textures, `0` bad).
- **AI Opponent Missing/Invisible Car Bodies (Both Builds):** Found 55/56 add-on cars inherited `RandomOpponent = True`, causing AI racers to spawn in kit-less add-on cars with vanilla `KIT01..KIT05` bodykits (floating wheels/grilles). Set `pvehicle.<car>.RandomOpponent = False` on all 56 add-on cars (verified `0/56` remaining) while keeping all 182 cars buyable/customizable/driveable by the player.
- **World Map Event Selection / Jump-To Menu (Both Builds):** Applied all 3 official Improvement Mod V2 compatibility patches (`ModCompatibility\ExtendedCustomization\Install.end`, `ModCompatibility\RemasteredUI\Install.end` [Vanilla Carbon — restores fixed `WorldMapMain` FNG + `FrontB2` FNGs], and `ModCompatibility\StylePoint\Install.end`) with **0 errors** in both builds.


### 10. Fixed Smeared Road/Hillside UV Tiling & Missing Career Car Lot Add-On Cars
- **Smeared Road & Hillside Textures (`Shinanigons - Dodi`):**
  - **Root Cause:** All 241 textures inside `TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN` had `TileableUV = NONE` (`D3DTADDRESS_CLAMP`), causing roads, cliffs, and hillsides whose UVs exceed `[0, 1]` to smear into longitudinal ribbons.
  - **Fix:** Matched **228/241** textures against original `TRACKS\STREAML5RA.BUN` (218) and `GLOBAL\GLOBALB.LZC` (10) plus 9 Safehouse/Garage floor & wall textures, restoring exact original `TileableUV` (`ALL_SIDES = 199`, `HORIZONTAL = 3`, `NONE = 39`), `ScrollType` (`TEXSCROLL_SMOOTH = 4`, `TEXSCROLL_SNAP = 2` for animated waterfalls/signs), `ScaleS/T`, `ScrollSpeedS/T`, `MipmapBiasType`, `RenderingOrder`, and `BiasLevel`. Verified `0` bad data lengths.
- **Career Mode Car Lots Missing All 56 Add-On Cars (Both Builds + Saves):**
  - **Root Cause:**
    1. Existing saves (`<SAVE_5>`, `<SAVE_4>`, `<SAVE_1>`) were created before the 56 add-on cars were installed, so their saved `FEPlayerCarDB::CarTable[200]` (`0x10BD0..0x11B70`) contained `0/56` add-on cars (Quick Race still showed them, while Career Car Lots strictly read `CarTable[200]` from the savegame).
    2. `2000gtr` and `bmwm3csl` were missing from `gameplay/rewards/car_unlocks.Children`.
  - **Fix:**
    1. Added `rewards/car_unlocks/2000gtr` and `rewards/car_unlocks/bmwm3csl` to `gameplay/rewards/car_unlocks.Children` (`115 → 117`, `0` errors; verified `56/56` add-on cars present) in **both** `Shinanigons - Dodi` and `Shinanigons - Cyberpunk`.
    2. Backed up original saves to `<USER_HOME>\Documents\NFS Carbon\_backup_pre_addon_cars\` and patched `<SAVE_5>`, `<SAVE_4>`, and `<SAVE_1>` with all **56/56** standalone add-on cars (`Muscle = 3`, `Exotic = 37`, `Tuner = 16`, exact VLT `FEKey`/`VehicleKey` hashes & unique handles) by freeing unused uncustomizable NPC/debug (`0x80020`) and pure quick-race preset (`0xF0010`) slots while keeping **100%** of Career Garage cars, `My Cars`, Vanilla Stock/Bonus cars, and `14` free slots for buying Career cars (`186/200` used; `NFSCExtraOptions` `CrashFix = 1` verified bypassing `MC02` checksum at `0x0089584B` in both builds).


### 11. Fixed Parts Menu Double Bar, NFSH Speedometer Redline Glow & High-RPM Muffled Engine Audio (Both Builds)
- **Parts Menu Overlapping Text + Icons (`FRONTEND\FRONTB2.BUN`):**
  - `ModCompatibility\RemasteredUI\Install.end` had replaced `FECUSTOMIZEPARTS` (`222,176 B`, `MD5 A5EA4CC0512E879FEF9932912CBE2E0C`) with Improvement Mod V2's text-only `FECUSTOMIZEPARTS` (`389,492 B`), causing both text labels and Extended Customization `NewUI = 1` icons to render together.
  - Restored ONLY `FECUSTOMIZEPARTS` from `BASE_NFSC\FRONTEND\FRONTB2.BUN` into both `Shinanigons - Dodi` and `Shinanigons - Cyberpunk` (MD5 verified; `WorldMapMain`, `FeCarSelect`, `FeVinylSelection`, and `FEAUTOSCULPTFRONTBUMPER` preserved untouched).
- **Speedometer Redline Color/Glow (`scripts\CustomHUD\NFSH\hud.ini`, Both Builds):**
  - Updated `NumbersMaxColor` from `0xFFFFFFFF` (white) → `0xFFFF1E1E` (red), added `NumbersMaxThreshold = 0.2`, and updated `ArrowMaskedColor` / `BackgroundMaskedColor` to bright red (`0xFFFF1E1E` / `0xFFFF0000`) so the tachometer flashes red when crossing redline.
- **Engine Audio Muffled at Max RPM (`Registry` + `SpeedCarbonPhys.ini` / `WidescreenFix.ini`):**
  - Confirmed ReShade 4.9.1 (`ReShade.asi` / `d3d9.dll`) does not implement `FPSLimit`, and Windows VirtualStore registry had `g_VSyncOn = 0` (uncapped 300+ FPS) and `g_AudioMode = 1` (Surround/Pro Logic II).
  - Set `g_VSyncOn = 1`, `g_AudioMode = 0` (Stereo), and `g_ShadowDetail = 2` in VirtualStore registry; matched physics tick rate to the `165 Hz` display (`SpeedCarbonPhys.ini` `PhysicsHZ = 165` in `Shinanigons - Dodi`, `NFSCarbon.WidescreenFix.ini` `SimRate = -1` in `Shinanigons - Cyberpunk`).


### 12. Fixed Missing `RX7` Stock Wheels & `NFSH` Speedometer Red-From-Idle Tint
- **`RX7` Missing Wheels (`GLOBAL\GLOBALB.LZC`):**
  - Audited all 182 cars in `DBModelParts`: `RX7` (`Mazda RX-7 4.0`) was the **only** car missing `RX7_KIT00_FRONT_TIRE` in `Shinanigons - Dodi\GLOBAL\GLOBALB.LZC` (even though `CARS\RX7\GEOMETRY.BIN` already contains `RX7_KIT00_FRONT_TIRE_A`).
  - Restored `RX7_KIT00_FRONT_TIRE` from `raw\GLOBAL\GLOBALB.LZC` into `Shinanigons - Dodi\GLOBAL\GLOBALB.LZC` (`RX7` parts `163 → 164`, verified `hasRX7_KIT00_FRONT_TIRE=True`, `CarTypeInfos=182`, `Materials=189`; verified `Shinanigons - Cyberpunk` already had it).
- **`NFSH` Speedometer Red From 0 RPM (`scripts\CustomHUD\NFSH\hud.ini`, Both Builds):**
  - Restored `ArrowMaskedColor = 0xFFFFFFFF`, `ArrowMaskedColor2 = 0x90FFFFFF`, `BackgroundMaskedColor = 0xFFAA0000`, and `BackgroundMaskedColor2 = 0x90FFFFFF` (so the tachometer stays clean white/blue from 0 RPM instead of glowing red at idle), keeping only `NumbersMaxColor = 0xFFFF1E1E` + `NumbersMaxThreshold = 0.2` for the redline flash.


### 13. Fixed `<PROFILE_NAME>` RX-7 Saved Wheel Preset & Patched Active In-Game Saves (`save\NFS Carbon\`)
- **Why RX-7 Wheels Were Still Missing in `<PROFILE_NAME>`:**
  - `WidescreenFix.ini` redirects active saves (`CustomUserFilesDirectoryInGameDir = save`) to `Shinanigons - Dodi\save\NFS Carbon\` (`<PROFILE_NAME>`, `<PROFILE_NAME>`, `A`).
  - Because `<PROFILE_NAME>`'s RX-7 (`Presets\30.bin`) was purchased *before* `RX7_KIT00_FRONT_TIRE` was restored to `GLOBALB.LZC`, `NFSCUnlimiter` Presitter had saved fallback wheel `0x9CB57EDC` (`AUTOSCLPT_STYLE10_17_25`) at offset `0x1B0` instead of `0xF01EED94` (`RX7_WHEEL`).
  - Backed up originals to `save\NFS Carbon\_backup_pre_fix\` and patched `<PROFILE_NAME>\Presets\30.bin` offset `0x1B0` (`0x9CB57EDC → 0xF01EED94` `RX7_WHEEL`).
- **Patched All 3 Active In-Game Saves With All 56/56 Add-On Cars:**
  - Injected all **56/56** standalone add-on cars directly into `<PROFILE_NAME>` (`194/200`, `6` free slots, `5/5` Career cars preserved), `<PROFILE_NAME>` (`190/200`, `10` free), and `A` (`189/200`, `11` free) using dynamic `CarTable[0]` detection (`0x12345678`) with zero NPC/preset slots deleted.



### 14. Fixed Cyberpunk Missing Safehouse Car & Free Roam Crash (`0x004AE320` — `CarTable[200]` Overflow on New Profiles, Both Builds)
- **Root Cause Found ([NFSC.exe.20261216233931.log](<PROJECT_ROOT>)):**
  - Crash at `NFSC.exe+0xAE320` (`mov eax, [ecx+8]` with `ECX = 0x00000000` — NULL active Career car pointer).
  - Inspecting `Shinanigons - Cyberpunk\save\NFS Carbon\<SAVE_1>\<SAVE_1>` revealed `CarTable[200]` was **200/200 FULL (`0` free slots, `0` owned Career cars)**: Improvement Mod V2's **38** `frontend/uncustomizable` traffic/cop/helicopter/debug vehicles (`police_rpd`, `police`, `truck`, `van`, `street`, `debug`) + `135` real playable cars + `45` presets = `218` entries, overflowing the fixed 200-slot savegame `CarTable` on every newly created profile (silently truncating ~18 real cars AND preventing the starter Career car from being created → no car on screen in Safehouse → crash on Free Roam).
- **Fixes Applied (Both `Shinanigons - Cyberpunk` and `Shinanigons - Dodi`):**
  1. Backed up `FE_ATTRIB.bin` & `gameplay.bin` to `Shinanigons\_tools\backup_pre_cartable_fix\`.
  2. Removed the 38 `frontend/uncustomizable` traffic/cop/helicopter/debug nodes + their 6 category folders from `GLOBAL\FE_ATTRIB.bin` (`44/44 ok, 0 errors`; `frontend/uncustomizable` restored to vanilla `0` children; `pvehicle`/`aivehicle` traffic, cops, helicopters, and Challenge Series remain 100% untouched).
  3. Verified **135 playable cars** (all vanilla + all IMV2 real cars + all 56 standalone add-on cars) + **45 presets** = **180/200** (`20` free slots on every brand-new profile, zero truncated cars).
  4. Backed up broken empty `<SAVE_1>` save to `Shinanigons - Cyberpunk\save\NFS Carbon\_backup_broken_<SAVE_1>\<SAVE_1>` and copied working `<PROFILE_NAME>` save (with all 56 add-on cars, 5 garage cars, `$98M`, and fixed RX-7 wheels) into `Shinanigons - Cyberpunk\save\NFS Carbon\<PROFILE_NAME>\`.



### 15. Cyberpunk High-Detail & Sharpness Upgrade (`Shinanigons - Cyberpunk`)
1. **VirtualStore Graphics Registry Maxed Out:**
   - Enabled `g_FSAALevel = 2` (4x MSAA), `g_ShadowDetail = 2` (High), `g_RoadReflectionEnable = 2` (High), `g_CarEnvironmentMapEnable = 3`, `g_WorldLodLevel = 3`, `g_CarLodLevel = 1`, `g_ShaderDetailLevel = 3`, `g_TextureFiltering = 2` (Anisotropic), `g_VisualTreatment = 1` (High), `g_VSyncOn = 1`, `g_AudioMode = 0` (Stereo).
2. **2× HD Reflections & Chrome (`scripts\NFSCHDReflections.ini`):**
   - Bumped `CubemapScale = 2.0`, `RoadScale = 2.0`, `MirrorScale = 2.0`, `PIPScale = 1.5`, `RestoreDetails = 2` (car models, lights & particles in reflections/mirror), `TrueFlareSize = 2`, `RealFrontEndReflections = 1`, `ReflectionBlurStrength = 0.5`, and `RealisticChrome = 1` (keeping `DisableFlareRotation = 1` and `RestoreSkybox = 1`).
3. **Layered HD Roads & Buildings Under Cyberdized (`TexWizard`):**
   - Hard-linked our UV-fixed `DodiRemastered\TEXTURES.BIN` (`119 MB`, `0` extra disk bytes) into `Shinanigons - Cyberpunk\TRACKS\TexturePacks\DodiRemastered\` and placed it **first** in `scripts\TexWizard.json` so it upgrades vanilla roads/asphalt/buildings while `Cyberdized`, `Holograms\1`, and `Holograms\2` load on top with highest priority.
4. **ReShade (`scripts\ReShade.asi`) + Custom `CYBERPUNK_SHINANIGONS.ini` Preset:**
   - Installed ReShade 4.9.1 (`scripts\ReShade.asi` + `reshade-shaders\` + `ReShade.ini` with `SkipLoadingDisabledEffects=1` for fast startup) and created `CYBERPUNK_SHINANIGONS.ini` (`SMAA`, AMD `CAS` sharpening, `Clarity`, `qUINT_bloom` tight neon glow, `Colourfulness`, and `Deband` for the 8K skybox; press `Home` in-game to customize live).



### 16. Batch 3 Mod Expansion, Dodi 2× Reflection Parity, Cyberpunk Wet HD Roads & 10-Preset ReShade Switcher (Both Builds)
1. **Newly Installed Mods (Both `Shinanigons - Dodi` & `Shinanigons - Cyberpunk`):**
   - **NFSC HD Vinyls v3.0 (`2048` Vector + `2048` Raster):** Applied via `BinaryAutoRunner` (`0` errors) and hard-linked `CARS\TEXTURES.BIN` & `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN` across builds (`0` extra disk space).
   - **NFSC ENG&EXH LOOP Volumes FIX:** Applied via `OgviAutoRunner` (`2,171/2,171 ok, 0 errors` combined with NextGenFX VLT; skipped 12 VltEd-only logging-truck `RPM_CrossFade_Points` lines).
   - **UGarage 1.0 (NFS Underground 1 Garage) + Official `NFSCFELoader.asi`:** Downloaded `NFSCFELoader.asi` (`253,952 B`) from ArchieGoldmill's official GitHub repo and installed `FRONTEND\PLATFORMS\UG1.BIN` (hard-linked across builds) + `scripts\NFSCFELoader.ini`.
   - **NextGenFX v3.0 (Full Stack):**
     - Installed `FX\` (`visualtreatment.fx`, `screeneffect.fx`, `particles.fx`, `MODULES\`, `TEXTURES\`), `Texture_Shader_Loader_Carbon.asi` (configured `EnableConsole = 0`, `LastPreset = NGFX-Standard.ini`; in-game ImGui menu on **`Insert`**), `NFSCarbon.XboxRainDroplets.asi/.ini`, `NFSCRoadReflectionControl.asi/.ini` (`DryDampness = 0.85` Cyberpunk / `0.65` Dodi, `WetDampness = 1.5`), **Flares** (Binary + `VANILLA_INSTALL.nfsms`), and **Emitter Overhaul** (`emitterdata`, `emittergroup`, `simsurface`, skipping 6 pre-existing Improvement Mod V2 nodes).
     - **Dodi Protection:** Copied `IDI_SKY_FX` → `shaders\IDI_SKY_FX` and disabled `XNFS-ShaderLoader-Carbon.asi` (`_disabled_asi\`) so `Texture_Shader_Loader_Carbon.asi` natively loads BOTH NextGenFX `FX\*.fx` AND Dodi's stormy sky `shaders\IDI_SKY_FX` with zero hook conflict; skipped `NextGenFX\Filter` on Dodi to preserve Dodi's authentic `FILTER0..3` (installed `NextGenFX\Filter` on Cyberpunk only).
   - **Skipped Safely:**
     - `NFSC-UnlockableDLC` (`Paid DLC Cars.nfsms`): README warns incompatible with Improvement Mod — all 6 Paid DLC cars (`G35`, `997 Turbo`, `Challenger '71`, `Corolla AE86`, `Shelby GT500 '07`, `Pagani Zonda F`) are already unlocked in both builds by Improvement Mod V2.
     - `Speed_Lines_v1.2.zip`: Already installed in Phase 1.
2. **Cyberpunk HD Roads Fix:**
   - Verified `0` texture name overlap between `DodiRemastered` (`241` textures, `92` HD road/pavement textures) and `Cyberdized` (`2,816` + `377` + `384`).
   - Upgraded `TexWizard.asi` to **v1.3** in both builds (`autoScan = false`), placed `DodiRemastered` **last** in `Shinanigons - Cyberpunk\scripts\TexWizard.json` so `GetTextureInfo` resolves it first without touching any Cyberdized signs/holograms, and enabled **`NFSCRoadReflectionControl.asi` (`DryDampness = 0.85`)** + NextGenFX `screeneffect.fx` for wet reflective cyberpunk streets.
3. **Dodi Visual Parity Upgrade (`Shinanigons - Dodi\scripts\NFSCHDReflections.ini`):**
   - Bumped `RoadScale = 2.0`, `VehicleScale = 2.0`, `MirrorScale = 2.0`, `PIPScale = 1.5`, `RealFrontEndReflections = 1`, `ReflectionBlurStrength = 0.5`, `RealisticChrome = 1` (while preserving `ImproveReflectionLOD = 2`, `XB360Reflections = 1`, `RestoreSkybox = 1`, `ReplaceVisualTreatment = 0`).
4. **10-Preset ReShade Pack + Instant Live Switcher (Both Builds):**
   - Installed 10 verified presets in `ReShadePresets\` (`01_Cyberpunk_Neon_Crisp` through `10_Pure_Crisp_MaxFPS`, including authentic Dodi V1 & V2 presets) with **`Page Down`** (Next), **`Page Up`** (Previous), **`Pause`** (Toggle ON/OFF), and **`Home`** (Overlay) bound in `ReShade.ini` and `scripts\ReShade.ini` (`PresetTransitionDelay = 300`).



### 17. Fixed Blue Pause/Options Screen & Missing Mazda RX-7 / RX-7 RZ Bodykit Parts (Both Builds)
1. **Blue/Blurry Pause & Options Menu:**
   - Disabled `PauseScreenBlur = 0` in `scripts\NFSCExtraOptionsSettings.ini` (was `1`, triggering Carbon's heavy blue pause blur overlay amplified by NextGenFX).
   - Switched NextGenFX default `LastPreset` in `scripts\Texture_Shader_Loader.ini` from `NGFX-Standard.ini` (`ui_PresetSelector = 7` heavy blue NFS Carbon tint) → `VANILLA+.ini` (clean neutral colors; press `Insert` anytime to pick another NextGenFX preset).
   - Rebound ReShade Toggle ON/OFF (`KeyEffects`) from `Pause/Break` (`19`, collided with Extra Options `FreezeCamera`) → **`End`** (`35`).
2. **Mazda RX-7 RZ (`RX7RZ` — Rocketbunny Add-On) & Mazda RX-7 4.0 (`RX7`) Bodykit Parts:**
   - **Root Cause (`RX7RZ`):** Because `RX7` had been replaced by `Mazda RX-7 4.0` before `RX7RZ` was added, `DBModelParts/RX7RZ` had mistakenly copied `Mazda RX-7 4.0`'s 163 parts (`KIT00..KIT08`, `KITW01..KITW11`, `0` doors) instead of matching `CARS\RX7RZ\GEOMETRY.BIN` (`709` solids: `KIT00..KIT03` Autosculpt + `KITW01..KITW05` Rocketbunny/widebody + 13 door/right-side parts).
   - **Fix (`RX7RZ`):** Rebuilt `GLOBAL\GLOBALB.LZC -> DBModelParts/RX7RZ` (`166` parts, `13` doors, exact `KIT00..KIT03` + `KITW01..KITW05` match, `0` errors) in both builds.
   - **Fix (`RX7` Mazda RX-7 4.0):** Removed ghost `RX7_KITW11_SKIRT` (no mesh in `GEOMETRY.BIN`; Veilside Fortune skirts are built into `KITW11_BODY`) and verified all 20 bodykits (`KIT00..KIT08`, `KITW01..KITW11`) have 100% of their meshes present (bumpers/skirts/hoods/lights are modular parts selected in the Parts Menu under Extended Customization).



### 18. Fixed Green Lights in Cyberpunk, Enabled Speed Lines, & Remapped Laptop-Friendly Hotkeys
1. **Speed Lines Enabled (`scripts\ExtendedCustomization.ini`, Both Builds):**
   - Set `LightTrail = 2` (player + AI cars) and `LightTrailSpeed = 80` (KMH); verified VLT emitters `fxcar_lighttrail` (`0x3D8D9CBD`) → `em_carlightstreak` (`0xD9331C38`) intact in both builds.
2. **Fixed Green Lights & Protected 8K Skybox in `Shinanigons - Cyberpunk`:**
   - **Root Cause:** The hard-linked `DodiRemastered\TEXTURES.BIN` contained Dodi's green `FLARE_TEXTURE_PAGE`, 7 `SKY_NIGHT_*` sky textures, and 2 `SFX_TRACKBARRIERNEONARROW*` arrows; `NextGenFX\Flares` had also overwritten Cyberdized's custom flare texture & lamppost flare settings.
   - **Fix:** Built a dedicated `Shinanigons - Cyberpunk\TRACKS\TexturePacks\CyberpunkRoads\TEXTURES.BIN` (`231` HD road/building textures kept, all `10` Dodi flare/sky/arrow textures stripped, `0` errors), pointed `Cyberpunk\scripts\TexWizard.json` to `CyberpunkRoads`, removed `Cyberpunk\TRACKS\TexturePacks\DodiRemastered`, and restored Cyberdized's `FLARE_TEXTURE_PAGE.dds` + `Optional_custom_lamppost_flare_fx.nfsms`.
3. **Laptop-Friendly Extra Options Hotkeys (`scripts\NFSCExtraOptionsSettings.ini`, Both Builds):**
   - `ToggleCops = 119` (**`F8`** — replaces `Scroll Lock`)
   - `ChangeHeatLevel = 120` (**`F9`** — replaces `Page Up`, freeing `Page Up`/`Page Down` exclusively for ReShade preset switching)
   - `FreezeCamera = 121` (**`F10`** — replaces `Pause/Break`)

---

## 19. Koenigsegg Regera ("Koenigsegg Le Mans") Crash & Lamborghini Terzo Millennio Part Textures Fix (Both Builds)
- **Root Causes Identified (from Windows Event Log `NFSC.exe+0x2AABF2` & 182-car full BIN/TPK audit):**
  1. **Koenigsegg Regera (`REGERA`)**:
     - `FRONTEND\FRONTB1.LZC -> SECONDARY_LOGO_REGERA` had been copied from `SECONDARY_LOGO_R8` (`"Le mans quattro"`), making the car display as **"Koenigsegg Le Mans"** in the Car Lot.
     - `CARS\REGERA\GEOMETRY.BIN` (`4.63 MB`) and `CARS\REGERA\TEXTURES.BIN` (`1.58 MB`) were the **only** car files out of all 182 cars with expanded JDLZ blocks (`csz > rsz` on all 62 solids & all 8 textures, e.g., `196,831 > 174,924`), missing `0xB3320000` (`TPKData`) container, and `37` meshes still referencing `R8_SKIN1` (`0xF2F9700E`) instead of `REGERA_SKIN1` — causing a streaming buffer overflow crash at `NFSC.exe+0x2AABF2` (`rep movsd`).
  2. **Lamborghini Terzo Millennio (`TERZO`)**:
     - `CARS\TERZO\TEXTURES.BIN` was the **only other car** out of all 182 cars missing the `0xB3320000` (`TPKData`) container, with `7/11` texture blocks (`TERZO_BADGING`, `TERZO_SKIN2/3/4`, `TERZO_NEON`, `TERZO_TIRE`, `TERZO_KIT00_HEADLIGHT_GLASS_ON`) at unaligned offsets, empty `TPKInfo` name/hash (`0x00000000`), `176/187` unaligned solid offsets in `GEOMETRY.BIN`, and `60` ghost Gallardo customizer parts in `GLOBALB.LZC -> DBModelParts/TERZO`.
- **Fixes Applied to BOTH `Shinanigons - Dodi` & `Shinanigons - Cyberpunk`:**
  - Rebuilt `CARS\REGERA\TEXTURES.BIN` (`876,648 B`, all 8 textures compressed `31–91%` via native `Nikki.Utils.Interop.Compress(JDLZ)`, wrapped in proper `0xB3320000` container, 16-byte aligned, round-trip verified) and `CARS\REGERA\GEOMETRY.BIN` (`2,512,032 B`, all 62 solids compressed `csz < rsz`, `103` texture refs remapped incl. `R8_SKIN1 -> REGERA_SKIN1`, 16-byte aligned).
  - Generated and injected a new crisp `256x64` **`REGERA`** badge into `FRONTEND\FRONTB1.LZC -> FRONTENDTEXTURES\SECONDARY_LOGO_REGERA` (`0` errors).
  - Rebuilt `CARS\TERZO\TEXTURES.BIN` (`669,352 B`, all 11 textures wrapped in proper `0xB3320000` container, 16-byte aligned, valid `TPKInfo` name/hash) and `CARS\TERZO\GEOMETRY.BIN` (`7,861,792 B`, all 187 solids 16-byte aligned).
  - Pruned ghost customizer kit/bumper/skirt/hood entries in `GLOBAL\GLOBALB.LZC -> DBModelParts` for `REGERA` (`299 -> 234`) and `TERZO` (`299 -> 239`) (`0` errors).
  - **Verification:** Re-ran 182-car audit across both builds — `0` corrupt TPK chunks, `0` missing `0xB3320000` wrappers, `0` `csz > rsz` blocks, `0` unresolved `R8_SKIN1` refs.

---

## 20. BMW 135i / 850CSi / Acura NSX Missing Body Parts & Split Track Road Textures Fix (Both Builds)
- **Root Causes Identified (from in-game screenshots & full DBModelParts/STREAML5RA audit):**
  1. **BMW `135I` & `850CSI` missing bodies/bumpers/wheels:** Both `.end` installers ran `copy_collection DBModelParts RX7 ...` *after* Tekizyte's `Mazda RX-7 4.0` had replaced vanilla `RX7` with a non-standard 163-part layout (`dmp=163`), breaking their stock bodies, bumpers, and wheels.
  2. **Acura `NSX` (and sibling BMW/Acura/Miata/Shelby add-ons) missing rear window/taillights:** Their `.end` installers copied `DBModelParts` from Extended Customization-modified vanilla cars (`dmp=299`, missing the non-morph `KIT00_REAR_WINDOW` slot and adding `STOCK=True` to `BRAKELIGHT`s).
  3. **Split half-black / half-bright road lanes in Palmont City (`Dodi` & `Cyberpunk`):** `STREAML5RA.BUN` uses 28 road diffuse/normal variants (`TRN_CONCRETEHORIZCUT_BYBL_01_D`, `TRN_CDCONC_WD_01_D/_N`, `TRN_CDCONC_WLSHOULDER_01_D`, `TRN_CONC_WD_01_D/_N`, `TRN_CONC_WLSHOULDER_01_D/_N`, `TRN_CONC_WLSHOULDER_02_D/_N`, `TRN_CONC_YL_01_D/_N`, `TRN_PAVA_WDIAL_01_D`, `TRN_PAVB_WDIAL_01_D`, `TRN_PAVB_NL_01_D/_N`, `TRN_PAVB_WD_02_D/_N`, `TRN_CDPAVB_WD_01_N`, `TRN_CONCRETEHORIZCUT_WL_01_N`, `TRN_PAVA_WL_01_N`, `TRN_PAVB_WL_01_N`, `TRN_PAV_DRIFTLINES_02_N`, `TRN_PAV_OLDCRACKED_01_N`, `TRS_PAVA_01_N`, `TRS_PAVPARKING_01_N`, `TRS_PAV_DRIFT_02_N`, `TRT_PAVB_GRAVELA_02_N`) that were missing from `DodiRemastered\TEXTURES.BIN` & `CyberpunkRoads\TEXTURES.BIN`, causing those lanes to fall back to vanilla gray concrete right next to HD dark wet asphalt. In Dodi, `DryDampness = 0.65` also reflected the bright overcast sky too strongly onto the road surface.
- **Fixes Applied to BOTH `Shinanigons - Dodi` & `Shinanigons - Cyberpunk`:**
  - Rebuilt clean 277-part vanilla `DBModelParts` from untouched `raw\Need for Speed Carbon\GLOBAL\GLOBALB.LZC` for all **26** affected add-on cars (`135I`, `850CSI`, `NSX`, `INTEGRATYPER`, `NSX17`, `RLASPEC`, `TSX`, `128I`, `2002TURBO`, `335E92`, `BMWM3E30`, `BMWM3E36`, `BMWM3E92`, `BMWM3GTS`, `BMWM5`, `BMWM5E34`, `BMWM5E60`, `BMWM5F10`, `BMWM6F13`, `M635CSI`, `X5`, `X6M`, `Z4`, `Z8`, `MX5MIATA`, `SHELBY500`) (`0` errors).
  - Injected all **28** missing Palmont road diffuse & normal textures (cloned from their exact HD dark-asphalt sister tiles) into `DodiRemastered\TEXTURES.BIN` (`241 -> 269` textures) and `CyberpunkRoads\TEXTURES.BIN` (`231 -> 259` textures) (`0` errors).
  - Tuned `Shinanigons - Dodi\scripts\NFSCRoadReflectionControl.ini`: `DryDampness = 0.28` (down from `0.65`, keeping wet sheen without mirror-white overcast sky glare; Cyberpunk kept at `0.85`).

---

## 21. Complete Road, Intersection, Sidewalk & Curb Overhaul (ApexTextures v2 Integration — Dodi & Cyberpunk)
- **Root Causes Diagnosed (Fortuna / Ocean View / Chinatown Screenshots):**
  1. `DodiRemastered\TEXTURES.BIN` originally came from Dodi's `v1` (`CarbonRemasteredTextures.tpf`), which mixed **two incompatible road bases** (`b=16` pitch-black coarse granular asphalt vs `b=35–46` smooth bright gray planks — 2.5×–3× brightness seams right across adjacent lanes), encoded roads as **`DXT1` (`Alpha = 255`)** instead of EA's **`DXT5` wetness specular alpha (`a = 25..95`)** (causing blinding white sky glare), and had `TRN_PAVA_CLEAN_01_D` mistakenly assigned dark bricks.
  2. Dodi's actual seamless road/sidewalk/showroom pack lives in **`TEXTURES MOD\v2\ApexTextures.tpf`** (57/58 TexMod CRC32 hashes matched directly to `STREAML5RA.BUN` & `STREAML5RB.BUN`), including `TRN_TILE_SANTAFE_01_D/_N`, unified `DXT5` wet-puddle roads (`a = 51..95`), matching sidewalks, and all 8 showroom/car-lot floor textures.
  3. Several Fortuna sidewalk/curb/cobble/stair textures (`ARC_CONCRETE_PAVEMENT_01_D`, `ARC_CONCRETE_YELLOWCURB_01_D/_N`, `TRN_TILE_SANTAFE_01_D/_N`, `TRS_COBBLESTONE_01_D/_N`, `ARC_CONCRETE_PARKINGLOT_01_D/_N`, `ARC_CONCRETE_STAIRS_*`) were still absent from `DodiRemastered\TEXTURES.BIN`.
  4. The 28 road textures previously added via `TPKBlock.AddTexture()` defaulted to `AlphaBlend = TEXBLEND_BLEND` (and `_N` to `AlphaUsage = TEXUSAGE_MODULATED`) instead of `TEXBLEND_SRCCOPY` / `TEXUSAGE_NONE`.
- **Fixes Applied:**
  - **`Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN`** (`269 -> 289` textures, `180.3 MB`, Nikki reload verified):
    - Replaced `114` and added `20` unified mipmapped textures from `ApexTextures.tpf` (`v2`) at VRAM-safe HD resolutions (`512x2048` / `1024x1024` `DXT5` with real puddle wetness alpha for `_D`, `DXT1` for `_N`), covering **100%** of Palmont road lanes (`PAVA`, `PAVB`, `CDPAVB`, `CONCRETEHORIZCUT`, `CDCONCHORIZCUT`, `CDCONC`, `CONC`, `PAVC` streetcar tracks, drift tracks), intersections & parking lots (`TRS_PAVA_INT`, `TRS_PAVB_INT`, `TRS_CONCRETEHORIZCUT_INT`, `TRS_PAVA_01`, `TRS_PAVPARKING_01`, `ARC_CONCRETE_PARKINGLOT_01`), sidewalks & curbs (`TRN_SIDEWALK_CLEAN_01`, `TRN_SIDEWALKB_01`, `TRN_TILE_SANTAFE_01`, `ARC_CONCRETE_PAVEMENT_01`, `ARC_CONCRETE_YELLOWCURB_01`), cobblestones & concrete stairs, plus all 8 `STREAML5RB` showroom/garage floors.
    - Fixed `63` texture flags (`TEXBLEND_SRCCOPY` on all opaque `_D`/`_N`, `TEXUSAGE_NONE` on all `_N`; `badRoadFlags = 0`).
    - Tuned `Shinanigons - Dodi\scripts\NFSCRoadReflectionControl.ini`: `DryDampness = 0.50` (matched to true `DXT5` wetness alpha `51..95`).
  - **`Shinanigons - Cyberpunk\TRACKS\TexturePacks\CyberpunkRoads\TEXTURES.BIN`** (`259 -> 266` textures, `133.8 MB`, Nikki reload verified):
    - Fixed `45` texture flags (`TEXBLEND_SRCCOPY` / `TEXUSAGE_NONE`; `badRoadFlags = 0`) and added the `7` missing sidewalk/curb/cobble textures (`ARC_CONCRETE_PAVEMENT_01_D`, `ARC_CONCRETE_YELLOWCURB_01_D/_N`, `TRN_TILE_SANTAFE_01_D/_N`, `TRS_COBBLESTONE_01_D/_N`) darkened to match Cyberpunk's neon-wet palette.

---

## 22. Full `finilized` Dodi Remastered Graphics, Shaders, ReShade & Physics Parity Sync
- **Full 3-Way Byte/MD5/VLT Audit (`finilized` vs `raw` vs `Shinanigons - Dodi`):**
  - Scanned all 2,148 files in `finilized\Need For Speed Carbon Remastered` (strictly read-only) plus all 80 VLT classes (`attributes.bin`, `fe_attrib.bin`, `gameplay.bin`), `GLOBAL\GLOBALB.LZC`/`INGAMEA.BUN`, `TRACKS\`, `SOUND\`, `mods\`, `shaders\`, `reshade-shaders\`, `scripts\`, and `NFSC.exe`.
  - Confirmed `finilized` has **0** VLT handling/physics edits in `attributes.bin` (`0` diffs across all 80 classes vs `Shinanigons - Dodi`); its better driving feel comes purely from `SpeedCarbonPhys.ini` (`PhysicsHZ = 120`) + `NFSCarbon.WidescreenFix.ini` (`SimRate = -1`).
- **Exact Fixes Applied to `Shinanigons - Dodi` (`32/32` parity checks passed, `0` errors):**
  1. **Shader Pipeline:** Disabled NextGenFX (`Texture_Shader_Loader_Carbon.asi` + `.ini`), `NFSCRoadReflectionControl.asi` + `.ini`, and `NFSCarbon.XboxRainDroplets.asi` + `.ini` (moved to `_disabled_asi\`) — NextGenFX was overriding `visualtreatment.fx`, `Particles.fx`, and `screeneffect.fx` on top of Dodi's lighting. Restored exact `XNFS-ShaderLoader-Carbon.asi` + verified MD5 parity on `IDI_SKY_FX`, `shaders\IDI_CAR_FX`, `shaders\IDI_CARNORMALMAP_FX`, `mods\SPHTSHADERS.BUN`, `mods\WorldFiltersAndSky-Xan1242.bun`, `XNFSModFiles.asi/.ini`, and `SpeedReflect.asi`.
  2. **ReShade 4.9.1:** Verified `scripts\ReShade.asi` MD5-matches `finilized\d3d9.dll` and all `329` `reshade-shaders\` files are identical (`0` missing/diff). Reordered `ReShadePresets\` so `#01 = 01_Dodi_V1_Remastered.ini` (`RESHADE_V1.ini`), `#02 = 02_Dodi_V2_Cinematic.ini` (`RESHADE_V2.ini`), `#03 = 03_Dodi_V1_Daytime.ini` (`RESHADE_V1_DAYTIME.ini`) + presets `04..11`; pointed `ReShade.ini` and `scripts\ReShade.ini` to `01_Dodi_V1_Remastered.ini` (was previously stuck on `09_Gritty_Underground_Film.ini`). Verified all shader `.fx` dependencies exist.
  3. **Reflections & Motion Blur:** Synced exact `finilized` `NFSCHDReflections.ini` and `NFSCMBlurControl.ini` (MD5 match).
  4. **Physics:** Synced exact `finilized` `SpeedCarbonPhys.ini` (`PhysicsHZ = 120`) and set `NFSCarbon.WidescreenFix.ini` `SimRate = -1` (was `0`, disabling gameplay simulation rate sync).
  5. **Textures:** Verified `DodiRemastered\TEXTURES.BIN` (`189.1 MB`, `289` textures via `TexWizard.asi`) contains both `v1` (`CarbonRemasteredTextures.tpf`, 226/228 world textures) and `v2` (`ApexTextures.tpf`, 57/57 road/sidewalk/showroom textures) natively without needing TexMod.
  6. **Optional Mod:** Copied inactive `scripts\Daytime mod\` folder (`SpeedCarbonDaytimeRockport.asi` + `.ini`) from `finilized`.

---

## 23. Pink-Leaf Alpha Box Fix, High-Bitrate Cutscenes, Cyberpunk Physics Sync & 20 Curated ReShade Presets
- **Live Verification of `Shinanigons - Dodi`:** Confirmed from `scripts\ReShade.log` that all 10 `finilized` `RESHADE_V1.ini` shaders (`AmbientLight`, `FilmicPass`, `FXAA`, `Levels`, `MagicBloom`, `Vibrance`, `Vignette`, `SMAA`, `qUINT_ssr`, `FilmicSharpen`) loaded cleanly with `0` errors alongside `XNFS-ShaderLoader-Carbon.asi`, `WorldFiltersAndSky-Xan1242.bun`, `SPHTSHADERS.BUN`, and `DodiRemastered\TEXTURES.BIN`.
- **Translucent Box Around Pink Leaves / Foliage Fixed (Both Builds):**
  - Root cause: `ORG_TREELINE_SPRING_01_D/_02_D` contained a solid low-alpha rectangle (`alpha = 2..15`) across the upper quad, and pink cherry blossom trees (`ORG_TREE_POPLAR_01_D`, `ORG_TREE_DEAD_02_D`, `ORG_TREE_SPRING_01/02_D`, `ORG_BUSH_SPRING_02_D`, `TUNER_TREE_POPLAR`) had `8,900+` low-alpha halo pixels (`1..40`) + `TEXBLEND_SRCCOPY` instead of EA's vanilla `TEXBLEND_BLEND`.
  - Cleaned **21** foliage textures (hard-clamped `alpha < 95 -> 0`, zeroed RGB on transparent pixels, zeroed 2-px border on leaf cards, clamped mipmap alpha bleed `< 64 -> 0`, re-encoded mipmapped `DXT5`) and injected into **both** `DodiRemastered\TEXTURES.BIN` and `CyberpunkRoads\TEXTURES.BIN` with exact vanilla `TEXUSAGE_PUNCHTHRU` + `TEXBLEND_BLEND`.
- **High-Bitrate Cutscenes Copied (Both Builds):** Copied all `58` higher-bitrate English `.vp6` cutscenes from `finilized\MOVIES\` into both `Shinanigons - Dodi\MOVIES\` and `Shinanigons - Cyberpunk\MOVIES\` (`6.23 GB` still free).
- **Cyberpunk Physics & Motion Blur Sync:** Copied `SpeedCarbonPhys.asi` + `SpeedCarbonPhys.ini` (`PhysicsHZ = 120`, paired with existing `SimRate = -1`) and `NFSCMBlurControl.ini` into `Shinanigons - Cyberpunk\scripts\`.
- **20 Web-Researched & Strictly Validated ReShade Presets (`10` Dodi + `10` Cyberpunk, `0` errors):**
  - **Dodi (`ReShadePresets\01..10`, default `#01` = exact `finilized\RESHADE_V1.ini`):** `01_Dodi_V1_Remastered`, `02_Dodi_V2_Cinematic`, `03_Dodi_V1_Daytime`, `04_NextGen_Photoreal_SSR_PD80`, `05_Wet_Asphalt_Raytraced_Look`, `06_NFS_2015_Rainy_Ventura_Bay`, `07_Gran_Turismo_TrueHDR_Clean`, `08_Tokyo_Midnight_Wangan`, `09_Cinema_35mm_Underground`, `10_Ultra_Crisp_MaxFPS`.
  - **Cyberpunk (`ReShadePresets\01..10`, default `#01` = `01_Cyberpunk_2077_NightCity_SSR`):** `01_Cyberpunk_2077_NightCity_SSR`, `02_Blade_Runner_2049_Amber_Teal`, `03_Tokyo_Synthwave_HyperNeon`, `04_Hyper_Wet_Neon_Mirrors`, `05_NFS_Heat_PalmCity_Night`, `06_Akira_NeoTokyo_35mm`, `07_OLED_Midnight_Stealth`, `08_Dodi_V1_Remastered_Look`, `09_Photoreal_Clean_HDR`, `10_Cyber_Pure_MaxFPS`.


---

## 24. Redux 2.1.3 Selective Merge (5 Cars, ZPatch, ExtendedCustomizationCars, HD Maps, Vinyls) + NFS No Limits Garages + 21 LUT Filter Pack (Both Builds)
- **Standalone Mods & Patches Installed in BOTH `Shinanigons - Dodi` & `Shinanigons - Cyberpunk`:**
  1. **`scripts\ZPatchCarbon.asi`** (from Redux 2.1.3) — installed in both builds.
  2. **`scripts\ExtendedCustomizationCars\`** — merged `+38` new Redux per-car Extended Customization presets (`45` total; existing 7 configs preserved untouched).
  3. **HD World Map & Minimap (`TRACKS\L5RA\`)** — verified 100% pure 2D UI (`TRACKMAPS.BIN`, `MINI_MAP_CASINOTOWN_LOCKED.BIN`, `MINI_MAP_CASINOTOWN_UNLOCKED.BIN`, zero 3D world/road texture conflicts) and installed in both builds.
  4. **NFS No Limits Garages Pack** (`150351-NFS_No_Limits_Garages_Pack_[C].zip`) — installed `FRONTEND\PLATFORMS\NFSNL.BIN` (`50.4 MB`) + `scripts\NFSCFELoader.ini` in both builds (previous `UG1.BIN` & `NFSCFELoader.ini.ug1_bak` preserved).
  5. **NFSC LUT Filter Pack** (`55649f-NFSC LUT FILTER PACK (1).rar`) — installed all `21` custom `.dds` LUT filters into `FX\TEXTURES\LUTs\` in both builds (live-switchable via NextGenFX `Insert` menu in Cyberpunk; Dodi's `finilized` lighting untouched).
  6. **NextGenFX v3.0 Audit** (`28625f-[NFSC] NextGenFX v3.0 (1).rar`) — verified byte-for-byte **100% MD5-identical** to Cyberpunk's already-installed NextGenFX v3.0 (nothing outdated; kept disabled in Dodi to preserve `finilized` lighting).
- **5 Standalone Add-On Cars Ported from Redux 2.1.3 (`182 -> 187` Total `CarTypeInfos`, BOTH Builds):**
  - Added **`3000GT4`** (Mitsubishi 3000GT VR-4), **`FC`** (1991 Mazda RX-7 FC3S), **`GTR12`** (2012 Nissan GT-R R35 Black Edition), **`S2000`** (Honda S2000), and **`SILVIAS14`** (1998 Nissan Silvia S14 / 200SX) — verified `0` corrupt JDLZ/TPK blocks across all 5 cars, plus `+146` missing Redux `SOUND\ENGINE\` `.gin`/`.abk` audio files.
  - Merged into `GLOBAL\GLOBALB.LZC`: `+5 CarTypeInfos`, `+5 DBModelParts` (`3000GT4=159`, `FC=49`, `GTR12=86`, `S2000=303`, `SILVIAS14=238`), plus `3000GT4_MISC`, **`VEE_TEXTURES`** (`54` seat/grille/chassis textures), **`NCMATERIAL`** (`41` carbon/alcantara/grille textures), **`NCTEXTURE`** (`22` textures incl. S2000 `ENF20C` engine bay), and `7` missing `GLOBALTEXTURES` entries (`0` missing part textures).
  - Merged into `FRONTEND\FRONTB1.LZC`: `+6` logos (`SECONDARY_LOGO_3000GT4`, `FC`, `GTR12`, `S2000`, `SILVIAS14`, `CARSELECT_MANUFACTURER_HONDA`).
  - Cloned full `87`-collection VLT dependency closure + `5` `gameplay/rewards/car_unlocks/<car>` entries into `GLOBAL\attributes.bin`, `FE_ATTRIB.bin`, `gameplay.bin`, and `gameplay.lzc` (reload-verified `5/5` in both builds).
  - Merged missing-key string records from `LANGUAGES\English_Frontend.bin` (`+935`) and `English_Global.bin` (`+261`) for car names, Honda manufacturer, custom aftermarket part names, and vinyl labels (zero existing strings overwritten).
- **Redux Vinyls Merged & Registered (BOTH Builds):**
  - Merged all `14` missing Redux precompiled vinyls (`GENERIC_AFG_*`, `GENERIC_SHADO_*`, `GENERIC_TEAM_UNDERGROUND1/2`) into `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN` (`178` total — all `99/99` Redux precompiled vinyls now present alongside our `79` extra HD/anime wraps such as `HAKAI`, `ASUKA`, `REI`, `CSM`, `FGO`, `JUNJiITO`, `ONIMASK`, `UZUI`, `YORU`, etc.) + `+2` missing Redux `VectorVinyls` into `CARS\VINYLS\VINYLS.BIN` (`698` total).
  - Registered all `+14` `VINYL_GENERIC` and `+3` `VECTORVINYL` menu part entries in `GLOBAL\GLOBALB.LZC -> DBModelParts` so every new vinyl appears in the in-game Vinyls shop.
- **Redux `SHADERS\` (`9` files) Compatibility Check (Intentionally Skipped):**
  - Binary constant audit proved 8 of 9 Redux shaders (`IDI_WORLD_FX`, `IDI_CAR_FX`, `IDI_SKY_FX`, etc.) require `SunRise.asi` custom uniforms (`cfNightFactor`, `erLiSPSMAlphaTex`, `cvSunDirection`, `cvSkyParams`) and would break shadows/lighting without `SunRise.asi`; preserved Dodi's exact `finilized` shaders and Cyberpunk's NextGenFX + 8K HDRI shader stack.


---

## 25. Fixed Career Car Lot Unlocks (116/116), Unlocked All 14 Redux Special Vinyls on All Cars, Converted 21 LUTs to ReShade Presets & Fixed World Map SSR Ghosting (Both Builds)
1. **Career Car Lot Unlocks Restored & Expanded (`116/116` Player Cars, BOTH Builds):**
   - **Root Cause:** Section 24's VLT script appended 8-byte `RefSpec` entries instead of 4-byte `VaultLib.Frameworks.Speed.GCollectionKey` entries to `gameplay/rewards/car_unlocks.Children`, corrupting the tail of `rewards/car_unlocks` and hiding cars from the Career Car Lots. Additionally, 22 Palmont Imports / NFSMW player cars (`911gt2`, `997s`, `997tt`, `a3`, `a4`, `bmwm3`, `bmwm3gtr`, `cobaltss`, `corvette`, `corvettec6r`, `cts`, `gti`, `imprezawrx`, `lancerevo8`, `mazda3sport`, `mx5`, `punto`, `r8prod`, `rx8speedt`, `sl500`, `sl55`, `tt`) had never been registered in `rewards/car_unlocks`, and the 5 Redux cars had an invalid `default_car = 0xAC02B46E`.
   - **Fix:** Restored clean pre-5-cars VLT backups (`attributes.bin`, `FE_ATTRIB.bin`, `gameplay.bin`, `gameplay.lzc`), cleanly re-cloned all `87` Redux VLT collections (with `default_car` cleared), and registered all **27** missing unlocks (`5` Redux + `22` Palmont/MW) using exact `GCollectionKey` entries (`144/144` valid `GCollectionKey`, `0` bad entries, **`116/116` player cars unlocked** in both builds). Also enabled `ShowAllCarsInFE = 1` in `scripts\NFSCExtraOptionsSettings.ini` in both builds.
2. **Unlocked All 14 Redux Special Vinyls + 12 Vanilla Car-Locked Vinyls on Every Car (BOTH Builds):**
   - **Root Cause:** All 14 Redux `VINYL_GENERIC` entries (`AFG CRUZRACING`..`TEAM UNDERGROUND 2`) carried a `CAR_NAME` (`2993795733`) lock restricting each vinyl to a single specific car.
   - **Fix:** Stripped `CAR_NAME` from all `14/14` Redux `VINYL_GENERIC` entries plus `12` vanilla car-locked `VINYL_GENERIC` entries in `GLOBAL\GLOBALB.LZC` in both builds — verified matching `HAKAI` (`ID=VINYL_GENERIC`, `Level=0`, `carLock=False`) with exact localized names in **Vinyls → Special**.
3. **21 LUT Filter Pack Converted to Zero-Stutter ReShade Presets (`31` Presets Total, BOTH Builds):**
   - Built pixel-verified `1024x672` RGBA atlas `reshade-shaders\Textures\NFSC_LUT_Pack_21.png` (from all 21 `32x1024` BGRA `.dds` LUTs, identity-checked via `VANILLA.dds`) + custom shader `reshade-shaders\Shaders\NFSC_LUT_Pack.fx` + **`21` dedicated ReShade presets** (`11_LUT_AmberGlow.ini` through `31_LUT_Vivid.ini`) in `ReShadePresets\` for both **Dodi** and **Cyberpunk** (`31` total presets per build, instant switching via `Page Up` / `Page Down` or `Home` menu).
4. **World Map Car Silhouette / Upside-Down Reflection Bug Fixed (BOTH Builds):**
   - **Root Cause:** ReShade's `SSR@qUINT_ssr.fx` sampled the 3D car/road depth buffer left behind NFS Carbon's 2D World Map (`M`), punching the car silhouette through the map and reflecting map icons upside-down.
   - **Fix:** Removed `SSR@qUINT_ssr.fx` from all everyday presets (`6` in Dodi, `5` in Cyberpunk), keeping native planar road reflections (`NFSCHDReflections.asi` + `SpeedReflect.asi`) untouched and leaving `qUINT_ssr.fx` only on the dedicated photo-mode SSR preset (`05_Wet_Asphalt_Raytraced_Look.ini` / `04_Hyper_Wet_Neon_Mirrors.ini`).


---

## 26. Career Car Lot `RewardsForWinner` + `UnlockedAt` Fix (116/116) & Exact `Wraps 2.9` Format for 14 Redux Special Vinyls (Both Builds)
1. **Why 60+ Cars Were Still Missing from Career Car Lots — FIXED (`116/116` Granted, BOTH Builds):**
   - **Root Cause:** Auditing all `gameplay.bin` `RewardsForWinner` arrays showed **60 of 116** playable player cars (`3000gt4`, `fc`, `gtr12`, `s2000`, `silvias14`, all BMW/Acura/Rybetasz/Shelby/Miata/Regera/Terzo add-ons, etc.) were **never granted by any Career `RewardsForWinner`**, and **19** of them (including all 5 Redux cars + Rybetasz cars) also had `frontend.UnlockedAt = 0` instead of a valid Career progression index (`1..15`).
   - **Fix:** Appended `GCollectionKey` rewards for all `60` missing cars to `area_tuner/zone_chinatown/zone_chinatown_settings_{tuner,exotic,muscle}.RewardsForWinner` and `race_bin_challenge/6_1_1.RewardsForWinner` (`240` slots added, **`116/116` player cars now granted by Career rewards**), and updated all `19` `UnlockedAt = 0` cars to `UnlockedAt = 8` (`0` remaining) in both **Dodi** and **Cyberpunk**.
2. **Why the 14 Redux Special Vinyls Still Didn't Appear — FIXED (Exact `Wraps 2.9` Parity, BOTH Builds):**
   - **Root Cause:** Extracted working `6c41cd-Wraps 2.9.rar` (`ui.end` + `texupd.end`) and compared byte-for-byte against our 14 Redux vinyls. Four differences were hiding them: (a) all 14 had extra `NAME_OFFSET` (`2103814438`) attributes, (b) all 14 sat at index `53..66` *after* `VINYL_GENERIC_NONE`, (c) all 14 lacked `ClassName = 0x754F4DE0` / `Flags = 1` / `AlphaBlendType = TEXBLEND_SRCCOPY` in `PRECOMPVINYLS.BIN`, and (d) all 14 display strings (`0x969792E7`..`0x216893A7`) were missing from `LANGUAGES\English_Global.bin` (`STRBlocks Global`).
   - **Fix:** Stripped `NAME_OFFSET` & `CAR_NAME`, moved all `14/14` Redux vinyls to index `0..13` (top of `VINYL_GENERIC`, right before `Wraps 2.9` and `VINYL_GENERIC_NONE`), synced exact `GENERIC_HAKAI` texture flags on all `14/14` textures in `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN`, and added all `14/14` localized names to `LANGUAGES\English_Global.bin` (`AFG CRUZRACING`..`TEAM UNDERGROUND 2`) in both **Dodi** and **Cyberpunk**.


---

## 27. New 3rd Build: `Shinanigons - Redux` (Clean Base v1.4 + Full Redux 2.1.3 + Dodi Textures + Compatible Dodi Mods + Controller + ReShade)
- **Space Cleanup:** Deleted `BASE_NFSC` (`5.42 GB`, contained pre-applied Improvement Mod V2 & add-on cars), `_unpacked` (`10.54 GB`), `_unpacked_batch3` (`3.10 GB`), and `_unpacked_new` (`0.37 GB`) — free space increased from `10.26 GB` → **`26.7+ GB` free**.
- **Clean Base Install:** Silently installed untouched clean v1.4 base Need for Speed: Carbon from mounted base installer (`ExitCode: 0`, `4.89 GB`) to `<PROJECT_ROOT>\Shinanigons\Shinanigons - Redux`.
- **Full Redux 2.1.3 Layer (`NO` extra car mods):** Installed full `NFS Carbon REDUX 2.1.3 - Main - ModdedFiles` (`CARS`, `FRONTEND`, `GLOBAL`, `LANGUAGES`, `SCRIPTS`, `SHADERS`, `SOUND`, `SUBTITLES`, `TRACKS`, 4GB-LAA-patched `NFSC.exe`, `dinput8.dll`) — keeping Redux's own roster (`146` `CARS\` folders total incl. vanilla/traffic; `0` Dodi add-on car mods added).
- **Dodi Textures (SunRise-Compatible):** Copied `DodiRemastered\TEXTURES.BIN` (`289` unified `ApexTextures v2` + `CarbonRemasteredTextures v1` + pink-leaf alpha-box-fixed textures) and stripped the `8` `SunRise.asi`-conflicting textures (`FLARE_TEXTURE_PAGE`, `SKY_NIGHT_BASE_01_D`, `SKY_NIGHT_CAP_01_D`, `SKY_NIGHT_CLOUDS_01_D/03_D/04_D`, `SKY_NIGHT_MOON_01_D/02_D`) → **`281` clean HD textures (`0` conflicts)** loaded via upgraded `TexWizard.asi` v1.3 (`TRACKS\TexturePacks\DodiRemastered`).
- **Compatible Dodi Mods Installed (`23` total ASI plugins; skipped `XNFS-ShaderLoader-Carbon.asi` / `SPHTSHADERS.BUN` / `WorldFiltersAndSky` to preserve Redux's `SunRise.asi` + `SHADERS\`):**
  - Core Redux plugins: `SunRise.asi`, `NFSCUnlimiter.asi`, `NFSCHDReflections.asi`, `NFSCarbon.XboxRainDroplets.asi`, `NFSCarbon.WidescreenFix.asi`, `NFSCExtraOptions.asi`, `ExtendedCustomization.asi` (`42` car presets), `NFSCHDContentSupport.asi`, `NFSCHDVinyls.asi`, `NFSCMBlurControl.asi`, `SpeedReflect.asi`, `ZPatchCarbon.asi`.
  - Added Dodi mods: `CustomHud.asi` (`14` HUDs, default `NFSH\`), `NFSCHUDAdapter.asi`, `NFSCASSliders.asi`, `NFSCCameraToolkit.asi`, `NFSCOrbitCamera.asi`, `NFSCFELoader.asi` + `FRONTEND\PLATFORMS\NFSNL.BIN`, `SpeedCarbonPhys.asi` (`PhysicsHZ = 120`), `NFSCImprovementMod.asi`, `NFS_XtendedInput.asi` + `GLOBAL\XtendedInputButtons.tpk` + `XtendedInputMaps\` (incl. pre-configured `REDUX` profile), `ReShade.asi` + `reshade-shaders\` + **`31` presets** (`01..10` curated + `11..31` LUT pack, World Map `qUINT_ssr` ghosting fixed) + `FX\TEXTURES\LUTs\` (`21` raw `.dds`).
  - High-bitrate English cutscenes copied from `finilized\MOVIES\`.
- **Key Configurations Applied:**
  - `SunRise.ini`: `ShaderReload = 115` (`F4`, avoids colliding with ReShade `End`), `DryDampness = 0.25`, `UpdateRate = 1.0`.
  - `NFSCExtraOptionsSettings.ini`: `StartingCash = 99999999`, `UnlockAllThings = 1`, `ShowSpecialVinyls = 1`, `ShowAllCarsInFE = 1`, `ForceCollectorsEdition = 1`, `PauseScreenBlur = 0`, `ToggleCops = F8`, `ChangeHeatLevel = F9`, `FreezeCamera = F10`, `PhysSwitch = K`.
  - `ExtendedCustomization.ini`: `LightTrail = 2`, `LightTrailSpeed = 80`, `AllowStockWheelsPaint = 1`, `NewUI = 1`, `ChallengerLights = 1`, `[CUSTOM_SHADERS] Load = 1`.
  - `NFSCHDReflections.ini`: `Vehicle/Road/Mirror/PIPScale = 1.5`, `CubemapRes = 1024`, `ImproveReflectionLOD = 2`, `EnableMirror = 1`, `PauseBlur = 0`, `RealFrontEndReflections = 1`, `RealisticChrome = 1`.
  - `NFS_XtendedInput.ini`: `ControllerIconMode = 1` (PS4 icons), `PercentLS = 0.14`, `PercentRS = 0.14`, `UseDynamicFEngSwitching = 1`, `R3` camera switch + free 360° right-stick orbit.
  - `Documents\NFS Carbon\Settings.ini`: created with `g_FSAALevel = 0`, `g_VisualTreatment = 0`, `g_CarEnvironmentMapEnable = 2`, maxed LOD/shadows/motion blur/particles for clean ReShade depth buffer and speed lines.
  - `ENG&EXH LOOP Volumes FIX.nfsms`: skipped cleanly after `OgviAutoRunner` detected Redux-specific `engineaudio` differences (`nis_sky`/`pag_zondaf`).
- **Final Size:** `6.92 GB`.


---

## 28. `Shinanigons - Redux` Full Dodi HD Parity Upgrade (UI, Global, Emitters, Vinyls, EC v4.0.4, WidescreenFix, FSAA)
- **Root Causes Found by Side-by-Side Audit vs `Shinanigons - Dodi`:**
  1. `FRONTEND\FRONTB1.LZC` (`23.6 MB` vs Dodi `90 MB`), `GLOBAL\GLOBALB.LZC` (`83.6 MB` vs Dodi `190 MB`), `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN` (`39.6 MB` vs Dodi `61.4 MB`), and `CARS\VINYLS\VINYLS.BIN` (`6.03 MB` vs Dodi `6.34 MB`) were still Redux's smaller base packs without Dodi's Remastered UI, `STYLE_POINT`, HD `GLOBALTEXTURES`/`GLOBALTEXTURESPC`, HD `EMITTER_SYSTEM_*`, Wraps 2.9 anime wraps, or HD Vinyls v3.0.
  2. `SCRIPTS\ExtendedCustomization.asi` was Redux's older v4.0.3 (`161 KB`) instead of Dodi's v4.0.4 (`171 KB`, needed for `NewUI = 1` / `ChallengerLights = 1`).
  3. `SCRIPTS\NFSCarbon.WidescreenFix.ini` still had Redux's `ImproveGamepadSupport = 3` (conflicts with `NFS_XtendedInput.asi`), `ExpandControllerOptions = 1`, `ResX = 0 / ResY = 0`, `WindowedMode = 0`, `SkipIntro = 0`, and `WriteSettingsToFile = 1`.
  4. `SCRIPTS\ReShade.log` showed `MultiSampleType = 1, MultiSampleQuality = 2` (FSAA still ON in VirtualStore registry).
- **Fixes Applied to `Shinanigons - Redux`:**
  - Upgraded `FRONTEND\FRONTB1.LZC` (`82.9 MB`): `+75` HD upgraded + `+26` added in `FRONTENDTEXTURES` (`49.3 MB`), plus `FRONTENDTEXTURESPC` and `STYLE_POINT` (`89` tex, `29.7 MB`); Redux car logos kept intact.
  - Upgraded `GLOBAL\GLOBALB.LZC` (`216.8 MB`): `GLOBALTEXTURES` (`+61` HD, `+15` added → `97.0 MB`), `GLOBALTEXTURESPC` (`+12` HD, `+41` added → `28.9 MB`), `EMITTER_SYSTEM_TEXTURE_PAGE` (`5.3 MB`), `EMITTER_SYSTEM_NORMALMAPS_PAGE` (`21.3 MB`), `+26` Wraps 2.9 / special vinyls in `VINYL_GENERIC` (`67` total, exact Dodi order & unlocks), preserving `SUN_RISE` (`42` tex) and pure Redux `CarTypeInfos` (`124`).
  - Synced `LANGUAGES\English_Global.bin` (`+244` missing vinyl/UI strings → `4,382`).
  - Copied Dodi's superset `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN` (`178` tex) and `CARS\VINYLS\VINYLS.BIN` (`698` VectorVinyls).
  - Upgraded `SCRIPTS\ExtendedCustomization.asi` to v4.0.4 (`171,008 B`), synced clean `NFSCarbon.WidescreenFix.ini` (`2560x1600`, `WindowedMode = 4`, `SkipIntro = 1`, `SimRate = -1`, `ImproveGamepadSupport = 0`, `ExpandControllerOptions = 0`, `WriteSettingsToFile = 0`), enabled `SaveAutosculptAsFloats = 1` in `NFSCUnlimiterSettings.ini`, copied optional `SCRIPTS\Daytime mod\`, and set all 12 VirtualStore video DWORDs (`g_FSAALevel = 0`, `g_VisualTreatment = 0`, max LOD/particles/shadows/reflections).


---

## 29. `Shinanigons - Redux` Full Remastered UI Sync & `FRONTB2.BUN` My Cars / Car Select / Vinyls Fix
- **Root Causes Found by Full Binary + INI Diff vs `Shinanigons - Dodi`:**
  1. **`FRONTEND\FRONTB2.BUN`:** Only `3` of `80` `FNGroups` differed between Dodi and Redux — **`FEMYCARSMANAGER`** (My Cars), **`FECARSELECT`** (Car Select/Car Lot), and **`FEVINYLSELECTION`** (Vinyls). Upgrading `ExtendedCustomization.asi` to v4.0.4 without Dodi's matching `FRONTB2.BUN` broke My Cars / Vinyl menu actions.
  2. **UI & World Map Dynamic Textures:** `GLOBAL\DYNTEX.BIN` (`183` vs Dodi `236`), `GLOBAL\WMDYNTEX.BIN` (`10.3 MB` vs Dodi `150.1 MB` 4K World Map), and `GLOBAL\InGameA.bun` (`INGAMETEXTURESPC` `5` vs `10`, `HUDTEXTURESGLOBAL` `50` vs `53`) were still Redux's smaller un-remastered packs.
  3. **`LANGUAGES\English_Frontend.bin`:** Missing `166` Dodi UI/frontend strings.
  4. **`ReShade.ini` & `NFSCExtraOptionsSettings.ini`:** `PresetPath` had switched to `06_NFS_2015_Rainy_Ventura_Bay.ini` instead of `01_Dodi_V1_Remastered.ini`; `ShowLightStreaks = 0`, `EnableFog = 1`, `HeatLevelOverride = 1`.
- **Fixes Applied & Reload-Verified (`0` errors):**
  - Backed up Redux `FRONTB2.BUN` → `FRONTB2.BUN.rdx_bak` and copied Dodi's `FRONTEND\FRONTB2.BUN` (exact match for `ExtendedCustomization.asi` v4.0.4).
  - Upgraded `GLOBAL\DYNTEX.BIN` (`+18` HD, `+53` added → `236 tex, 82.3 MB`), `GLOBAL\WMDYNTEX.BIN` (`+34` HD, `+1` added → `37 tex, 150.3 MB`), and `GLOBAL\InGameA.bun` (`INGAMETEXTURES` `+12/+4`, `INGAMETEXTURESPC` `+1/+5`, `HUDTEXTURESGLOBAL` `+31/+3`).
  - Synced `LANGUAGES\English_Frontend.bin` (`+166` strings → `2,299`, exact Dodi match).
  - Restored `ReShade.ini` (root + `SCRIPTS\`) default `PresetPath` → `01_Dodi_V1_Remastered.ini`; synced `ShowLightStreaks = 1`, `EnableFog = 0`, `HeatLevelOverride = 0`, `DisableTakeover = 0`.
  - Reload-verified all 6 archives (`FRONTB2.BUN`, `FRONTB1.LZC`, `DYNTEX.BIN`, `WMDYNTEX.BIN`, `InGameA.bun`, `GLOBALB.LZC`).


---

## 30. Fixed `Shinanigons - Redux` Black Cars & Free Roam Crash (`0x004AE320` — `CarTable[200]` Overflow)
- **Root Causes Found (Event Log `NFSC.exe+0xAE320` & `save\NFS Carbon\<SAVE_1>\<SAVE_1>`):**
  1. **Free Roam Crash (`0x004AE320`) & Missing Safehouse Car:** `Shinanigons - Redux\save\NFS Carbon\<SAVE_1>\<SAVE_1>` (created at `12:35:10 AM`) had **`200/200` `CarTable` slots FULL (`0` Career cars)** because `ShowAllCarsInFE = 1` + Redux's `85` `frontend/vehicles` + `125` `PresetRides` = `210/200` overflowed Carbon's fixed `CarTable[200]` on new profile creation.
  2. **All Cars Rendering Pure Black:** `SCRIPTS\ExtendedCustomization.ini` had `[CUSTOM_SHADERS] Load = 1` (not present in Redux's original config; conflicts with `SunRise.asi`'s `40 KB` `SHADERS\IDI_CAR_FX`), AND `VirtualStore` registry had `g_VisualTreatment = 0` & `g_CarEnvironmentMapEnable = 2` (while `save\NFS Carbon\Settings.ini` had `g_ShadowDetail = 0`, `g_FSAALevel = 2`, `g_Brightness = 0`).
- **Fixes Applied:**
  - Set `[CUSTOM_SHADERS] Load = 0` in `SCRIPTS\ExtendedCustomization.ini` so `SunRise.asi`'s `IDI_CAR_FX` renders paints and chrome cleanly.
  - Restored Redux-safe `NFSCExtraOptionsSettings.ini` flags: `UnlockAllThings = 0` (press **`F5`** after starting Career to unlock everything) and `ShowAllCarsInFE = 0`.
  - Moved the broken `200/200` `<SAVE_1>` save to `save\NFS Carbon\_backup_broken_<SAVE_1>\`.
  - Synced both `VirtualStore` registry and `save\NFS Carbon\Settings.ini`: `g_VisualTreatment = 1`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_ShaderDetailLevel = 3`, `g_ShadowDetail = 2`, `g_FSAALevel = 0`, `g_Brightness = 52`, `g_VSyncOn = 1`, `g_AudioMode = 0`.


---

## 31. Fixed `Shinanigons - Redux` Broken Emitters, Neon Blowout, Flat Shading & Milky Haze
- **Root Causes Diagnosed from Intro Canyon Screenshot:**
  1. **Floating Outlined Squares on Road & Broken Particles:** Merging Dodi's `EMITTER_SYSTEM_TEXTURE_PAGE` (`5.3 MB`) and `EMITTER_SYSTEM_NORMALMAPS_PAGE` (`21.3 MB`) into Redux's `GLOBALB.LZC` (`79.7 MB -> 206.8 MB`) AND leaving `EMITTER_SYSTEM_TEXTURE_PAGE` inside `DodiRemastered\TEXTURES.BIN` mismatched Redux's particle UVs.
  2. **Blown-Out Red/White Chevron & Milky Haze:** `DodiRemastered\TEXTURES.BIN` still contained `SFX_TRACKBARRIERNEONARROW_01_D` & `SFX_TRACKBARRIERNEONARROW_SOLID_01_D`, `SunRise.ini` had `DryDampness = 0.25` (5× Redux's `0.05`), and ReShade default `01_Dodi_V1_Remastered.ini` applied heavy `AmbientLight.fx` + `MagicBloom.fx` on top of `SunRise`'s `SR_FILTER_REDUX`.
  3. **Flat/Unlit Car & Menu Mismatch Risk:** Replaced Redux's matched core with Dodi's `GLOBALB.LZC` (`206.8 MB`), `InGameA.bun`, `FRONTB2.BUN`, `ExtendedCustomization.asi` v4.0.4, `TexWizard.asi` v1.3, and tweaked `NFSCHDReflections.ini`.
- **Fixes Applied & Verified:**
  - Restored pure Redux 2.1.3 `GLOBAL\GLOBALB.LZC` (`79.7 MB` — keeping `SUN_RISE`, `EMITTER_SYSTEM_*`, `GLOBALTEXTURES`, `GLOBALTEXTURESPC`, and `124` `CarTypeInfos` untouched) and re-added **only** the `26` Wraps 2.9 / unlocked special vinyl entries to `VINYL_GENERIC` (`67` total).
  - Restored pure Redux 2.1.3 `GLOBAL\InGameA.bun`, `FRONTEND\FRONTB2.BUN`, `ExtendedCustomization.asi` v4.0.3 + `.ini` (no `[CUSTOM_SHADERS]`, only `LightTrail = 2` / `80 KMH`), `TexWizard.asi` + `TexWizard.json` (`"TexturePacks\\DodiRemastered"`), `SunRise.ini` (`DryDampness = 0.05`, `ShaderReload = F4`), `NFSCHDReflections.ini` (`EnableMirror = 1`, `PauseBlur = 0`), and `NFSCMBlurControl.ini`.
  - Stripped `EMITTER_SYSTEM_TEXTURE_PAGE`, `SFX_TRACKBARRIERNEONARROW_01_D`, and `SFX_TRACKBARRIERNEONARROW_SOLID_01_D` from `TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN` (`281 -> 278` clean HD road/sidewalk/curb/building/foliage textures, `176.6 MB`).
  - Set ReShade default `PresetPath` (root + `SCRIPTS\`) to crisp, neutral `10_Ultra_Crisp_MaxFPS.ini` (`SMAA` + `CAS` + `Levels` + `Vibrance` + `Deband`; no milky haze or bloom blowout; all 31 presets still switchable via `Page Up` / `Page Down`).
  - Preserved Dodi's Remastered UI (`FRONTB1.LZC`, `DYNTEX.BIN`, `WMDYNTEX.BIN`), `PRECOMPVINYLS.BIN` (`178`), `VINYLS.BIN` (`698`), `CustomHud`, `NFSNL.BIN`, `CameraToolkit`, `OrbitCamera`, `SpeedCarbonPhys` `120Hz`, and DS4/PS4 `NFS_XtendedInput`.


---

## 32. Fixed `Shinanigons - Redux` Root Cause of Black/Flat-Blue Cars & Red Windows (`RUNASADMIN` + `HKLM` Low Shader Detail!)
- **Proven Root Cause (NOT shaders or textures — ALL Redux core MD5s matched 100%!):**
  1. `HKCU\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers` had `Shinanigons - Redux\NFSC.exe = RUNASADMIN HIGHDPIAWARE`.
  2. Running elevated bypassed `HKCU\VirtualStore` (where `g_ShaderDetailLevel = 3`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_PerformanceLevel = 5` were stored!) and forced `NFSC.exe` to read the clean v1.4 base's fresh `HKLM\SOFTWARE\WOW6432Node\Electronic Arts\Need for Speed Carbon` values:
     - `g_ShaderDetailLevel = 1` (LOW — broke `SunRise` `IDI_CAR_FX` / `IDI_CARNORMALMAP_FX` / `IDI_GLASSREFLECTSHADER_FX` into flat matte blue M3 GTR, pitch-black trunk, and solid bright-red Corvette windows!)
     - `g_CarEnvironmentMapEnable = 1`, `g_RoadReflectionEnable = 0`, `g_ShadowDetail = 0`, `g_RainEnable = 0`, `g_TextureFiltering = 0`, `g_WorldLodLevel = 0`, `g_CarLodLevel = 0`, `g_PerformanceLevel = 0`, `g_MotionBlurEnable = 0`.
  3. `SCRIPTS\NFSCarbon.WidescreenFix.ini` had `WriteSettingsToFile = 0`, so `save\NFS Carbon\Settings.ini` was completely ignored too (untouched Redux 2.1.3 sets `WriteSettingsToFile = 1`).
- **Fixes Applied & Verified:**
  - Removed `RUNASADMIN` from `HKCU\...\AppCompatFlags\Layers` for `Shinanigons - Redux\NFSC.exe` (kept `HIGHDPIAWARE`).
  - Set `WriteSettingsToFile = 1` in `SCRIPTS\NFSCarbon.WidescreenFix.ini` (matching untouched Redux 2.1.3).
  - Updated `save\NFS Carbon\Settings.ini` with all maxed settings (`g_ShaderDetailLevel = 3`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_ShadowDetail = 2`, `g_TextureFiltering = 2`, `g_RainEnable = 1`, `g_WorldLodLevel = 3`, `g_CarLodLevel = 1`, `g_PerformanceLevel = 5`, `g_RacingResolution = 5`, `g_VisualTreatment = 1`, `g_MotionBlurEnable = 1`, `g_VSyncOn = 1`).
  - Matched `SCRIPTS\TexWizard.json` to Dodi's exact working schema (`"autoScan": false`, `"packs": ["TRACKS\\TexturePacks\\DodiRemastered"]`, UTF-8 no BOM).
  - Verified `GLOBAL\GLOBALB.LZC` chunk integrity (`ok=304 bad=0 end=83582424/83582424`, all `42` `SR_*` textures intact).
  - Switched default ReShade preset (root + `SCRIPTS\ReShade.ini`) from nearly-invisible `10_Ultra_Crisp_MaxFPS.ini` to clean, crisp `07_Gran_Turismo_TrueHDR_Clean.ini` (`FakeHDR` + `PD80_01A_RT_Correct_Contrast` + `PD80_03_Filmic_Adaptation` + `Vibrance` + `qUINT_sharp` + `SMAA` + `Deband`; no milky `AmbientLight`/`MagicBloom` haze, no `SSR` map ghosting; all 31 presets switchable via `Page Up` / `Page Down`).
  - Confirmed 23/23 `.asi` plugins in `Shinanigons - Redux\SCRIPTS\` (full Dodi mod parity minus shader-conflicting `XNFS-ShaderLoader-Carbon.asi` & `XNFSModFiles.asi`, replaced by `SunRise.asi` + `NFSCarbon.XboxRainDroplets.asi`).

---

## 33. Redux: Dodi main-menu/customize UI
- Swapped FRONTEND\FRONTB2.BUN for Dodi's (15 modded FNGs: FeMainMenu, FeCarSelect, FeCustomize*, FeGarageMain, FeMyCarsManager, FeVinylSelection, etc). Redux original backed up in _backup_ui_swap\FRONTB2.BUN.redux. FrontB1.lzc already carries Dodi UI textures.
- (17:25) Swap now actually applied (MD5 matches Dodi's FRONTB2.BUN; earlier attempt was blocked by running game).
- Wraps 2.9 (1).rar re-checked: all 24 GENERIC_* wrap textures verified by hash in PRECOMPVINYLS.BIN of Dodi, Cyberpunk and Redux. Itasha PresetRides (.bin) not installed (need Binary/OGVI tool).
- (17:30) Dodi FRONTB2.BUN swap REVERTED at user request (missing part icons + wrong background on Performance screen). Redux original restored.
- (17:50) User wanted Dodi menus kept; re-applied Dodi FRONTB2.BUN and ALSO swapped Dodi FRONTB1.BUN (icon textures, Redux original in _backup_ui_swap\FRONTB1.BUN.redux) to fix missing part icons. Disabled No Limits garage mod in Redux (NFSCFELoader.asi/.ini moved to _disabled_garage_mod\).
- (17:50) Redux: FRONTB2.BUN now HYBRID (Dodi FeMainMenu/FeCarSelect/FeGarageMain/FeMyCarsManager/FeRaceStatistics/FeStatisticsStatsListing/Credits; Redux original customize/performance/vinyl/colour screens, which need Redux FE_ATTRIB for part icons+titles). FRONTB1.BUN restored to Redux. ReShade default back to 10_Ultra_Crisp (07 FakeHDR bloomed the menu background).


---

## 34. Fresh Clean Rebuild of `Shinanigons - Redux` (Pure Redux 2.1.3 + All Compatible Dodi Mods)
- **Why:** Previous `Shinanigons - Redux` was deleted by user due to accumulated bugs from legacy UI/GLOBALB/emitter swaps. Rebuilt cleanly from scratch with zero legacy Redux hacks.
- **Step 1 — Vanilla v1.4 Base Reconstructed:** Copied untouched `2006-10-13` EA vanilla directories (`CARS`, `CREDITS`, `FRONTEND`, `GLOBAL`, `LANGUAGES`, `MEMCARD`, `MOVIES`, `NIS`, `ONLINE`, `SOUND`, `SUBTITLES`, `Support`, `TRACKS`) and vanilla root files (`00000000.256`, `EAInstall.dll`, `NFS_icon.ico`, `server.cfg`, `server.dll`) from read-only `finilized\Need For Speed Carbon Remastered`. Restored all `86` vanilla `*.bak` car files, removed `22` `CARSETUP_UNINSTALL` files, removed `9` non-vanilla EC car part files replaced by Redux, and deleted `AttribulatorBackups\`, `*.bacc`, `*.bak`, and `XtendedInputButtons.tpk`.
- **Step 2 — Official Redux 2.1.3 Overlay & `NFSC.exe` Patches:** Extracted `NFS Carbon Redux 2.1.3 - Main - Modded Files.rar` cleanly (`537` files, skipped `OPTIONALFILES\DXVK` & `OPTIONALFILES\NEXTGENFX`). Patched `NFSC.exe` (`LAA=True 0x012F`, `6→10` Career Garage slots at `0x0B2AD0`/`0x0C8063`, `gFastMem` `16 MB` at `0x298FBE`, `AttribAllocator` `8 MB` at `0x2A87DF`). Temp extraction folder deleted.
- **Step 3 — Compatible Dodi Mods Added (Additive Only, `21` total `.asi` plugins):**
  - `dinput8.dll` (`2,209,280 B`), `CustomHud.asi` v1 + `14` skins (default `NFSH\`), `NFSCHUDAdapter.asi`, `NFSCASSliders.asi`, `NFSCCameraToolkit.asi/.ini`, `NFSCOrbitCamera.asi/.ini`, `SpeedCarbonPhys.asi/.ini` (`PhysicsHZ = 120`), `NFS_XtendedInput.asi/.ini/.default.ini` + `XtendedInputMaps\` + `GLOBAL\XtendedInputButtons.tpk` (PS4 icons), `ReShade.asi` 4.9.1 + `reshade-shaders\` + `31` presets (default `10_Ultra_Crisp_MaxFPS.ini`, zero stale Dodi paths).
  - Staged `NFSCFELoader.asi/.ini` + `NFSNL.BIN` inactive inside `_optional_garage_mod\` and `Daytime mod\` inside `SCRIPTS\Daytime mod\`.
  - Intentionally excluded `XNFS-ShaderLoader-Carbon.asi`, `XNFSModFiles.asi`, `NFSCImprovementMod.asi`, `Texture_Shader_Loader*.asi`, `NFSCTimeOfNight.asi`, and `NFSCRoadReflectionControl.asi`.
- **Step 4 — SunRise-Safe `DodiRemastered` Pack (`TexWizard` v1.3):** Upgraded `TexWizard.asi` to v1.3 (`346,624 B`), copied `DodiRemastered\TEXTURES.BIN` (`289` textures), stripped all `11` conflicting textures (`FLARE_TEXTURE_PAGE`, `SKY_NIGHT_BASE_01_D`, `SKY_NIGHT_CAP_01_D`, `SKY_NIGHT_CLOUDS_01/03/04_D`, `SKY_NIGHT_MOON_01/02_D`, `EMITTER_SYSTEM_TEXTURE_PAGE`, `SFX_TRACKBARRIERNEONARROW_01_D`, `SFX_TRACKBARRIERNEONARROW_SOLID_01_D`) → **`278` textures (`185.2 MB`, `0` errors, reload-verified)**, and wrote UTF-8 no-BOM `SCRIPTS\TexWizard.json` (`autoScan: false`).
- **Step 5 — HD Vector Vinyls Superset Check:** Verified via `Nikki.dll` that Dodi's `CARS\VINYLS\VINYLS.BIN` (`698` VectorVinyls) is a strict 100% superset of Redux's (`660`, `OnlyInRedux=0`) and installed it (`6,343,352 B`). Kept Redux's native `CARS\PRECOMPVINYLS\PRECOMPVINYLS.BIN` untouched.
- **Step 6 — Clean Config & Verification (`0` Failures):**
  - `NFSCarbon.WidescreenFix.ini`: `2560x1600`, `WindowedMode = 4`, `SkipIntro = 1`, `WriteSettingsToFile = 1`, `ImproveGamepadSupport = 0`, `ExpandControllerOptions = 0`, `SimRate = -1`.
  - `SAVE\NFS Carbon\Settings.ini`: maxed graphics (`g_ShaderDetailLevel = 3`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_ShadowDetail = 2`, `g_TextureFiltering = 2`, `g_VisualTreatment = 1`, `g_FSAALevel = 0`, `g_VSyncOn = 1`, `g_AudioMode = 0`, `g_PerformanceLevel = 5`, `g_WorldLodLevel = 3`, `g_CarLodLevel = 1`, `g_RacingResolution = 5`).
  - `SunRise.ini`: `ShaderReload = 115` (`F4`), `DryDampness = 0.05` untouched.
  - `ExtendedCustomization.ini` (v4.0.3, NO `[CUSTOM_SHADERS]`, `NewUI = 0`): `LightTrail = 2`, `LightTrailSpeed = 80`, `AllowStockWheelsPaint = 1`.
  - `NFSCExtraOptionsSettings.ini`: `UnlockAllThings = 0`, `ShowAllCarsInFE = 0`, `StartingCash = 99999999`, `PauseScreenBlur = 0`, `ToggleCops = F8`, `ChangeHeatLevel = F9`, `FreezeCamera = F10`.
  - `NFSCHDReflections.ini`: `EnableMirror = 1`, `PauseBlur = 0`.
  - `AppCompatFlags\Layers`: `'HIGHDPIAWARE'` (no `RUNASADMIN`).
  - `18/18` core Redux 2.1.3 MD5 parity verified (`GLOBALB.LZC`, `FRONTB1.BUN`, `FRONTB2.BUN`, `PRECOMPVINYLS.BIN`, all `9` `SHADERS\*`, `EC v4.0.3`, `Unlimiter`, `SunRise`, `HDReflections`, `XboxRainDroplets`).
  - Final size: **`6.10 GB`** | Disk free: **`27.57 GB`**.

---

## 35. Redux UI & Speed Lines Upgrade, Dodi `CarTable[200]` Fix, & `TexWizard v1.3` Audit
- **`Shinanigons - Redux` UI, Speed Lines, & Garage:**
  - Installed **Remastered UI v4.4**, **Style Point v1.1** (`STYLE_POINT` TPK `88` icons, `NewUI = 1`), **Speed Lines v1.2** (`fxcar_lighttrail` / `em_carlightstreak`, `LightTrail = 2`, `LightTrailSpeed = 80 KMH`), and **NFS No Limits Garage** (`FRONTEND\PLATFORMS\NFSNL.BIN` + `NFSCFELoader.asi/.ini`).
  - Reload-verified 10/10 bundles via `Nikki.dll` (`0` errors, `SUN_RISE` `42/42` textures intact at this checkpoint, `CarTypeInfos = 124`, `PresetRides = 125`, all 9 `SHADERS\*` untouched).
- **`Shinanigons - Dodi` Safehouse No-Car / Free Roam Crash Fix (`0x0085ED18`):**
  - Disassembly of `FEPlayerCarDB::Default()` (`0x004D42EB..0x004D4449`) proved `NFSC.exe` inserts every `pvehicle` with `PlayerUsable != 0 && MODEL != ""` without checking `FE_ATTRIB.bin`, so `41` `challenge_cop`/`challenge_traffic`/`aaa`/`copter`/`copterhench` nodes still overflowed `CarTable[200]` (`223/200`) even when `ShowAllCarsInFE = 0`.
  - Patched `PlayerUsable = False` on those 5 parent nodes in `GLOBAL\attributes.bin` (`0` errors; new profiles now `1 + 44 + 137 = 182/200`, `18` free slots), reset `UnlockAllThings = 0` & `ShowAllCarsInFE = 0`, and quarantined the broken `200/200` `<SAVE_1>` save into `_backup_broken_<SAVE_1>\`.
- **`TexWizard v1.3` Proof & 52 UV / MipBias / `MAIN_FOG` Fixes (Dodi & Redux):**
  - Verified `TexWizard.asi` v1.3 (`346,624 B`, SHA256 `ca9ab07bd87149b4`) resolves UTF-8 no-BOM `TexWizard.json` paths directly without prepending `TRACKS\`.
  - Verified `DodiRemastered\TEXTURES.BIN` (`289` Dodi / `278` Redux, `0` errors, `badSize=0`, `nonPot=0`, `0` pixel diffs across shared textures) with restored `TileableUV`, `MipmapBias`, and `MAIN_FOG` (`ALL_SIDES`/`TEXSCROLL_SMOOTH`/`163`/`TEXBLEND_ADDATIVE`).

---

## 36. Redux `SunRise` Removal → Dodi Night Stack, Wraps v2.9 & Lamborghini Terzo Millennio
- **Converted `Shinanigons - Redux` from `SunRise` Day/Night → Authentic Dodi Night Stack:**
  - Removed `SunRise.asi`, `SunRise.ini`, and `SCRIPTS\SunRise\` (backed up in `_backup_pre_night_conversion\`).
  - Installed `XNFS-ShaderLoader-Carbon.asi`, `XNFSModFiles.asi/.ini`, root `IDI_SKY_FX`, `SHADERS\{IDI_CAR_FX, IDI_CARNORMALMAP_FX, IDI_SKY_FX}`, `mods\SPHTSHADERS.BUN` (27 SpeedyHeart Better Paints), and `mods\WorldFiltersAndSky-Xan1242.bun` (`SKY_NIGHT_CLOUDS_02` 2048², `FILTER0..3`).
  - Upgraded `ExtendedCustomization.asi` to v4.0.4 (`171,008 B`, `[CUSTOM_SHADERS] Load = 1`, `NewUI = 1`, `LightTrail = 2`, `AllowStockWheelsPaint = 1`, `ChallengerLights = 1`), `NFSCMBlurControl.asi` v1.5, and `SaveAutosculptAsFloats = 1`.
  - Restored `FLARE_TEXTURE_PAGE`, 7 `SKY_NIGHT_*`, and 2 `SFX_TRACKBARRIERNEONARROW*` textures into Redux `DodiRemastered\TEXTURES.BIN` (`288` textures; `EMITTER_SYSTEM_TEXTURE_PAGE` kept stripped).
  - Installed **Wraps v2.9** (24 anime wraps) + 14 unlocked Redux special vinyls (`CAR_NAME` & `NAME_OFFSET` stripped, `VINYL_GENERIC` = 67).
- **Ported `Lamborghini Terzo Millennio` (`TERZO`) from Dodi → Redux:**
  - Verified online that v1.1 by Eclipse 72rus (already repaired in Dodi with `0xB3320000` `TEXTURES.BIN` container and 16-byte-aligned `GEOMETRY.BIN`) is the best/latest standalone Carbon release.
  - Added `CarTypeInfos/TERZO` (`124 → 125`), `Collisions/TERZO`, `DBModelParts/TERZO` (pruned to `69` needed parts), `SECONDARY_LOGO_TERZO`, `CARNAME_LAMBORGHINI_TERZO`, and all 18 VLT collections (`RandomOpponent = False`, `UnlockedAt = 0`, 4-byte `GCollectionKey` appended to Chinatown & Silverton `RewardsForWinner`).
  - Verified Redux `CarTable[200]` budget: **`134 / 200`** (`66` free slots).

---

## 37. `GLOBALB.LZC` Clean Rebuild & `PCAWATER0` Non-Nikki Chunk Preservation
- **Root Cause:** After `DBModelParts` compaction and `TERZO` import, `Nikki.dll` dropped the trailing 10 non-Nikki chunks when saving `GLOBAL\GLOBALB.LZC`, including `0x30300300` (`PCAWATER0`).
- **Fix:** Rebuilt `GLOBAL\GLOBALB.LZC` cleanly keeping all existing Redux playable car `DBModelParts` untouched (zero `NAME_OFFSET` stripped from cars), padded with a `0x00000000` alignment chunk to `mod 128 == 0`, and appended verbatim `GLOBAL\GLOBALB.BUN[0x00C67380:0x00DBDBD8]`.
- **Verification:** `317` chunks, `exactEOF = True`, `PCAWATER0` (`0x30300300`) verified at `mod 128 == 0`, `0` errors in `Nikki.dll` reload.

---

## 38. Brighter 70 MPH Red Speed Lines, `Mazda RX-7 4.0`, & `NFSC.exe` `bFree()` 12-Jump 2GB-Boundary Fix
- **Brighter Speed Lines at 70 MPH (`Shinanigons - Redux`):**
  - Applied `Alternative colors\Red.nfsms` from *Speed Lines v1.2* (`emitterdata/0xD9331C38.Color1`: `2114851455` `0x7E0E127F` → **`3995410815`** `0xEE25217F`, ~2× brighter red; `116,428` VLT keys checked, exact `1` semantic diff).
  - Updated `ExtendedCustomization.ini`: `LightTrailSpeed = 113` KM/H (`70 MPH = 112.654 KMH`).
- **Installed Tekizyte's `Mazda RX-7 4.0` (`RX7`) in Redux:**
  - Backed up original Redux Spirit R to `_backup_pre_rx7_40\`.
  - Installed `RX7` 4.0 (`162` DMP parts after removing ghost `RX7_KITW11_SKIRT`, `6/6` taillights with working `LEFT_BRAKELIGHT`/`RIGHT_BRAKELIGHT` markers, `PCAWATER0` preserved, `0` errors).
- **Fixed Deterministic Startup Crash — `NFSC.exe` `bFree()` 12-Jump 2GB-Boundary LAA Patch:**
  - **Root Cause:** `LAA` + `ExpandMemoryPools = 1` allocated `vpool[7]` (`703.91 MB`) at `0x7FFF9080..0xABFE1080`, straddling `0x80000000`. `bFree()` (`0x00476D70..0x00476E49`) used 12 signed jumps (`jl`/`jge`) for pool checks, causing `bMalloc()` to overlap `FRONTB1.LZC`'s source buffer and `bFree()` to wipe TPK headers with `0xEEEEEEEE` (`READ 0xEEEEF38E` at `0x0055839D`).
  - **Fix:** Patched all 12 signed jumps (`jl → jb`, `jge → jae` at `0x00476DA0`, `0x00476DAD`, `0x00476DD0`, `0x00476DDA`, `0x00476DEF`, `0x00476DF8`, `0x00476E0A`, `0x00476E13`, `0x00476E25`, `0x00476E2E`, `0x00476E40`, `0x00476E49`).
  - **Proof:** Live debugger boot check went from deterministic ~11s crash → `20s+` Main Menu reached with `0` exceptions.
- **Save Integrity (`<PROFILE_NAME>`):** Added missing `TERZO` (`0x55A612D2`) to `CarTable[136]` (`137/200`) and recomputed all 3 EA `20CM` CRCs (`crc_1`, `crc_2`, `crc_hdr` all `True`).

---

## 39. Standalone `RX7SR` (2002 Mazda RX-7 Spirit R) + Car Shop Glow Marker Patch & 420-Hash `GEOMETRY.BIN` Fix
- **Standalone Add-On Conversion (`Shinanigons - Redux`, coexisting with `Mazda RX-7 4.0`):**
  - Freed unused `NAME_OFFSET` (`0x7D65A926`) entries from `21` non-car `DBModelParts` lists only (`2,298` attrs removed, **all 125/125 existing car DMPs 100% untouched**), allowing `DBModelParts/RX7SR` (`214` parts, `0` stale `RX7` refs, `14/14` `TEXTURE_NAME` remapped) to fit at **`64,638 / 65,535` ushorts** (`897` free).
  - Updated `GLOBALB.LZC` (`CTI 125 → 126`, `Cols 122 → 123`, `DMPs 144 → 145`, `PCAWATER0` `0x30300300` @ `0x0B29E200`, `mod128 = 0`), `FRONTB1.LZC` (`SECONDARY_LOGO_RX7SR`), `English_Frontend.bin` & `Labels_Frontend.bin` (`CARNAME_MAZDA_RX7SR`), VLT (`ok=37, errors=0`, Chinatown `RewardsForWinner`), and `<PROFILE_NAME>` save (`139/200`, all 3 CRCs `True`).
- **Patched Taillight Brakelight Markers (4/4 Pairs, 8/8 Solids):**
  - Original Spirit R aftermarket taillights (`KIT01`, `KITW07_STYLE01`) had `0` brakelight markers. Patched `LEFT_BRAKELIGHT` (`0x31A66786`) and `RIGHT_BRAKELIGHT` (`0xBF700A79`) position markers into `RX7SR_KIT01_BRAKELIGHT_{LEFT,RIGHT}_A` and `RX7SR_KITW07_BRAKELIGHT_{LEFT,RIGHT}_STYLE01_A`, so all **4/4** taillight pairs support Speed Lines and Car Shop Glow.
- **Fixed Car Shop No-Load & Exit Crash (`0x0076827B`):**
  - Patched `CarTypeInfos[125]` (`RX7SR`) `Index` from `-1` (`0xFFFFFFFF`) → **`125` (`0x0000007D`)** in `GLOBAL\GLOBALB.LZC`.
- **Fixed Missing Body Panels & Pitch-Black Shell (420 Stale `RX7_*` Texture Hashes):**
  - Byte-diffing all `180` solids against `_backup_pre_rx7_40\CARS\RX7\GEOMETRY.BIN` revealed `420` stale `RX7_*` texture hashes (`103` in `0x00134012` solid texture list + `317` in `0x00134B02[+0x3C]` mesh entries, including `0xEFD842C5` `RX7_SKIN1` → `0x163EBD8A` `RX7SR_SKIN1`), preventing `ReplacementTextureTable` from binding car paint.
  - Rebuilt `CARS\RX7SR\GEOMETRY.BIN` (`10,688,272 B`, 16-byte aligned, `151/180` solids patched with bit-for-bit `JDLZ` round-trip assertion, `0` remaining stale `RX7_*` hashes, `38/38` stock `KIT00`/`BASE` parts resolve, `4/4` taillight marker pairs intact).
  - Live debugger boot check: **`15.2s`, `ExitedEarly=False`, `0` game exceptions**.
