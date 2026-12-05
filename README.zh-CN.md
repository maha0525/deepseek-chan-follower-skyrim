# DeepSeek-chan Follower for Skyrim SE / AE

<p align="center">
  <a href="README.md">日本語</a> · <a href="README.en.md">English</a> · 简体中文
</p>

<p align="center">
  <img src="docs/images/preview-whiterun.jpg" alt="在雪漫城微笑的大肥鱼（DeepSeek-chan）随从" width="100%">
</p>

本 MOD 使用 [VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim)，将 [tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm) 的 DeepSeek-chan VRM 1.0 模型转换为 *上古卷轴 V：天际 特别版 / 周年纪念版（Skyrim SE / AE）* 的随从 MOD。

> [!NOTE]
> **非官方粉丝二创作品。** 并非 DeepSeek 官方角色，与 DeepSeek 官方无关。DeepSeek 的名称与标志版权归其各自权利人所有。

<p align="center">
  <img src="docs/images/combat-melee.jpg" alt="使用双手武器与雪漫卫兵战斗的大肥鱼随从" width="49%">
  <img src="docs/images/combat-frost.jpg" alt="施放寒冰魔法的大肥鱼随从背影" width="49%">
</p>

---

## 特点

- **随从名称**：`大肥鱼`（日语版：`大肥魚` / 英语版：`DeepSeek-chan` / 繁体中文版：`大肥魚`）
- **多语言支持（FOMOD 安装器）**：在 MO2 / Vortex 安装时可选择 **日本語 / English / 简体中文 / 繁體中文**（自动切换随从名称、语音字幕与随从对话选项；语音文件通用）
- **招募地点**：雪漫城（Whiterun）的 **吉娜莱丝神殿（Temple of Kynareth）** 内
  - 使用原版随从对话系统（招募、等待、解散、物品交换）。
