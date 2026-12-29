<div align="center">

<img src="assets/banner.jpg" alt="Project Shinanigons — NFS Carbon 3-Build Modpack & Toolkit" width="100%" />

<br />

# PROJECT SHINANIGONS

**A documented three-build *Need for Speed: Carbon* (PC v1.4) modding architecture, headless automation toolkit, 62-preset ReShade suite, custom 21-LUT shader pack, and verified binary patch reference.**

<p>
  <img src="https://img.shields.io/badge/NFS%20Carbon-v1.4%20PC-00e5ff?style=for-the-badge&labelColor=0d1117" alt="NFS Carbon v1.4" />
  <img src="https://img.shields.io/badge/Builds-3%20Curated%20Stacks-ff2a85?style=for-the-badge&labelColor=0d1117" alt="3 Builds" />
  <img src="https://img.shields.io/badge/Playable%20Cars-137%2B-00e5ff?style=for-the-badge&labelColor=0d1117" alt="137+ Playable Cars" />
  <img src="https://img.shields.io/badge/ReShade%20Presets-62-ff2a85?style=for-the-badge&labelColor=0d1117" alt="62 ReShade Presets" />
  <img src="https://img.shields.io/badge/Custom%20LUTs-21-00e5ff?style=for-the-badge&labelColor=0d1117" alt="21 Custom LUTs" />
  <img src="https://img.shields.io/badge/License-MIT-ff2a85?style=for-the-badge&labelColor=0d1117" alt="MIT License" />
</p>

<p>
  <a href="#gallery"><strong>📸 Gallery</strong></a> ·
  <a href="#the-3-builds"><strong>🏎️ The 3 Builds</strong></a> ·
  <a href="#engine-fixes"><strong>🛠️ Engine Fixes</strong></a> ·
  <a href="#reshade-luts"><strong>🎨 ReShade &amp; LUTs</strong></a> ·
  <a href="#quick-start"><strong>🚀 Quick Start</strong></a> ·
  <a href="#documentation"><strong>📚 Docs</strong></a>
</p>

</div>

> [!NOTE]
> **Legal & Copyright Disclaimer:** This repository contains **zero** copyrighted Electronic Arts game files, executables, DLLs, ASIs, savegames, or third-party mod archives. It ships only original automation tooling, sanitized configs, ReShade presets, documentation, and our custom `NFSC_LUT_Pack.fx` + `NFSC_LUT_Pack_21.png` atlas. A legal copy of *Need for Speed: Carbon* (PC) and third-party community mods from their respective authors are required to reproduce these builds.

---

<a id="gallery"></a>

## 📸 Gallery

All screenshots are captured directly in-game at `2560×1600` (borderless fullscreen, resized for web) with zero post-editing.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/01_night_streets_rx7.jpg" alt="Cyan Mazda RX-7 cruising wet Palmont City streets at night" width="100%" /><br />
      <strong>Stormy Palmont Night · Wet HD Roads &amp; NFSH HUD</strong><br />
      <sub>Cyan RX-7 with neon underglow, ReShade grading, SKY_NIGHT_CLOUDS_02, and TexWizard HD asphalt</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/02_style_point_garage.jpg" alt="Audi R8 inside the NFS No Limits garage with Style Point magenta UI" width="100%" /><br />
      <strong>Style Point v1.1 UI · NFS No Limits Garage</strong><br />
      <sub>Darius's Audi R8 rendered in <code>NFSNL.BIN</code> with magenta Style Point menu &amp; PlayStation glyphs</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/03_custom_rx7_hakai.jpg" alt="Widebody Mazda RX-7 with HAKAI livery and orange underglow" width="100%" /><br />
      <strong>Extended Customization v4.0.4 · HAKAI RX-7 Build</strong><br />
      <sub>Widebody aero, pop-up headlights, deep-dish rims, Brembo calipers, HD vinyls, and neon underglow</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/04_terzo_millennio_showroom.jpg" alt="Lamborghini Terzo Millennio rear view in Car Select showroom" width="100%" /><br />
      <strong>137-Car Roster · Lamborghini Terzo Millennio</strong><br />
      <sub>Standalone add-on hypercar with custom light blades integrated cleanly across all three builds</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/05_pursuit_highway_rx8.jpg" alt="Red Mazda RX-8 in an active Heat 3 police pursuit on the coastal highway" width="100%" /><br />
      <strong>Active Heat 3 Pursuit · Coastal Highway Night Run</strong><br />
      <sub>Wet highway reflections, cop cruiser trailing in the mirror, NFSH speedometer, and stormy twilight sky</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/06_performance_garage_gtr.jpg" alt="White Nissan GT-R R35 inside the Castrol SYNTEC Performance Garage" width="100%" /><br />
      <strong>Performance Tuning · Castrol SYNTEC Safehouse</strong><br />
      <sub>White Nissan GT-R R35 with crisp upgraded garage textures and streamlined tuning UI</sub>
    </td>
  </tr>
