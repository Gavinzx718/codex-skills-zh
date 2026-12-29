# Codex 技能清单 · 中文版

**257 项技能，按 17 类用途整理。** 每项都附有中文用途说明。你可以只安装常用的几项，也可以按分类安装。

[查看 PDF 清单](./Codex技能清单.pdf) · [下载整个仓库](https://github.com/Gavinzx718/codex-skills-zh/archive/refs/heads/main.zip) · [安装说明](./先读我.txt) · [来源与适配](./来源与适配说明.txt)

## 直接把这句话发给 Codex

> 请从 https://github.com/Gavinzx718/codex-skills-zh 安装我需要的 Codex 技能。先列出 17 个分类让我选，只复制选中的技能，保留已有同名文件夹。不要安装外部软件。完成后核对识别结果。

如果只想试一个，告诉 Codex「从上面仓库安装 skills/homework-coach」。安装后可以试试下面这句话。

> $homework-coach 用买三本笔记本的例子讲解打八折，先给我出一道题。

## 自己安装

下载并解压后，打开 `技能清单.html` 即可离线搜索中文用途。打开 `skills`，把选中的技能文件夹完整复制到以下位置。先看文件内容，已有同名目录时请跳过。

| 使用范围 | 目标文件夹 |
| --- | --- |
| Windows 个人目录 | `%USERPROFILE%\.agents\skills` |
| macOS 或 Linux 个人目录 | `~/.agents/skills` |
| 只在某个项目中使用 | 项目内的 `.agents/skills` |

例如安装后应有 `~/.agents/skills/homework-coach/SKILL.md`。查看 Codex 技能列表，未刷新时重启客户端。[OpenAI 技能说明](https://learn.chatgpt.com/docs/build-skills)

### 可选的批量安装

使用 Python 3.9 或更高版本，在已解压的仓库根目录里运行。脚本只复制技能，按文件摘要核对内容，遇到已有同名文件夹会跳过。

```sh
python -I install.py --list
python -I install.py --group 01
python -I install.py --group 01 --install
```

前两条仅列出或预览，最后一条才安装第 01 类。可把 `--group 01` 换成 `--name homework-coach`、`--group 07 08` 或 `--all`。Windows 可用 `py -3`，其他系统也可用 `python3`。

## 按用途选择

| 编号 | 分类 | 技能数 | 可以先试 |
| --- | --- | ---: | --- |
| 01 | 学习、写作与调研 | 12 | [`textbook-evidence-finder`](./skills/textbook-evidence-finder/SKILL.md) |
| 02 | 需求、代码与测试 | 17 | [`systematic-debugging`](./skills/systematic-debugging/SKILL.md) |
| 03 | 100x 原型协作 | 13 | [`100x-mockup`](./skills/100x-mockup/SKILL.md) |
| 04 | 网页、界面与运营 | 14 | [`web-design-guidelines`](./skills/web-design-guidelines/SKILL.md) |
| 05 | 平面设计与图像 | 17 | [`vector-illustration`](./skills/vector-illustration/SKILL.md) |
| 06 | 音乐、动效与视频 | 16 | [`motion-design`](./skills/motion-design/SKILL.md) |
| 07 | Blender 建模与场景 | 17 | [`blender-scene-setup`](./skills/blender-scene-setup/SKILL.md) |
| 08 | Blender 动画与交付 | 18 | [`blender-asset-qa`](./skills/blender-asset-qa/SKILL.md) |
| 09 | Humanoit 角色制作 | 13 | [`humanoit`](./skills/humanoit/SKILL.md) |
| 10 | 机械制图与仿真 | 13 | [`engineering-drawing`](./skills/engineering-drawing/SKILL.md) |
| 11 | 游戏设计与核心系统 | 18 | [`prototype-fast`](./skills/prototype-fast/SKILL.md) |
| 12 | 游戏类型与素材 | 16 | [`tower-defense`](./skills/tower-defense/SKILL.md) |
| 13 | 网页游戏与发布检查 | 14 | [`web-game-playtest`](./skills/web-game-playtest/SKILL.md) |
| 14 | Unity 与 Unreal Engine | 17 | [`unity-navmesh`](./skills/unity-navmesh/SKILL.md) |
| 15 | Godot 开发 | 16 | [`godot-2d-movement`](./skills/godot-2d-movement/SKILL.md) |
| 16 | Roblox 与其他引擎 | 14 | [`roblox-studio-workflow`](./skills/roblox-studio-workflow/SKILL.md) |
| 17 | Azure 与模型部署 | 12 | [`azure-validate`](./skills/azure-validate/SKILL.md) |

## 分享范围

- 247 个独立目录共 257 项。10 个子技能跟随 `microsoft-foundry` 和 `solidworks-automation` 安装，内部层级要保留。
- 清单中 9 项标为「精简」，提供同名中文工作流程，未带原项目的完整脚本和示例。附录里的系统和插件入口不在安装目录中。
- 编辑器、图像和音频模型、MCP 连接、配对码、云端权限、API 密钥与商业软件许可需另备。不要把凭据放进仓库。
- 代码和素材的作者及许可请看各自目录的 LICENSE、NOTICE 与[来源说明](./来源与适配说明.txt)。下载后请先检查准备使用的指令与脚本。
- 本地核对了技能格式、项目识别、文件完整性和重复安装保护，未逐项运行外部服务。

更新于 2026-12-29。
