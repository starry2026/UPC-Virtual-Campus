# 中国石油大学（华东）唐岛湾校园漫游

从南教的连排课桌走到讲台，从荟萃苑的取餐窗口走到回收区，也可以沿着东馆大楼梯上二层，回望中庭。校园内有 78 处楼宇及附属空间、353 个可切换楼层。校外补充了北门商业街、石油大学站 D 口和 318 栋周边建筑的外观。

## 下载空间重构版 v1.1.0

| 版本 | 运行方法 |
| --- | --- |
| [Windows x64](https://github.com/starry2026/UPC-Virtual-Campus/releases/download/v1.1.0/UPC-Windows-x64-v1.1.0.zip) | 解压整个 ZIP，打开 `桌面版/唐岛湾漫游.exe`。保留旁边的 `_internal` 文件夹 |
| [离线网页版](https://github.com/starry2026/UPC-Virtual-Campus/releases/download/v1.1.0/UPC-Web-v1.1.0.html) | 下载后用 64 位 Chrome 或 Edge 打开，首次加载需要解压模型。浏览器需支持 WebGL 2 |
| [轻量预览和新旧对比](https://github.com/starry2026/UPC-Virtual-Campus/releases/download/v1.1.0/UPC-Preview-v1.1.0.html) | 单独打开就能看 68 个视角、11 组对比和 24 张楼层图。和完整版网页放在同一目录，可直接跳到对应地点 |
| [Blender 工程](https://github.com/starry2026/UPC-Virtual-Campus/releases/download/v1.1.0/UPC-Blender-v1.1.0.zip) | 解压后按同目录的楼层索引切换室内帧。使用 Blender 5.3.1 制作并验证 |

[版本说明和校验值](https://github.com/starry2026/UPC-Virtual-Campus/releases/tag/v1.1.0) · [操作说明](使用说明.txt) · [建模依据](建模依据.md) · [构建和测试](构建与验证.md)

按 **Y** 直达 51 个室内地点和 12 个校外视角。按 **/** 打开楼宇目录，**WASD** 移动，**Enter** 进楼或查看楼层图，**PgUp / PgDn** 换层，**Backspace** 引导出楼，**X** 换天空，**9** 换天气。

## 漫游画面

| 南教公共教室 | 荟萃苑大众餐厅 |
| --- | --- |
| ![南教公共教室](docs/lecture.jpg) | ![荟萃苑大众餐厅](docs/canteen.jpg) |
| **图书馆东馆中庭** | **五人间混合床位** |
| ![图书馆东馆](docs/library.jpg) | ![五人间](docs/dorm.jpg) |
| **游泳馆比赛池** | **北门商业街** |
| ![游泳馆比赛池](docs/pool.jpg) | ![北门商业街](docs/street.jpg) |

以上均为游戏画面。项目为个人制作，部分楼层、房型、容量及店铺根据公开图文和旧模型推定，仅供漫游体验。此版本的天空、天气和校园基底沿用 [v1.0.0](https://github.com/starry2026/UPC-Virtual-Campus/releases/tag/v1.0.0)。

## 从源码运行

完整源码目录中已包含本版生成的 `data/inside` 和 `data/district`，在 Windows 64 位、Python 3.12 的虚拟环境中执行下列命令。

    python -m pip install -r requirements.txt
    python game.py

保留 `data` 和 `webassets` 的原有目录层级。历史编辑脚本和旧版几何缓存见 [首版附件](https://github.com/starry2026/UPC-Virtual-Campus/releases/tag/v1.0.0)。运行新版无需下载旧附件。

## 数据结构

- `roomcatalog.py` 用米制坐标登记楼宇、层高和门位。`roomplans.py`、`campus_spaces.py` 及不同建筑的建模模块生成楼层和家具。`campus_tour.py` 给出精选视角。
- `data/inside/manifest.json` 同时供桌面、浏览器和 Blender 使用。`rooms` 是位置索引，`areas` 是导航范围，`blocks` 和实际构件决定可行走空间。点击同一食堂的不同分区不会生成隔墙。
- `data/district` 独立保存校外轮廓、网格、地面接续与来源。新增地理数据采用 [GlobalBuildingAtlas](https://github.com/zhu-xlab/GlobalBuildingAtlas) 的非商业数据子集，详见 [作者、来源及修改记录](data/district/credits.txt)。

## 素材来源

参见 [街区来源](data/district/credits.txt)、licenses、data/orbit/credits.txt、data/pbr/sources.txt、data/pbr/three-license.txt 和 data/steps/sources.txt。第三方资源及标识的权利归各自权利人所有。

## 使用许可

- 本项目原创程序代码（含着色器代码和编辑脚本）使用 [GPL-3.0-only](LICENSE)。分发修改后的程序时，请按协议提供对应源码并保留许可声明。
- 作者享有权利的原创校园模型、贴图和美术作品使用 [CC BY-NC-SA 4.0](LICENSE-ASSETS.txt)。允许非商业使用和改编。分享时请注明项目名称和作者、链接到本仓库及协议，并标明改动。公开分享改编作品时应沿用相同或兼容的许可。
- 第三方代码、素材、学校及实验室标识不在以上授权范围内。请保留 [天空与影像署名](data/orbit/credits.txt)、[材质来源](data/pbr/sources.txt)、[脚步音效来源](data/steps/sources.txt) 和 [Three.js 许可](data/pbr/three-license.txt)。打包版中的不同组成部分分别适用相应条款。本项目为个人作品，与学校官方无隶属关系。
