# `NFSC.exe` v1.4 Binary Patches & Hard Engine Rules

This document records every verified binary patch applied to *Need for Speed: Carbon* PC **v1.4** (`NFSC.exe`, image base `0x00400000`, `.text` raw-to-VA delta `0x00400000`) plus the hard engine limits discovered during Project Shinanigons.

---

## 1. Verified `NFSC.exe` v1.4 Binary Patches

| Patch | File Offset | Virtual Address | Vanilla Bytes | Patched Bytes | Purpose | Builds |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Large Address Aware (LAA)** | PE Header `Characteristics` (`[e_lfanew + 0x16]`) | N/A | `0x010F` | `0x012F` | Sets `IMAGE_FILE_LARGE_ADDRESS_AWARE` (4 GB virtual address space on 64-bit Windows). | Dodi, Cyberpunk, Redux |
| **Career Garage Slots (`6 → 10`) — Car Lot Buy Check** | `0x0B2AD0` | `0x004B2AD0` | `0x06` | `0x0A` | Patches `cmp eax, 6` → `cmp eax, 10` on `FEPlayerCarDB::GetNumCareerCars` (`0x004AD940`) caller. | Dodi, Cyberpunk, Redux |
| **Career Garage Slots (`6 → 10`) — Pink Slip / Reward Check** | `0x0C8063` | `0x004C8063` | `0x06` | `0x0A` | Patches `cmp eax, 6` → `cmp eax, 10` on reward/pink-slip garage capacity check. | Dodi, Cyberpunk, Redux |
| **`gFastMem` Pool (`2.19 MB → 16 MB`)** | `0x298FBE` | `0x00698FBE` | `0x00232000` (LE) | `0x01000000` (LE) | Expands global `gFastMem` pool from `2.19 MB` to `16 MB` for large modded VLT databases. | Dodi, Cyberpunk, Redux |
| **`AttribAllocator` Pool (`545 KB → 8 MB`)** | `0x2A87DF` | `0x006A87DF` | `0x00088400` (LE) | `0x00800000` (LE) | Fixes `"Out of Fastmem memory"` assert crash at `0x0060BAB7` (`0x00088550 > 0x00088400` on 182-car VLT load). | Dodi, Cyberpunk, Redux |
| **`bFree()` 2GB-Boundary Signed Jump Fix (12 jumps)** | `0x076DA0..0x076E49` | `0x00476DA0..0x00476E49` | `jl`/`jge` (`0x8C`/`0x8D`/`0x7C`) | `jb`/`jae` (`0x82`/`0x83`/`0x72`) | Converts signed pointer comparisons to unsigned so `vpool[7]` straddling `0x80000000` never corrupts overlapping buffers on `bFree()`. | **Redux** *(recommended for all LAA + `ExpandMemoryPools = 1` builds)* |

### Detailed `bFree()` 12-Jump Patch Table (`0x00476DA0..0x00476E49`)

**Symptom:** Deterministic `0xC0000005` startup crash at `0x0055839D` (`bsearch` inside `eFindTextureInfo` reading `0xEEEEF38E`) ~11 seconds after launch (immediately after ReShade finishes loading textures).

**Root Cause:** With `LAA` enabled and `NFSCUnlimiter` `ExpandMemoryPools = 1`, `vpool[7]` (`703.91 MB`) is allocated at `0x7FFF9080..0xABFE1080`, straddling the 2 GB (`0x80000000`) signed 32-bit boundary. Because `bFree()` (`0x00476D70..0x00476E49`) used **12 signed jumps** (`jl`/`jge`) for pool-range checks, `bMalloc()` returned an overlapping region inside `FRONTB1.LZC`'s temporary source buffer (`0x7FFF9080..0x84ADA380`), and `bFree(src)` wiped `FRONTENDTEXTURES` and `STYLE_POINT` TPK headers with `0xEEEEEEEE`.

