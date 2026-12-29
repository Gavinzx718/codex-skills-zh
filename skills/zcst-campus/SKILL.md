---
name: zcst-campus
description: 用 ayuanjc/zcst-campus 的 v251 校园底模、楼栋台账和照片资料制作或核对珠海科技学院（珠科）三维场景，适用于 Blender 局部精修、校园鸟瞰和网页漫游。
---

# 珠海科技学院校园建模

参考 [ayuanjc/zcst-campus](https://github.com/ayuanjc/zcst-campus) 和 [v251 交付附件](https://github.com/ayuanjc/zcst-campus/releases/tag/v251)。请使用自己提供的文件或查看对应发布页。

- `zcst_campus_draco.glb` 是作者发布的校园全景导出，约 135 MB。查看或局部编辑时，在 Blender 通过「文件 → 导入 → glTF 2.0」导入，在新 `.blend` 中保存修改。调整前核对模型导入后的对象名、实际范围和相机机位。
- `building-inventory.json` 有 92 条楼栋记录。先按 `name`、`official_alias` 和 OSM `source` 核对目标，再在模型里定位。博文楼在台账中的主名称为「第二教学楼」。把 `height_basis`、`levels_basis`、`footprint_basis` 和 `interior_basis` 用于区分外部资料、估算和现场实测。
- 做实景 1:1 复刻时，将 v251 作为差异对照。从校方总图、有尺度的图纸或正射影像定位楼角、道路和水体，再用校方航拍及多视角实拍核屋顶、楼层、窗列和入口。模型使用统一的米制坐标，按建筑记录来源、年代、尺寸依据和偏差。高度、立面和室内资料不足时，保留待核项，后续用竣工图或现场实测补齐。
- 优先查[校方校园风光](https://www.zcst.edu.cn/xyfg_4603/list.htm)的航拍和地标照片，以及[图书馆本馆简介](https://library.zcst.edu.cn/gk/list.htm)。简介确认图书馆共 8 层，v251 台账的 33.6 米是推算值。
- 只做浏览时可用仓库 `export/viewer.html`，压缩 GLB 放在同一目录，从本地 HTTP 服务打开。原页面从 unpkg 加载 Three.js 和 Draco 解码器。网页项目优先评估整校文件在目标设备上的下载时间和内存，再决定是否按区域拆分。
- 需要作者的集合组织、程序材质、灯光或渲染设置时，向作者取得 v251 `.blend`。Git 中的 `run_v251_pipeline.py` 依赖该工程、作者电脑上的绝对路径和其他资源。准备复现前，先对照 README、`.gitignore` 和脚本实际输入核对缺项。

标注底模来源为 `ayuanjc/zcst-campus v251`。仓库附 MIT 文本，发布派生作品时也要核对实际用到的 OSM、照片和卫星影像等素材的许可及署名要求。
