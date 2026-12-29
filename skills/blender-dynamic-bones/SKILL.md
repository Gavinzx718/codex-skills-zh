---
name: blender-dynamic-bones
description: 在 Blender 中用 Dynamic Bones（XPBD 骨骼动力学）为发梢、裙摆、飘带、链条和吊坠设置随动、碰撞与烘焙。用于检查现有模拟组、调整摆动、比较实时解算与动作副本。UE 的 Kawaii Physics 请使用 kawaii-physics。
---

# Blender Dynamic Bones

## 在本机运行

使用 [塑料水手的 1.12.0 原包](https://github.com/suliaosuiss/XPBD-Skeletal-Dynamics-Plugin-for-blender-5.3/blob/743ecf5bc1a9611e56b54fc290e8353ce5a3ebd2/Dynamic_Bones_1.12.0_Blender53.zip)。上游标注 Blender 5.3.0，禁止转售。请提前准备与 Blender 版本匹配、已启用插件的独立配置。BLENDER_EXE 指向程序，DYNAMIC_BONES_PROFILE 指向包含 config 和 scripts 的独立配置目录。

在当前技能目录用 PowerShell 调用。脚本只给子进程设置 Blender 的用户路径，离线启动并关闭工程内脚本自动执行。启动时不要加 `--factory-startup`，否则会略过该配置。

```powershell
$py = (Get-Command python -CommandType Application).Source
& $py -I -B scripts/run.py --check
& $py -I -B scripts/run.py --blend $inputCopy --check
& $py -I -B scripts/run.py --blend $inputCopy --script $trustedScript -- $newOutput
```

检查输出的 `DYNAMIC_BONES` 行，确认插件版本、面板、骨架、缺失骨骼、模拟组和烘焙动作。需要人工操作时用 `--ui` 代替 `--check`，在三维视图按 N，选 Dynamic Bones。请在自己的配置内核对插件源文件。

## 模拟与回读

1. 在工程副本中保留原动作、帧率和现有约束。先检查连续关节、骨长、缩放、IK、活动约束、旋转驱动器和已有组。让原动画驱动父级。遇到冲突时优先建辅助骨链，避免解除原绑定。
2. 复用已有的 `db = bpy.context.scene.dynamic_bones` 和 `db.groups`。新建单链时在姿态模式仅选目标骨骼，设 `db.method='POSE'`、`db.structure='CHAIN'`，再按用途设 `db.category` 为 `HAIR`、`RIBBON`、`CHAIN`、`CHARM` 或 `SKIRT` 等，调用 `bpy.ops.dynamic_bones.manage(action='ADD')`。增删组后重新取 `g = db.groups[db.index]`，旧引用可能失效。检查每个操作返回 `{'FINISHED'}`。
3. 固定吊坠使用独立物体，将原点放在挂点，再设置 `g.payload_obj`、`g.payload_mass`、`g.payload_snap`，调用 `manage(action='PAYLOAD_ADD')`。宽裙或多列网格先检查列顺序、闭环和支撑体，核实碰撞对象已参与该组。按同一段动作比较阻尼、刚度、惯性与末端负载，每次只改一项。
4. 后台测试用 `db.live=True`，从起始帧逐帧 `scene.frame_set(f)`，更新视图层，核对 `dynamic_bones.runtime.session(scene).frame == f`，记录求值后的世界坐标。跳帧结果不能代表连续解算。预览时检查急停、反向和余摆，检查穿模要看变形后的网格。
5. 输出前用 `bpy.ops.dynamic_bones.bake(current=True)` 仅烘焙所选组，检查动作副本和原始动作，另存新文件。重新打开比较关键帧和末端轨迹。需要改动已烘焙的组时，先核对其动作与槽位，再在副本上 `bpy.ops.dynamic_bones.manage(action='RETURN')`。未验证的实时效果先烘焙再渲染。
