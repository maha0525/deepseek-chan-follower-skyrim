# DeepSeek-chan Follower for Skyrim SE / AE

<p align="center">
  <a href="README.md">日本語</a> · English · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="docs/images/preview-whiterun.jpg" alt="DeepSeek-chan follower smiling in Whiterun" width="100%">
</p>

A *Skyrim Special Edition / Anniversary Edition* follower MOD converted from the DeepSeek-chan VRM 1.0 model ([tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm)) using [VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim).

> [!NOTE]
> **Unofficial fan creation.** This character and MOD are not affiliated with or endorsed by DeepSeek. All rights to the DeepSeek name and logo belong to their respective rights holders.

<p align="center">
  <img src="docs/images/combat-melee.jpg" alt="DeepSeek-chan follower fighting a Whiterun Guard with a two-handed weapon" width="49%">
  <img src="docs/images/combat-frost.jpg" alt="Back view of DeepSeek-chan follower casting frost magic" width="49%">
</p>

---

## Features

- **Follower Name**: `DeepSeek-chan` (Japanese: `大肥魚` / Simplified Chinese: `大肥鱼` / Traditional Chinese: `大肥魚`)
- **Multi-Language FOMOD Installer**: Choose **Japanese / English / Simplified Chinese / Traditional Chinese** during installation in MO2 or Vortex (switches follower name, subtitles such as `Jing!`, and vanilla follower dialogue choices; voice audio is shared across all languages).
- **Location**: Inside the **Temple of Kynareth** in Whiterun
  - Uses Skyrim's standard follower dialogue (recruit, wait, dismiss, trade inventory).