| # | File Offset | Virtual Address | Original Opcode Byte | Patched Opcode Byte | Instruction Change |
| :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `0x076DA0` | `0x00476DA0` | `0x8C` (`0F 8C`) | `0x82` (`0F 82`) | `jl` → `jb` (near) |
| 2 | `0x076DAD` | `0x00476DAD` | `0x8D` (`0F 8D`) | `0x83` (`0F 83`) | `jge` → `jae` (near) |
| 3 | `0x076DD0` | `0x00476DD0` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 4 | `0x076DDA` | `0x00476DDA` | `0x8C` (`0F 8C`) | `0x82` (`0F 82`) | `jl` → `jb` (near) |
| 5 | `0x076DEF` | `0x00476DEF` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 6 | `0x076DF8` | `0x00476DF8` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 7 | `0x076E0A` | `0x00476E0A` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 8 | `0x076E13` | `0x00476E13` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 9 | `0x076E25` | `0x00476E25` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 10 | `0x076E2E` | `0x00476E2E` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 11 | `0x076E40` | `0x00476E40` | `0x7C` | `0x72` | `jl` → `jb` (short) |
| 12 | `0x076E49` | `0x00476E49` | `0x7C` | `0x72` | `jl` → `jb` (short) |

Auditing all of `0x00475800..0x00477300` confirmed no other signed pointer comparisons exist in the memory allocator.

---

## 2. Hard Engine Rules & Modding Limits

### `FEPlayerCarDB::CarTable[200]` Overflow
- Savegame `CarTable` has a **hard fixed capacity of `200` slots** (`0x10BD0..0x11B70` in vanilla layouts; `0x10A50` in Redux layout — always scan dynamically for magic `0x12345678` at `CarTable[0]`).
- `FEPlayerCarDB::Default()` (`0x004D42EB..0x004D4449`) iterates **`pvehicle` in `attributes.bin`** and inserts every node matching `(PlayerUsable != 0 || ShowAllCarsInFE != 0) && MODEL != ""` **without checking whether `frontend` exists in `FE_ATTRIB.bin`**.
- **Rule:**
  - Keep `ShowAllCarsInFE = 0` in `NFSCExtraOptionsSettings.ini`.
  - Keep `UnlockAllThings = 0` when starting a new Career save (toggling `F5` before choosing a starter car leaves `CarHandle = 0` and crashes at `0x00767FE7`).
  - Set `PlayerUsable = False` on `challenge_cop`, `challenge_traffic`, `aaa`, `copter`, and `copterhench` in `attributes.bin` (and remove uncustomizable bloat from `FE_ATTRIB.bin`).
  - Verified budgets: **Dodi/Cyberpunk `182/200`** (`18` free slots); **Redux `134–139/200`** (`61–66` free slots).

### `0x0003460C` `uint16` Attribute-Index Ceiling (`65,535`)
- The `DBModelParts` attribute index table (`0x0003460C`) stores `uint16` offsets (`<= 65,535`).
- Exceeding `65,535` overflows and silently breaks part lookups.
- **Safe compaction rule:** **Never** strip `NAME_OFFSET` (`0x7D65A926`) from active car `DBModelParts` (doing so breaks customization lookups on new saves). Instead, strip unused `NAME_OFFSET` entries (`0` xrefs in `NFSC.exe`/ASIs) from **non-car** DMP lists only (`VECTORVINYL`, `PAINT`, `WHEELS*`, `SPOILER*`, `ROOF_SCOOP`, `WINDOW_TINT`, `EXHAUST`, `VINYL_*`). In Redux, this reclaimed `2,298` attrs and fit `RX7SR` cleanly at **`64,638 / 65,535`** (`897` free).

### `GLOBALB.LZC` `PCAWATER0` Non-Nikki Chunk Preservation
- `Nikki.dll` drops the **10 trailing non-Nikki chunks** when saving `GLOBAL\GLOBALB.LZC`, including chunk **`0x30300300` (`PCAWATER0`)**, which must be aligned to **`mod 128 == 0`**.
- **Rule:** After every `Nikki.dll` save to `GLOBALB.LZC`, append a `0x00000000` padding chunk to reach `mod 128 == 0`, then copy the verbatim non-Nikki tail (`GLOBALB.BUN[0x00C67380:0x00DBDBD8]`). Verify the full chunk walk reaches exact EOF with `0x30300300` at `mod 128 == 0`.

