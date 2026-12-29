---
name: blender-mcp
description: "通过 Blender MCP 在后台建模、查询场景、执行本地 bpy 操作、保存和导出模型。Use for Blender MCP workflows, scene queries or batch geometry creation."
---

# Blender MCP

1. 通过 [Blender MCP](https://github.com/ahujasid/mcp-for-blender) 核对插件、编辑器版本与授权连接。只操作指定场景的副本。
2. 先读取工具清单和场景信息，核对活动对象、单位与坐标系。只运行已检查过的本地脚本。逐项读取执行结果，检查变换、材质和几何范围。
3. 另存到新文件并回读，交付 .blend、指定格式和预览。没有 MCP 连接时可说明限制，使用已授权的本地 Blender 后台模式。
