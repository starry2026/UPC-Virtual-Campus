# 中国石油大学（华东）唐岛湾校园漫游

个人制作的校园三维场景，部分建筑及室内为近似还原。

## 直接体验

从 Releases 下载 Windows EXE 或单文件 Three.js HTML，二选一即可。后者使用支持 WebGL 2 的浏览器打开。操作见 [使用说明](使用说明.txt)。说明中提到的测试录像与历史对照目录未随仓库分发。

## 源码运行

在仓库根目录使用 Python 虚拟环境执行以下命令。

    python -m pip install -r requirements.txt
    python game.py

保留 data 和 webassets 目录结构。使用 WASD 移动，鼠标转向，Esc 暂停。

## 编辑与构建

Releases 中的 .blend 为可编辑场景。需要原始几何缓存和历史编辑脚本时，将 Editor-extras.zip 解压到仓库根目录。world-source.npz 可由 geometry.py 生成，正常漫游不需要。历史脚本可能依赖作者本地路径，部分会覆盖文件，请在副本中使用。

## 素材来源

参见 licenses、data/orbit/credits.txt、data/pbr/sources.txt、data/pbr/three-license.txt 和 data/steps/sources.txt。第三方资源及标识的权利归各自权利人所有。

## 使用许可

- 本项目原创程序代码（含着色器代码和编辑脚本）使用 [GPL-3.0-only](LICENSE)。分发修改后的程序时，请按协议提供对应源码并保留许可声明。
- 作者享有权利的原创校园模型、贴图和美术作品使用 [CC BY-NC-SA 4.0](LICENSE-ASSETS.txt)。允许非商业使用和改编。分享时请注明项目名称和作者、链接到本仓库及协议，并标明改动。公开分享改编作品时应沿用相同或兼容的许可。
- 第三方代码、素材、学校及实验室标识不在以上授权范围内。请保留 [天空与影像署名](data/orbit/credits.txt)、[材质来源](data/pbr/sources.txt)、[脚步音效来源](data/steps/sources.txt) 和 [Three.js 许可](data/pbr/three-license.txt)。打包版中的不同组成部分分别适用相应条款。本项目为个人作品，与学校官方无隶属关系。
