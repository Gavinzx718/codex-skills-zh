---
name: game-workshop
description: 使用本机「游戏工坊」离线制作 2D 像素特效、粒子动画、角色拖尾、逐帧 PNG、透明图集和 Godot 资源。适用于指定 Game Workshop、游戏工坊或按描述生成像素特效的请求。
---

# 游戏工坊

这是供 Codex 使用的本地适配。调用 [95276657ccc/game-workshop](https://github.com/95276657ccc/game-workshop/tree/c5f82a73bc89d0a9b6f494f7907569b9a06341db) 的两个命令行渲染器，无需安装 npm 包或启动网页服务。请单独准备上游项目，把 GAME_WORKSHOP_HOME 设置为它的根目录。

## 找到工具

在项目工作目录运行 PowerShell。使用 Node.js 24。把每次导出放在独立的新目录，两个渲染器都会替换同名文件。`vfx-gen` 按工具目录解析相对路径，`--out` 和 `--save` 必须用项目内的绝对路径。

```powershell
if (-not $env:GAME_WORKSHOP_HOME) { throw 'Set GAME_WORKSHOP_HOME first.' }
$root = $env:GAME_WORKSHOP_HOME
$cli = Join-Path $root 'tools/game-workshop/cli.cjs'
$vfx = Join-Path $root 'tools/vfx-gen'
$render = Join-Path $vfx 'tools/render.mjs'
$job = (New-Item -ItemType Directory -Path (Join-Path $PWD ('work/vfx-' + [guid]::NewGuid().ToString('N')))).FullName
```

## 选渲染器

**普通特效和现有角色动画**　用 `list` 搜中文关键词或英文 ID。先看 `inspect` 的参数、取值范围和单位。固定随机种子，每次只改与目标有关的参数。

```powershell
node $cli list frost-nova
node $cli inspect ice/frost-nova
node $cli render ice/frost-nova --options '{"palette":"ice","seed":12}' --out "$job/frost"
```

- 需要 Godot 包时在 `render` 或 `apply` 命令末尾加 `--godot`。图集超过 2400 万像素时，可减少帧数或选 `--godot-only`。
- 给已有动画加效果时，按 `$root/tools/game-workshop/README.md` 的 `apply` 示例创建项目 JSON，输入路径相对于该 JSON。PNG 帧列表和 PNG 图集只需 Node。单个图片文件可能还需 Python 3 和 Pillow，读取视频需 FFmpeg 和 ffprobe。只使用当前任务授权的本地素材。

**有特定形状或多阶段动作**　先查 `$vfx/recipes` 和对应 `fx` 模块的 `meta.params`。例如用「龙翔九天」测试星屑数量，保存可重放的配方。

```powershell
node $render --recipe recipes/nine-skies.recipe.json --opts '{"sparks":24}' --out "$job/dragon" --save "$job/dragon.recipe.json"
```

- 加 `--gif` 可生成预览。复现时用保存的配方绝对路径作为 `--recipe`，指定新输出目录。
- 需新增图形或运动轨迹时读 `$vfx/docs/需求到特效.md`，复制必要的 `vfx-gen` 文件到项目内开发。按时间顺序渲染有状态粒子。效果模块是可执行代码，只加载已检查的可信模块。

## 验收

核对 `sheet.png` 与 `sheet.json` 的帧数、播放时间、锚点和透明边缘，检查动作峰值、首尾及循环衔接。`vfx-gen` 还会输出 `metrics.json` 和逐帧 PNG。一次性淡出可保留透明尾帧，循环播放时需排查闪烁。交付图集和帧表，按需求附预览、参数或可复现的配方。使用附带素材时查看 `$root/ASSET-LICENSE.md`、`tools/game-workshop/THIRD-PARTY.md` 及相关署名，保留授权要求。