</table>

---

## 🧩 Architecture

All three builds share one hardened `NFSC.exe` v1.4 engine foundation before branching into distinct shader, texture, UI, and car-roster stacks:

```mermaid
flowchart LR
    subgraph Core["NFS Carbon v1.4 Core"]
        direction TB
        C1["LAA 0x012F · bFree 2GB Fix"]
        C2["16 MB gFastMem · 8 MB AttribAlloc"]
        C3["10-Slot Garage · 2560x1600 Borderless"]
    end

    subgraph Dodi["Dodi Build · 137 Playable Cars"]
        direction TB
        D1["XNFS + IDI_SKY_FX + Better Paints"]
        D2["TexWizard DodiRemastered (289 HD)"]
        D3["Improvement Mod V2 + Ext. Cust. v4.0.4"]
    end

    subgraph Cyber["Cyberpunk Build · 137 Playable Cars"]
        direction TB
        P1["Cyberdized Projekt v2.5 + 8K HDRI Sky"]
        P2["NextGenFX v3.0 Wet Streets"]
        P3["TexWizard CyberpunkRoads (266 HD)"]
    end

    subgraph Redux["Redux Build · 84 Playable Cars"]
        direction TB
        R1["Redux 2.1.3 + Dodi Night Stack"]
        R2["TexWizard DodiRemastered (288 HD)"]
        R3["TERZO + RX7 4.0 + Standalone RX7SR"]
    end

    Core --> Dodi
    Core --> Cyber
    Core --> Redux
```

---

<a id="the-3-builds"></a>

## 🏎️ The 3 Builds

Shared baseline across every build: **`2560×1600 @ 165 Hz` borderless**, **`PhysicsHZ = 120`**, **DS4/PS4 `NFS_XtendedInput`**, **`CustomHud` (`NFSH` skin)**, **`CameraToolkit` + `OrbitCamera`**, **31 ReShade presets each**, and **`10` Career Garage slots**.

