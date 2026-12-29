# Mod & Car Manifest

Complete inventory of plugins, core visual/UI mods, and vehicle rosters across the three Project Shinanigons builds.

---

## 1. ASI Plugin Matrix

| Plugin (`.asi`) | Dodi | Cyberpunk | Redux | Role |
| :--- | :---: | :---: | :---: | :--- |
| `CustomHud.asi` (v1, `NFSH` skin) | ✅ | ✅ | ✅ | Authentic NFS Heat-style speedometer & HUD |
| `ExtendedCustomization.asi` (v4.0.4) | ✅ | ✅ | ✅ | Modular parts, Speed Lines (`LightTrail`), custom shaders, Car Shop Glow |
| `NFSCASSliders.asi` | ✅ | ✅ | ✅ | Infinite Autosculpt Sliders |
| `NFSCCameraToolkit.asi` (v1.1) | ✅ | ✅ | ✅ | Expanded camera adjustments |
| `NFSCExtraOptions.asi` (v3.0.1.1338) | ✅ | ✅ | ✅ | Hotkeys, `CrashFix`, `ShowSpecialVinyls`, `StartingCash`, `PauseScreenBlur=0` |
| `NFSCFELoader.asi` | ✅ | ✅ | ✅ | Custom frontend garage (`FRONTEND\PLATFORMS\NFSNL.BIN`) |
| `NFSCHDContentSupport.asi` | ✅ | ✅ | ✅ | HD texture/UI support (Remastered UI v4.4) |
| `NFSCHDReflections.asi` | ✅ | ✅ | ✅ | High-res planar road/vehicle/mirror/cubemap reflections & flare fixes |
| `NFSCHDVinyls.asi` (v3.0) | ✅ | ✅ | ✅ | 2048px HD raster & vector vinyl support |
| `NFSCHUDAdapter.asi` | ✅ | ✅ | ✅ | HUD layout adapter |
| `NFSCImprovementMod.asi` | ✅ | ✅ | — | Improvement Mod V2 runtime plugin |
| `NFSCMBlurControl.asi` (v1.5) | ✅ | ✅ | ✅ | Motion blur tuning |
| `NFSCOrbitCamera.asi` (v1.1.1) | ✅ | ✅ | ✅ | Free 360° right-stick orbit camera |
| `NFSCRoadReflectionControl.asi` | — | ✅ | — | Wet street dampness (`DryDampness = 0.85`, NextGenFX v3.0) |
| `NFSCUnlimiter.asi` (v4.0.0.402) | ✅ | ✅ | ✅ | Add-on car limits, `UnlimitedPresetCars`, `RimPaintFix`, `ExpandMemoryPools` |
| `NFSCarbon.WidescreenFix.asi` | ✅ | ✅ | ✅ | `2560×1600` borderless (`WindowedMode=4`), `SkipIntro=1`, `SimRate=-1`, `save\` isolation |
| `NFSCarbon.XboxRainDroplets.asi` | — | ✅ | ✅ | Screen rain droplets |
| `NFS_XtendedInput.asi` | ✅ | ✅ | ✅ | DualShock 4 / XInput mapping with PS4 icons |
| `ReShade.asi` (v4.9.1) | ✅ | ✅ | ✅ | Chain-loaded ReShade (`reshade-shaders\` + 31 presets) |
| `SpeedCarbonPhys.asi` | ✅ | ✅ | ✅ | `PhysicsHZ = 120` physics tick rate patch |
| `SpeedReflect.asi` | ✅ | ✅ | ✅ | Planar road reflection support |
| `TexWizard.asi` (v1.3) | ✅ | ✅ | ✅ | Native `.BIN` world texture pack loader (`autoScan: false`) |
| `Texture_Shader_Loader_Carbon.asi` | — | ✅ | — | NextGenFX v3.0 shader/preset loader (`Insert` menu) |
| `XNFS-ShaderLoader-Carbon.asi` | ✅ | — | ✅ | Dodi authentic night shader loader (`IDI_SKY_FX`, `IDI_CAR_FX`) |
| `XNFSModFiles.asi` | ✅ | — | ✅ | Loads `mods\SPHTSHADERS.BUN` & `WorldFiltersAndSky-Xan1242.bun` |
| `ZPatchCarbon.asi` | ✅ | ✅ | ✅ | Stability & quality-of-life engine fixes |
| **Total ASI Plugins** | **23** | **24** | **23** | |

---

## 2. Visual, UI & Audio Stacks

### Common Foundation (All 3 Builds)
- **Remastered UI v4.4** & **Style Point v1.1** (`STYLE_POINT` TPK icons + `NewUI = 1`).
- **Speed Lines v1.2** (`fxcar_lighttrail` / `em_carlightstreak`; **Redux** upgraded to bright red `Color1 = 0xEE25217F` at **70 MPH / `113 KMH`**).
- **HD Vinyls v3.0** (`2048` vector & raster) + **Anime Wraps v2.9** (24 wraps) + **14 unlocked Redux Special Vinyls** (`AFG CRUZRACING`..`TEAM UNDERGROUND 2`, `CAR_NAME` & `NAME_OFFSET` locks stripped).
- **NFS No Limits Garage** (`FRONTEND\PLATFORMS\NFSNL.BIN`).
- **High-Bitrate English Cutscenes** (`58` `.vp6` files + NTFS hard links `*_english_ntsc.vp6` → `*_english_pal.vp6`).
- **ReShade 4.9.1 + Custom 21-LUT Pack** (`31` presets per build; `qUINT_ssr` removed from everyday presets to eliminate World Map ghosting).

### Build-Specific Stacks
- **Dodi:** `XNFS-ShaderLoader-Carbon` + `IDI_SKY_FX` + `SKY_NIGHT_CLOUDS_02` (`2048²`) + `FILTER0..3` + 27 SpeedyHeart Better Paints (`SPHTSHADERS.BUN`) + `TexWizard v1.3` `DodiRemastered` (`289` unified `CarbonRemasteredTextures v1` + `ApexTextures v2` textures with restored UV tiling, mip bias, and pink-leaf alpha cleanup).
- **Cyberpunk:** **Cyberdized Projekt v2.5** (8 hologram models, 32 hash rules, custom flares, custom soundtrack `CB_MUS_0.mus`) + **8K HDRI Skyboxes v2.0** + **NextGenFX v3.0** + `TexWizard v1.3` `CyberpunkRoads` (`266` HD road/building textures, Dodi flares/sky stripped).
- **Redux:** **Redux 2.1.3 core** with `SunRise` replaced by Dodi's authentic night stack (`XNFS-ShaderLoader-Carbon`, `IDI_SKY_FX`, `SKY_NIGHT_CLOUDS_02`, `FILTER0..3`, 27 Better Paints) + `TexWizard v1.3` `DodiRemastered` (`278` clean HD textures; `11` emitter/sky/flare/chevron conflicts stripped).

---

## 3. Car Roster Comparison (`CARS\` Directories)

- **Dodi:** `209` `CARS\` folders (**137 playable** in `CarTable[200]`, `182/200` total used on new profile).
- **Cyberpunk:** `209` `CARS\` folders (100% identical car roster to Dodi).
- **Redux:** `148` `CARS\` folders (`139` shared with Dodi/Cyberpunk + `9` Redux-only).

### Common Core (`139` `CARS\` folders)
All vanilla *Need for Speed: Carbon* vehicles, traffic, cop cars, bonus cars, plus shared highlights:
- `TERZO` — **2018 Lamborghini Terzo Millennio Concept v1.1** (standalone add-on, 16-byte aligned `GEOMETRY.BIN`, proper `0xB3320000` `TEXTURES.BIN`, pruned ghost Gallardo parts, `RandomOpponent = False`).
- `RX7` — **Tekizyte's Mazda RX-7 4.0** (updated by Archie; 162–163 DMP parts, `KIT00..KIT08`, `KITW01..KITW11`, 6/6 working taillight markers; ghost `RX7_KITW11_SKIRT` removed).
- `3000GT4`, `FC`, `GTR12`, `S2000`, `SILVIAS14` — 5 standalone cars ported from Redux 2.1.3 into Dodi & Cyberpunk.

### Dodi & Cyberpunk-Only (`70` `CARS\` folders: `62` playable/bonus + `8` traffic/cop/debug)

**Playable / Bonus / Add-On (`62`):**
`128I`, `135I`, `2000GTR`, `2002TURBO`, `200SX`, `335E92`, `850CSI`, `911GT2`, `911RSR`, `AGERA`, `BMWM3`, `BMWM3CSL`, `BMWM3E30`, `BMWM3E36`, `BMWM3E92`, `BMWM3GTR`, `BMWM3GTS`, `BMWM5`, `BMWM5E34`, `BMWM5E60`, `BMWM5F10`, `BMWM6`, `BMWM6F13`, `CORVETTE`, `CORVETTEC6R`, `GTIMK1`, `HP2010CCXR`, `IMPREZAWRX`, `INTEGRATYPER`, `J2JUDGE`, `LANCEREVO8`, `M3GTR12`, `M635CSI`, `MX5MIATA`, `NSX17`, `PC15PROCAR`, `R8LMS`, `R8PROD`, `REGERA`, `RLASPEC`, `RR3787`, `RR3COUNTACH`, `RR3F1GTR`, `RX7RZ`, `RX8SPEEDT`, `S1FXX`, `S2UREVENTON`, `S2URTR`, `SHELBY500`, `SL500`, `SL55`, `TDF288`, `TSX`, `VANTAGE`, `VEYRON`, `X5`, `X6M`, `Z4`, `Z8`, `COPGHOSTB`, `COPMIDSIZEB`, `COPSPORTB`

**Non-Playable / Traffic / Heli (`8`):**
`AAA`, `COPHELIHENCH`, `COPMIDSIZENIS`, `TRAFPIZZA`, `TRAFPRIS`, `TRAFPROSUVA`, `TRAFTAXI02`, `TRAILERFLT`

*Notable custom ports in Dodi & Cyberpunk:*
- **Koenigsegg Regera (`REGERA`)**: Standalone port with `R8_* → REGERA_*` mesh/texture rename, proper `0xB3320000` TPK container, JDLZ `n % 8 == 0` fix, and custom `256×64` `SECONDARY_LOGO_REGERA` badge.
- **Mazda RX-7 RZ Rocketbunny (`RX7RZ`)**: Rebuilt 166-part `DBModelParts` matching its 709-solid `GEOMETRY.BIN` (`KIT00..KIT03` + `KITW01..KITW05`).
- **Rybetasz's 10-Car Pack**: `2000GTR`, `200SX`, `911RSR`, `BMWM3CSL`, `BMWM6`, `CONSS10`, `GTIMK1`, `R8LMS`, `VANTAGE`, `VEYRON`.
- **EAC 14 Add-On Cars + Zonda F Update**: `VEYRON` (dup skipped/kept), `RR3787`, `TDF288`, `RR3COUNTACH`, `R33`, `S2URTR`, `S1FXX`, `RR3F1GTR`, `DIABLO`, `HP2010CCXR`, `S2UREVENTON`, `PC15PROCAR`, `J2JUDGE`, `F40N`.
- **BMW Pack (19) + Acura Pack (5) + `M3GTR12` + `SHELBY500` + `MX5MIATA` + `SKYLINER32`**.

### Redux-Only (`9` `CARS\` folders)
- `240ZG71` — Datsun 240ZG '71
- `360M` — Ferrari 360 Modena
- `997GT2` — Porsche 911 GT2 (997)
- `BMW135I08` — 2008 BMW 135i
- `FIREBIRD` — Pontiac Firebird
- `SCIROCCO` — Volkswagen Scirocco
- `SOLSTICE09` — 2009 Pontiac Solstice
- `TIBURON` — Hyundai Tiburon
- **`RX7SR` — Standalone 2002 Mazda RX-7 Spirit R** *(coexists with `RX7` Mazda RX-7 4.0!)*:
  - `CarTypeInfos[125].Index == 125` (fixed from `-1` exit crash at `0x0076827B`).
  - `214` `DBModelParts` (`0` stale `RX7` refs), `14/14` `TEXTURE_NAME` hashes remapped.
  - **All 4/4 taillight pairs patched** with `LEFT_BRAKELIGHT`/`RIGHT_BRAKELIGHT` Car Shop Glow / Speed Lines markers (`KIT00`, `KIT01`, `KITW07`, `KITW07_STYLE01`).
  - **420 stale `RX7_*` texture hashes fixed** in `CARS\RX7SR\GEOMETRY.BIN` (`103` in `0x00134012` + `317` in `0x00134B02[+0x3C]`, incl. `RX7_SKIN1 → RX7SR_SKIN1`) with bit-for-bit JDLZ round-trip verification.
