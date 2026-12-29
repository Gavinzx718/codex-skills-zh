---
name: kawaii-physics
description: 在 Unreal Engine 动画蓝图中接入、调试 Kawaii Physics（KawaiiPhysics），检查头发、裙摆、挂件的骨链摆动、碰撞与穿模，或离线分析该插件的 JSONL 运动记录。适用于 UE 插件和工具集。
---

# Kawaii Physics

本机 Codex 适配。上游的 `KawaiiPhysicsSetupSkill` 在 UE 编辑器内注册，完整指引在插件的 `Content/Python/kawaii_physics_toolset/skills/kawaii_physics_setup.py` 中，按需阅读 `_INSTRUCTIONS` 字符串。不要在系统 Python 里导入依赖 `unreal` 的编辑器模块。

## 选择入口

- 从 [上游项目](https://github.com/pafuhana1213/KawaiiPhysics) 核对插件版本。使用离线脚本时，先将 KAWAII_PHYSICS_HOME 指向含 KawaiiPhysics.uplugin 的插件目录。
- 若需要安装到指定项目，读取其 `.uproject` 的 EngineAssociation 和 Plugins，检查项目及引擎的既有副本与版本。已安装的项目优先使用项目版本。蓝图项目可选匹配版本的[官方发行包](https://github.com/pafuhana1213/KawaiiPhysics/releases)，源码副本需要匹配的 UE C++ 构建工具。仅在明确要安装的项目里创建 `Plugins/KawaiiPhysics`，保留已有副本和修改。重开工程后检查模块报错、节点能否添加和编译结果。
- UE 5.8+ 的 Python 工具集依赖 ToolsetRegistry。按[上游操作说明](https://github.com/pafuhana1213/KawaiiPhysics#mcp-experimental)核对 Python、Unreal MCP 和工具集是否正常注册。连接前确认是用户选定的本机项目。只调用实际列出的工具。没有编辑器时仍可核查工程、分析记录或给出精确的节点步骤。

## 角色调校

1. 先记录动画蓝图、骨骼、参考姿势与原参数。确认实际播放的实例及是否存在后处理蓝图。核对输入姿势和节点连接。每个部位独立标记。RootBone 由原动画驱动，模拟应用于其子链。用 ExcludeBones 排除无关分支，独立末端骨骼检查 DummyBoneLength。
2. 先校准碰撞体。偏移以 DrivingBone 局部空间为准，胶囊轴是局部 Z。确认碰撞半径、初始位置、预热和重置后再分别调整阻尼、刚度和重力。结构风力走外力专用接口。已有节点绑定的函数图不要删除重建。
3. 用同一动作、帧率、预热和角色朝向复测静止、转身与急停。逐项对比旧版，编译并检查消息。记录跟随延迟、过冲和穿透。骨链距离只衡量代理骨骼，网格穿模还要看多角度画面。

## 离线验证

对上游记录器导出的版本 1 JSONL，在 PowerShell 运行下列命令。替换输入路径。单份记录时省去 `--baseline` 及其参数。

```powershell
$metrics = Join-Path $env:KAWAII_PHYSICS_HOME 'Content/Python/kawaii_physics_toolset/motion_metrics.py'
python -B $metrics 'new.jsonl' --baseline 'old.jsonl'
```