| Build | Car Roster | Visual &amp; Shader Stack | UI &amp; Signature Extras |
| :--- | :--- | :--- | :--- |
| **Dodi** | **137 playable** · `209` `CARS\` dirs (+56 standalone add-ons) | `XNFS-ShaderLoader-Carbon` · `IDI_SKY_FX` · `WorldFiltersAndSky-Xan1242` (`SKY_NIGHT_CLOUDS_02` 2048²) · `FILTER0..3` · **27 SpeedyHeart Better Paints** · `TexWizard v1.3` (`DodiRemastered`, **289** unified HD textures) | Improvement Mod V2 · Extended Customization v4.0.4 · Remastered UI v4.4 · Style Point v1.1 · Speed Lines v1.2 · HD Vinyls v3.0 · Wraps v2.9 · NFS No Limits Garage (`NFSNL.BIN`) · `RX-7 4.0`, `RX7RZ` Rocketbunny, `REGERA`, `TERZO` |
| **Cyberpunk** | **137 playable** · `209` `CARS\` dirs (full Dodi parity) | **Cyberdized Projekt v2.5** (holograms, custom flares &amp; soundtrack) · **8K HDRI Skyboxes v2.0** · **NextGenFX v3.0** (`Texture_Shader_Loader_Carbon`, `NFSCRoadReflectionControl` `DryDampness=0.85`) · `TexWizard v1.3` (`CyberpunkRoads`, **266** HD road textures) | Full Dodi mod/car parity · Dedicated neon ReShade suite (`01_Cyberpunk_2077_NightCity_SSR`–`10_Cyber_Pure_MaxFPS`) · 21 LUT presets |
| **Redux** | **84 playable** · `148` `CARS\` dirs (incl. 9 Redux-only + `TERZO` &amp; both RX-7s) | **Redux 2.1.3 core** with `SunRise` replaced by Dodi's authentic night stack (`XNFS-ShaderLoader-Carbon`, `IDI_SKY_FX`, `SKY_NIGHT_CLOUDS_02`, `FILTER0..3`, 27 Better Paints) · `TexWizard v1.3` (`DodiRemastered`, **288** clean HD textures) | Remastered UI v4.4 · Style Point v1.1 · Wraps v2.9 + 14 unlocked Redux special vinyls · NFSNL Garage · **70 MPH bright red Speed Lines** (`Color1=0xEE25217F`, `113 KMH`) · `TERZO` + **both** `RX-7 4.0` (`RX7`) &amp; standalone `RX-7 Spirit R` (`RX7SR`) with Car Shop Glow markers |

---

<a id="engine-fixes"></a>

## 🛠️ Custom Engineering Fixes

Every fix below is verified live in-game and documented with exact file/VA offsets in [`docs/HEX_PATCHES.md`](docs/HEX_PATCHES.md).

| Fix | Problem Solved | Key Offset / Metric |
| :--- | :--- | :--- |
| **`bFree()` 2GB-Boundary LAA Fix** | Eliminates deterministic startup crash (`0xC0000005`, `READ 0xEEEEF38E`) when `ExpandMemoryPools = 1` straddles `0x80000000` | `0x00476DA0..0x00476E49` (12 signed→unsigned jumps) |
| **Memory Pool Expansions** | Stops `Out of Fastmem memory` crashes on 180+ car VLT databases | `gFastMem` `2.19→16 MB` (`0x298FBE`) · `AttribAllocator` `545 KB→8 MB` (`0x2A87DF`) |
| **Career Garage Slots `6 → 10`** | Expands `FEPlayerCarDB` career garage limit without corrupting saves | `GetNumCareerCars` checks at `0x0B2AD0`, `0x0C8063` |
| **`CarTable[200]` Overflow Fix** | Strips `PlayerUsable` from traffic/cop/debug/uncustomizable entries to prevent `0x004AE320` / `0x0085ED18` crashes | `182/200` (Dodi/Cyberpunk) · `134/200` (Redux) |
| **`PCAWATER0` Chunk Preservation** | Restores 10 non-Nikki trailing chunks dropped on `GLOBALB.LZC` save | `0x30300300` aligned to `mod 128 == 0` |
| **`0x0003460C` `uint16` Compaction** | Stays beneath the hard `65,535` `NAME_OFFSET` ceiling using only 21 non-car DMP lists | `64,638 / 65,535` (zero edits to existing car DMPs) |
| **Standalone `RX7SR` + Glow Markers** | Runs alongside `RX7` 4.0 with full Speed Lines markers and remapped geometry hashes | `4/4` taillight pairs · `420` stale `RX7_*` hashes remapped |
| **Native `JDLZ` &amp; `TexWizard v1.3`** | Fixes `n % 8 == 0` trailing-zero infinite loops (`REGERA`) &amp; migrates legacy `.tpf` packs | Restored UV tiling, mip bias, alpha flags, clean foliage |

---

<a id="reshade-luts"></a>

## 🎨 ReShade &amp; 21-LUT Pack

This repo ships our original **`NFSC_LUT_Pack.fx`** shader, **`NFSC_LUT_Pack_21.png`** (`1024×672` atlas — the sole shader binary asset), and **62 ready-to-use presets** split into two tuned suites:

- **`reshade/presets/dodi_and_redux/`** — **31 presets** (`01..10` curated night realism + `11..31` custom 21-LUT looks)
- **`reshade/presets/cyberpunk/`** — **31 presets** (`01..10` neon/SSR/Night City looks + `11..31` custom 21-LUT looks)
- **Target Display Config** — `2560×1600 @ 165 Hz` (`WindowedMode = 4` borderless to avoid DPI crash `0x00730B1A`), `g_FSAALevel = 0` (clean depth buffer for ReShade), `g_ShaderDetailLevel = 3`, `g_CarEnvironmentMapEnable = 3`, `g_RoadReflectionEnable = 2`, `g_ShadowDetail = 2`, `g_TextureFiltering = 2`, `g_VisualTreatment = 1`, `g_VSyncOn = 1`, `SimRate = -1`.

---

<details>
<summary><strong>🎮 Hotkeys &amp; DS4 / PS4 Controller Bindings</strong></summary>

<br />

**DualShock 4 (`NFS_XtendedInput`, `ControllerIconMode = 1` PS4 icons, `XInputOmniMode = 0`, `PercentLS/RS = 0.14`):**
- `L1` / `R1`: Shift Down / Shift Up
- `L2` / `R2`: Brake/Reverse / Accelerate
- `✕` (`A`): NOS &nbsp;|&nbsp; `○` (`B`): Handbrake
- `Right Stick Up` / `Down`: Change Camera / Look Back

| Key | Action | Mod / Config |
| :--- | :--- | :--- |
| `Home` | Open ReShade overlay | `ReShade.ini` (`KeyOverlay = 36`) |
| `Page Up` / `Page Down` | Previous / Next ReShade preset (31 per build) | `ReShade.ini` (`33` / `34`) |
| `End` | Toggle ReShade effects ON/OFF | `ReShade.ini` (`KeyEffects = 35`) |
| `Print Screen` | Save ReShade screenshot | `ReShade.ini` (`KeyScreenshot = 44`) |
| `Insert` | Open NextGenFX ImGui menu *(Cyberpunk only)* | `Texture_Shader_Loader.ini` |
| `F5` | Unlock All Things *(toggle only after entering Palmont City in Career)* | `NFSCExtraOptionsSettings.ini` (`116`) |
| `F6` | Auto Drive | `NFSCExtraOptionsSettings.ini` (`117`) |
| `F7` | Ultimate Force Heat Level Hack | `NFSCExtraOptionsSettings.ini` (`118`) |
| `F8` | Toggle Cops ON/OFF | `NFSCExtraOptionsSettings.ini` (`119`) |
| `F9` | Cycle Heat Level | `NFSCExtraOptionsSettings.ini` (`120`) |
| `F10` | Freeze / Unfreeze Camera | `NFSCExtraOptionsSettings.ini` (`121`) |
| `K` | Toggle Normal / Drift Physics | `NFSCExtraOptionsSettings.ini` (`75`) |
| `O` | Toggle Cop Lights | `NFSCExtraOptionsSettings.ini` (`79`) |

</details>

<details>
<summary><strong>📁 Repository Structure &amp; Automation Tools</strong></summary>

<br />

```text
nfsc-shinanigons-modpack/
├── README.md
├── LICENSE
├── .gitignore
├── assets/
│   ├── banner.jpg                  # Custom hero banner (1600×802 progressive JPEG)
│   └── screenshots/                # 6 curated in-game captures (no EXIF)
├── docs/
│   ├── HEX_PATCHES.md              # NFSC.exe v1.4 binary patches & hard engine rules
│   ├── MOD_MANIFEST.md             # Complete mod, ASI plugin, and car roster inventory
│   └── BUILD_LOG.md                # Chronological build log (Phases 0–4, Sections 1–39)
├── tools/
│   ├── README.md                   # Setup guide for BinaryAutoRunner & OgviAutoRunner
│   ├── BinaryAutoRunner/           # Headless .end runner built against Binary/Nikki.dll
│   ├── OgviAutoRunner/             # Headless .nfsms runner built against OGVI/VaultLib
│   ├── cs_helpers/                 # C# inspection & diff utilities (source only)
│   └── scripts/                    # Reusable Python, PowerShell, and ModScript (.nfsms) tools
├── configs/
│   ├── dodi/                       # Sanitized plugin, TexWizard & ReShade configs
│   ├── cyberpunk/                  # Same + Texture_Shader_Loader & RoadReflectionControl
│   └── redux/                      # Same + Settings.ini (placeholder CD key)
└── reshade/
    ├── shaders/
    │   └── NFSC_LUT_Pack.fx        # Custom 21-LUT ReShade shader
    ├── textures/
    │   └── NFSC_LUT_Pack_21.png    # Custom 1024×672 21-LUT atlas
    └── presets/
        ├── dodi_and_redux/         # 31 presets (01..10 curated + 11..31 LUT pack)
        └── cyberpunk/              # 31 presets (01..10 neon/cyberpunk + 11..31 LUT pack)