### `RUNASADMIN` / `VirtualStore` Registry Bypass
- If `HKCU\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers` sets `RUNASADMIN` on `NFSC.exe`, Windows bypasses `HKCU\Software\Classes\VirtualStore\MACHINE\SOFTWARE\WOW6432Node\Electronic Arts\Need for Speed Carbon` and reads fresh low-detail `HKLM` defaults (`g_ShaderDetailLevel = 1`, `g_RoadReflectionEnable = 0`), turning custom car shaders pitch-black or flat unshaded blue/red.
- **Rule:** Keep only `HIGHDPIAWARE` (never `RUNASADMIN`) on `NFSC.exe`, and enable `WriteSettingsToFile = 1` with a maxed `SAVE\NFS Carbon\Settings.ini` when using Redux.

### `GCollectionKey` (4-Byte) for `gameplay/rewards/car_unlocks`
- `gameplay/rewards/car_unlocks.Children` and `RewardsForWinner` require **4-byte `VaultLib.Frameworks.Speed.GCollectionKey`** entries, **not** 8-byte `RefSpec` entries. Using `RefSpec` corrupts the tail and hides cars from Career Car Lots.
- Redux `gameplay` does **not** have a `baseelement/folder/rewards/car_unlocks` node — append 4-byte `GCollectionKey` entries directly to `RewardsForWinner` on `area_tuner/zone_chinatown/zone_chinatown_settings_{tuner,muscle,exotic}` (and/or specific event settings).

### `JDLZ` `n % 8 == 0` Trailing Zero-Byte Underflow
- `NFSC.exe`'s `JDLZDecompress` (`0x0069C5CB`) reads one extra `f1 == 1` refill flag byte after the final literal when the decompressed length is an exact multiple of 8 (`n % 8 == 0`) without checking `ebx == 0`, causing `ebx` to underflow (`0 → 0xFFFFFFFF`) and infinite-loop on loading screens.
- **Rule:** Always append a trailing `0x00` byte when `n % 8 == 0`, or compress with native `Nikki.Utils.Interop.Compress(JDLZ)` and verify `csz < rsz` plus exact `NFSC.exe` round-trip decoding.

### Savegame `20CM` CRC Checksum & `CarTable` Alignment
- EA savefiles use three CRC32 fields computed from the table at `0x00A7D2B8` (`crc_1`, `crc_2`, `crc_hdr`). While `NFSCExtraOptions` `CrashFix = 1` bypasses the `MC02` checksum at `0x0089584B`, keeping all three CRCs valid ensures full save integrity.
- When renaming a save inside the JDLZ-compressed header chunk (`0x34A5C + 0x18`), update `new_hdr_sz` (`0x34A5C + 0x08`), `new_cmp_len` (`0x34A5C + 0x18 + 0x0C`), header offset `0x001C`, and zero-pad back to exact `286,764 B` (`0x4602C`).

### `ExtendedCustomization.asi` Speed Lines Units & Marker Scanning
- `LightTrailSpeed` is evaluated in **KM/H** (`GetSpeed()` m/s × `3.6f` at `0x1001C876`, compared at `0x1001C927`). `70 MPH = 113 KMH`; `100 MPH = 161 KMH`.
- `ExhaustSmoke = 1` gates the shared `0x007D62AC` hook that renders both exhaust smoke and `fxcar_lighttrail` (`0x3D8D9CBD` → `em_carlightstreak` `0xD9331C38`).
- `0x007CC6FC` scans LOD A of every part slot for `LEFT_BRAKELIGHT` (`0x31A66786`) and `RIGHT_BRAKELIGHT` (`0xBF700A79`) position markers; any taillight mesh missing those markers produces **zero** Speed Lines and **zero** brake glow.

### `CarTypeInfos[i].Index` & `GEOMETRY.BIN` Texture Hashes
- Every cloned/standalone `CarTypeInfos[i]` entry **must** have `Index == i` (leaving `-1` / `0xFFFFFFFF` causes Car Shop no-load & exit crash at `0x0076827B`).
- When renaming a standalone car (`RX7` → `RX7SR`), update **both** solid texture lists (`0x00134012`) **and** per-mesh material texture hashes (`0x00134B02[+0x3C]`) so `NFSC.exe`'s `ReplacementTextureTable` binds `<CAR>_SKIN1` properly.
