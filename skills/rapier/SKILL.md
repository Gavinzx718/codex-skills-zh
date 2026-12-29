---
name: rapier
description: "Rapier physics / Rapier 物理。Use for browser game rigid bodies, collisions, character movement, ground probes and Three.js integration with Rapier 2D or 3D."
---

# Rapier 与 Three.js
令 $G 指向含 web/node_modules 的项目根目录。需安装 three、@dimforge/rapier2d-compat 和 @dimforge/rapier3d-compat。运行 node scripts/physics.cjs $G 做同步测试。
1. 优先使用项目已有的依赖和锁文件。离线示例可使用 $G/web/node_modules/@dimforge/rapier2d-compat 或 rapier3d-compat 0.21.0 及 three 0.187.0。保留 LICENSE 和 dist 文件。浏览器按模块路径导入 dist/rapier.mjs 和 three/build/three.module.js 及其相对依赖，本地 HTTP 预览。
2. 先 await RAPIER.init()，再 new RAPIER.World(gravity)。以米为单位，固定 1/60 秒步长。每帧累积时间，限制补帧次数，动态物体读刚体位姿，运动学物体用下一步目标，避免同时更新两套坐标。
3. 位移取 body.translation()。3D 旋转按 x,y,z,w 同步到 mesh.quaternion，2D 用弧度。快速物体按需启用 CCD。换场移除事件、释放 world 和图形资源。
4. 检查自由落体、地面静止高度、连续碰撞、不同帧率的结果。测试脚本包含断言。

项目来源 https://github.com/dimforge/rapier