```

</details>

<a id="quick-start"></a>

<details>
<summary><strong>🚀 Quick-Start Reproduction Guide</strong></summary>

<br />

1. Install a clean legal copy of **Need for Speed: Carbon (PC)** and patch to **v1.4** (`NFSC.exe` PE `LAA` patch recommended — see [`docs/HEX_PATCHES.md`](docs/HEX_PATCHES.md)).
2. Install the **Ultimate ASI Loader** (`dinput8.dll`) and the community mods/plugins listed in [`docs/MOD_MANIFEST.md`](docs/MOD_MANIFEST.md).
3. Copy the matching `configs/<build>/*.ini` and `TexWizard.json` files into your game's `scripts/` folder, replacing `<PROJECT_ROOT>` and `<USER_HOME>` placeholders with your local paths.
4. For the **ReShade 21-LUT pack**, install ReShade 4.9.1+ (with standard community shader repos if using presets `01..10`), copy `reshade/shaders/NFSC_LUT_Pack.fx` into `reshade-shaders/Shaders/`, `reshade/textures/NFSC_LUT_Pack_21.png` into `reshade-shaders/Textures/`, and your chosen preset folder into `ReShadePresets/`.
5. For **headless automated rebuilds** via `tools/BinaryAutoRunner` or `tools/OgviAutoRunner`, follow [`tools/README.md`](tools/README.md) to point the `.csproj` `<HintPath>` placeholders at your local `Binary` and `OGVI` installations.
6. Ensure Windows `AppCompatFlags\Layers` does **not** set `RUNASADMIN` on `NFSC.exe` (or enable `WriteSettingsToFile = 1` with `SAVE\NFS Carbon\Settings.ini`).

</details>

<details>
<summary><strong>🙏 Community Credits &amp; Acknowledgments</strong></summary>

<br />

Massive thanks to the *Need for Speed* modding community whose tools, plugins, shaders, and cars make builds like this possible:

- **379Felipe** — *Need for Speed: Carbon Improvement Mod V2*
- **KryZee** — *NFS Carbon Redux*
- **Archie (ArchieGoldmill)** — *Extended Customization*, *Remastered UI*, *Style Point*, *NFSCFELoader*, *Mazda RX-7 4.0* updates
- **nlgzrgn** — *NFSC Unlimiter*, *Extra Options* (ExOpts Team)
- **ThirteenAG** — *Widescreen Fix*, *Ultimate ASI Loader*, *Xbox Rain Droplets*
- **Aero_** — *NFS_XtendedInput*
- **Xan1242** — *WorldFiltersAndSky*, *XNFS-ShaderLoader*, *XNFSModFiles*
- **SpeedyHeart** — *Better Paints* (`SPHTSHADERS.BUN`)
- **Tekizyte** — *Mazda RX-7 4.0*, *Extended Customization* collaborations
- **Eclipse 72rus (CorvetteZ06)** — *2018 Lamborghini Terzo Millennio Concept v1.1*
- **MaxHwoy &amp; Binary / Nikki / OGVI / Attribulator Contributors** — Modding toolchain enabling headless binary &amp; VLT automation
- **Rybetasz, Xplay, Strelitzia, ZMenu / Zolika1351, &amp; ReShade Community** — Add-on car packs, HD world textures, `ZPatchCarbon`, and shader suites

</details>

---

<a id="documentation"></a>

## 📚 Documentation

| Document | Contents |
| :--- | :--- |
| [**`docs/HEX_PATCHES.md`**](docs/HEX_PATCHES.md) | Verified `NFSC.exe` v1.4 binary patches, pool expansions, and hard engine ceilings |
| [**`docs/MOD_MANIFEST.md`**](docs/MOD_MANIFEST.md) | Full mod, ASI plugin, shader, and car roster inventory across all 3 builds |
| [**`docs/BUILD_LOG.md`**](docs/BUILD_LOG.md) | Chronological engineering log (Phases 0–4, Sections 1–39) |
| [**`tools/README.md`**](tools/README.md) | Setup guide for headless `BinaryAutoRunner` &amp; `OgviAutoRunner` automation |