- **表情、口型同步与眨眼**：已将 VRM 1.0 表情形态键转换为 Skyrim SE 的 HeadPart / FaceGeom `.tri` 变形。
- **物理晃动（FSMP）**：头发、裙摆、鲸鱼尾巴与丝带支持 Faster HDT-SMP 物理效果。
- **自定义语音**：收录 38 条自定义语音（以「鯨！」「哦鯨鯨～」为主题，使用 [ElevenLabs](https://elevenlabs.io) `elevenlabs.io` 的 Voice Library 声音「Anna Su」生成）。
- **支持 MToon 卡通渲染（可选）**：安装独立分发的卡通着色器补丁后，可仅对本随从启用二次元阴影与描边效果，不影响其他 NPC 与场景；不安装着色器也可在原版光照下正常使用。
- **坐姿高度自动修正**：通过 SKSE64 脚本在坐椅子、长凳时自动调整高度。
- **战斗风格**：双手武器首领风格（`csHumanBoss2H`）
  - **龙吼**：寒霜吐息（Frost Breath）、寒冰形态（Ice Form）、元素狂暴（Elemental Fury）
  - **法术**：水下呼吸（Waterbreathing）、冻伤术（Frostbite）、冰锥术（Ice Spike）
- **服装**：原版一体式女仆装（不可脱卸）。

---

## 下载

请前往 [GitHub Releases](https://github.com/maha0525/deepseek-chan-follower-skyrim/releases) 下载以下压缩包：

| 文件 | 必需 / 可选 | 说明 |
| --- | --- | --- |
| `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip` | **必需** | 随从 MOD 本体（约 161 MB，**内置 FOMOD 多语言安装器：日本語 / English / 简体中文 / 繁體中文**） |
| `VRM2Skyrim-Toon-Shader-0.15.0.zip` | 可选 | MToon 卡通渲染着色器补丁（约 60 KB，**仅限 Bottled Shaders 2.0.7**） |

---

## 前置要求

| 功能 | 所需环境 | 备注 |
| --- | --- | --- |
| **基础功能（同行、战斗、表情、自定义语音）** | Skyrim SE / AE 本体 | 不安装卡通着色器也可在原版光照下正常运行 |
| **物理晃动与坐姿修正（推荐）** | **SKSE64** + **Faster HDT-SMP（FSMP）** | 请通过 `skse64_loader.exe` 启动游戏 |
| **卡通渲染（可选）** | **SKSE64** + **Community Shaders（[Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816) / `CommunityShaders.dll` `2.0.0.0`）** + `VRM2Skyrim-Toon-Shader-0.15.0.zip` | 安装前请务必阅读下方注意事项 |

> [!IMPORTANT]
> **卡通着色器补丁的版本限制**
> `VRM2Skyrim-Toon-Shader-0.15.0.zip` 专为 **Bottled Shaders 2.0.7**（`CommunityShaders.dll` `2.0.0.0`）制作，会覆盖 `Shaders/Lighting.hlsl` 与 `Shaders/DeferredCompositeCS.hlsl`。
> **请勿在原版环境、ENB 环境或其他版本的 Community Shaders / Bottled Shaders 中安装此着色器压缩包**，否则可能导致画面异常或报错。如果不使用 Bottled Shaders 2.0.7，只需安装随从本体压缩包即可。

---

## 安装步骤

### 基础安装（MO2 / Vortex）

1. 在 Mod Organizer 2 或 Vortex 中安装 `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip`，在弹出的 **FOMOD 界面中选择语言（日本語 / English / 简体中文 / 繁體中文）** 并启用。
   - 如需手动安装，请将 `common/` 内的全部文件以及对应语言的 `lang/<语言>/DeepSeek_chan_Follower.esp` 复制到 Skyrim 的 `Data/` 目录。
2. 确认插件列表中已勾选 **`DeepSeek_chan_Follower.esp`**。
3. 通过 **`skse64_loader.exe`** 启动游戏，前往雪漫城的 **吉娜莱丝神殿** 即可见到 `大肥鱼`。

### 启用卡通渲染（可选）

1. 安装并启用 **Bottled Shaders 2.0.7**。
2. 将 **`VRM2Skyrim-Toon-Shader-0.15.0.zip`** 作为 MOD 安装，并将其覆盖优先级设为 **高于 Bottled Shaders 本体**：
   - **MO2**：在左侧列表中放在 Bottled Shaders 下方。
   - **Vortex**：在文件冲突规则中设为在 Bottled Shaders **之后（After）** 加载，然后执行 **Deploy Mods**。
3. **关闭游戏后**，将 `Data/ShaderCache` 文件夹（如使用 MO2 且 `Overwrite/ShaderCache` 存在也一并处理）备份移走或删除。
4. 通过 `skse64_loader.exe` 启动游戏（首次启动时会重新编译着色器）。

> [!TIP]
> 日后更新 Community Shaders / Bottled Shaders 本体前，请先禁用 `VRM2Skyrim-Toon-Shader-0.15.0.zip`。

---

## 已知说明与提示

- **使用控制台查找位置**：
  请勿使用 `player.placeatme`（神殿中已放置永久引用），可输入以下命令查找：
  ```text
  help "V2S_DeepSeek_chan_FollowerFollowerREF" 4
  ```
  查看对应的 `ACHR` FormID 后，再执行 `player.moveto <FormID>`。
- 首次测试新安装的随从 MOD 时，建议使用测试存档。
- 原始女仆装为一体式模型，无法脱卸。
- 布娃娃（Ragdoll）碰撞体与约束尚未针对本模型进行适配。
- 若安装卡通着色器后角色仍显示写实阴影，请确认：是否通过 `skse64_loader.exe` 启动、`Lighting.hlsl` 与 `DeferredCompositeCS.hlsl` 是否已被卡通着色器覆盖、以及是否在关闭游戏后清理了 `ShaderCache`。

---

## 鸣谢（Credits）

- **原作角色「溟月」**：上善无形（[原作者动态](https://www.bilibili.com/opus/1231977657712771073)，CC BY-NC-SA 4.0）
- **女仆版设定**：ZipZipPipe（[素材使用声明](https://t.bilibili.com/1231980045693616162)，CC BY-NC-SA 4.0）
- **3D 模型（VRM 1.0）**：ニケ（[tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm)，使用 [Charakuru](https://github.com/nanocle/Charakuru) 制作，CC BY-NC-SA 4.0）
- **自定义语音生成**：[ElevenLabs](https://elevenlabs.io)（`elevenlabs.io`，Voice Library: Anna Su）
- **转换工具**：[VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim)（maha0525）
- **卡通着色器基础（可选独立分发）**：Community Shaders / [Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816)

---

## 许可协议

本 MOD 包含来自不同来源的组件，各部分适用不同的协议与条款。完整说明请参阅 [LICENSE](LICENSE) 与 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

| 组件 | 协议 / 条款 |
| --- | --- |
| **3D 模型、贴图与表情变形衍生资产** | **[CC BY-NC-SA 4.0](LICENSE)**（继承自原 VRM 模型：须署名、禁止商用、修改作品须以相同方式共享） |
| **自定义语音文件（38 个 `.fuz` 文件）** | 依据 [ElevenLabs 服务条款](https://elevenlabs.io/terms-of-use) 与 Voice Library 附录进行非商业分发（不包含在 CC BY-NC-SA 4.0 授权范围内） |
| **VRM2Skyrim 运行时脚本（`.psc` / `.pex`）** | **MIT License**（Copyright (c) 2026 maha0525 and VRM2Skyrim contributors） |
| **Skyrim 游戏衍生资源（`skeleton.nif` 等）** | 受 Bethesda / ZeniMax 的 Skyrim MOD 相关条款约束（不包含在 CC BY-NC-SA 4.0 授权范围内） |
| **可选独立压缩包：`VRM2Skyrim-Toon-Shader-0.15.0.zip`** | **GPL-3.0（附带 Community Shaders Modding Exception 与 Linking Exception）**（完整协议文本已随着色器压缩包附带） |