- **Facial Expressions, Lip Sync, and Blinking**: Converted from VRM 1.0 shape keys into Skyrim SE HeadPart / FaceGeom `.tri` morphs.
- **Hair & Cloth Physics (FSMP)**: Hair, skirt, whale tail, and ribbons animate with Faster HDT-SMP.
- **Custom Voice**: Includes 38 custom voiced lines (whale-themed lines generated via [ElevenLabs](https://elevenlabs.io) using the Voice Library voice "Anna Su").
- **Optional MToon Toon Shading**: With the separate toon shader archive installed, only the follower receives anime-style shading and outlines without affecting other NPCs or the environment. Without the shader, the follower still works normally under standard Skyrim lighting.
- **Automatic Seated Height Adjustment**: Adjusts chair/bench seating height via SKSE64 script.
- **Combat Style**: Two-handed boss style (`csHumanBoss2H`)
  - **Shouts**: Frost Breath, Ice Form, Elemental Fury
  - **Spells**: Waterbreathing, Frostbite, Ice Spike
- **Outfit**: Original integrated maid outfit (non-removable).

---

## Download

Download the archives from [GitHub Releases](https://github.com/maha0525/deepseek-chan-follower-skyrim/releases):

| File | Required / Optional | Description |
| --- | --- | --- |
| `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip` | **Required** | Main follower MOD archive (~161 MB, **FOMOD multi-language installer: Japanese / English / Simplified Chinese / Traditional Chinese**) |
| `VRM2Skyrim-Toon-Shader-0.15.0.zip` | Optional | MToon toon shader patch (~60 KB, **Bottled Shaders 2.0.7 only**) |

---

## Requirements

| Feature | Requirements | Notes |
| --- | --- | --- |
| **Basic Follower (Recruit, Combat, Expressions, Custom Voice)** | Skyrim SE / AE | Works with standard Skyrim lighting even without the toon shader |
| **Physics & Sitting Height Correction (Recommended)** | **SKSE64** + **Faster HDT-SMP (FSMP)** | Launch via `skse64_loader.exe` |
| **Toon Shading (Optional)** | **SKSE64** + **Community Shaders ([Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816) / `CommunityShaders.dll` `2.0.0.0`)** + `VRM2Skyrim-Toon-Shader-0.15.0.zip` | See the warning below before installing |

> [!IMPORTANT]
> **Supported Community Shaders Version for Toon Shading**
> `VRM2Skyrim-Toon-Shader-0.15.0.zip` overrides `Shaders/Lighting.hlsl` and `Shaders/DeferredCompositeCS.hlsl` specifically for **Bottled Shaders 2.0.7** (`CommunityShaders.dll` `2.0.0.0`).
> **Do not install the toon shader ZIP on vanilla, ENB, or other Community Shaders / Bottled Shaders versions**, as mismatched shaders can cause visual corruption or errors. If you do not use Bottled Shaders 2.0.7, install only the main follower ZIP.

---

## Installation

### Basic Setup (MO2 / Vortex)

1. Install `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip` in Mod Organizer 2 or Vortex, **select your language (Japanese / English / Simplified Chinese / Traditional Chinese) in the FOMOD installer**, and enable the MOD.
   - For manual installation, copy everything inside `common/` and your chosen `lang/<lang>/DeepSeek_chan_Follower.esp` into your Skyrim `Data/` folder.
2. Make sure **`DeepSeek_chan_Follower.esp`** is enabled in your Plugins list.
3. Launch Skyrim via **`skse64_loader.exe`** and meet `DeepSeek-chan` inside the **Temple of Kynareth** in Whiterun.

### Enabling Toon Shading (Optional)

1. Install and enable **Bottled Shaders 2.0.7**.
2. Install and enable **`VRM2Skyrim-Toon-Shader-0.15.0.zip`** with higher overwrite priority than Bottled Shaders:
   - **MO2**: Place it **below** Bottled Shaders in the left pane.
   - **Vortex**: Set the file conflict rule to load **After** Bottled Shaders, then run **Deploy Mods**.
3. With **Skyrim closed**, move aside or delete `Data/ShaderCache` (and `Overwrite/ShaderCache` in MO2 if present).
4. Launch Skyrim through `skse64_loader.exe` (shaders will recompile on first launch).

> [!TIP]
> Before updating Community Shaders / Bottled Shaders to a newer version, disable `VRM2Skyrim-Toon-Shader-0.15.0.zip` first.

---

## Notes & Troubleshooting

- **Locating the follower via console**:
  Do not use `player.placeatme` (a persistent reference is already placed in the Temple of Kynareth). Instead run:
  ```text
  help "V2S_DeepSeek_chan_FollowerFollowerREF" 4
  ```
  Then use the shown `ACHR` FormID with `player.moveto <FormID>`.
- Use a test save when first checking a newly installed follower MOD.
- The original outfit stays together and cannot be unequipped.
- Ragdoll collision shapes/constraints are not yet fitted to the avatar.
- If the follower still renders with realistic lighting after installing the toon shader, verify that you launched via `skse64_loader.exe`, that `Lighting.hlsl` and `DeferredCompositeCS.hlsl` are overwritten by the toon shader ZIP, and that `ShaderCache` was cleared while the game was closed.

---

## Credits

- **Original Character ("溟月" / Mingyue)**: 上善无形 ([Original Post](https://www.bilibili.com/opus/1231977657712771073), CC BY-NC-SA 4.0)
- **Maid Version Design**: ZipZipPipe ([Material Use Statement](https://t.bilibili.com/1231980045693616162), CC BY-NC-SA 4.0)
- **3D Model (VRM 1.0)**: ニケ (Nike) ([tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm), created with [Charakuru](https://github.com/nanocle/Charakuru), CC BY-NC-SA 4.0)
- **Custom Voice Generation**: [ElevenLabs](https://elevenlabs.io) (`elevenlabs.io`, Voice Library: Anna Su)
- **Conversion Tool**: [VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim) (maha0525)
- **Toon Shader Base (Optional Separate Archive)**: Community Shaders / [Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816)

---

## License

This MOD package contains multiple component categories governed by different licenses/terms. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for full details.

| Component | License / Terms |
| --- | --- |
| **Converted 3D Model, Textures & Facial Morphs** | **[CC BY-NC-SA 4.0](LICENSE)** (inherited from upstream VRM; attribution required, non-commercial only, ShareAlike) |
| **Custom Voice Files (38 `.fuz` files)** | Non-commercial distribution under [ElevenLabs Terms of Service](https://elevenlabs.io/terms-of-use) & Voice Library Addendum (excluded from CC BY-NC-SA 4.0 grant) |
| **VRM2Skyrim Runtime Scripts (`.psc` / `.pex`)** | **MIT License** (Copyright (c) 2026 maha0525 and VRM2Skyrim contributors) |
| **Skyrim Game-Derived Resources (`skeleton.nif`, etc.)** | Subject to Bethesda / ZeniMax terms for Skyrim MODs (excluded from CC BY-NC-SA 4.0 grant) |
| **Optional Separate Archive: `VRM2Skyrim-Toon-Shader-0.15.0.zip`** | **GPL-3.0 with Community Shaders Modding Exception and Linking Exception** (full notices bundled inside the shader ZIP) |
