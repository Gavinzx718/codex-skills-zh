---
name: material-maker
description: "Material Maker 程序化材质、.ptex 节点编辑和无缝 PBR 贴图导出，适用于 Godot、Blender、游戏场景。Use for creating procedural materials from Material Maker graphs."
---

# Material Maker

先确认用户的 [Material Maker](https://github.com/RodZill4/material-maker) 版本。在工程副本中编辑可信 .ptex 的节点参数，保留图链接与端口，依据实际版本导出。

可选的 Windows 辅助脚本需 Python、Pillow 和独立的运行目录。将 MATERIAL_MAKER_HOME 指向同时含 godot48.exe 和 material_maker.exe 的兼容目录。用 python scripts/material.py INPUT.ptex NEW_DIR --target Blender 导出，支持 --size 512。缺少这一组合时用现有编辑器导出即可。

检查贴图尺寸、颜色通道、材质引用和可见图案，预期有纹理的图片若为纯色须复查。基础色使用 sRGB，粗糙度、金属度和法线按非色彩数据接入。
