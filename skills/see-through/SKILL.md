---
name: see-through
description: "See-through 单张动漫角色立绘自动拆分为可编辑分层 PSD，分离头发、眼睛、服装等部件，检查已有 PSD 或准备 Live2D 素材。Use for anime character layer decomposition and layered PSD inspection."
---

# See-through 立绘分层

使用有权处理的立绘，保留原图。先核对画布、遮挡和透明通道。脚本路径相对于本技能目录，实际文件参数用绝对路径。

- 已有 PSD 仅需装有 psd-tools 的 Python。用 python scripts/layers.py --inspect INPUT.psd 检查尺寸和像素层。
- 完整推理还需另备下方仓库和两组模型。将 SEE_THROUGH_HOME 设为源码根目录，SEE_THROUGH_MODELS 指向包含两个模型目录的上级目录。scripts/inference.txt 是 Windows x64、Python 3.12 的依赖记录，按接收方环境复核。scripts/nf4-files.json 列出匹配版本的文件尺寸。
- 用 python scripts/layers.py --check 检查。通过后，python scripts/layers.py --run INPUT.png --output NEW_DIR 写入新目录。默认 CPU 小样。不要在没有明确授权时下载模型或切换到 GPU。
- 打开结果，逐层查看头发、眼睛、面部和衣服，标明透明度边缘、遮挡关系及自动补全误差。

[上游推理代码](https://github.com/shitagaki-lab/see-through/tree/fc4440db7c076518e313f378e28b1504e9886a95) · [LayerDiff3D NF4](https://huggingface.co/24yearsold/seethroughv0.0.2_layerdiff3d_nf4) · [Marigold NF4](https://huggingface.co/24yearsold/seethroughv0.0.1_marigold_nf4)
