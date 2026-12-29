# -*- mode: python ; coding: utf-8 -*-
# One directory keeps large static maps addressable without extracting them
# to the user's system drive on every launch.
from pathlib import Path
project = Path(SPECPATH)
a = Analysis(
    [str(project / 'game.py')],
    pathex=[str(project)],
    binaries=[],
    datas=[(str(project / 'data'), 'data')],
    hiddenimports=['glcontext.wgl', 'moderngl.mgl'],
    hookspath=[], hooksconfig={}, runtime_hooks=[],
    excludes=['PyInstaller', 'mapbox_earcut', 'playwright', 'numpy.testing',
              'shapely', 'matplotlib', 'scipy', 'tkinter', 'IPython', 'pytest',
              'pandas', 'torch', 'bpy'],
    noarchive=False, optimize=0,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True, name='唐岛湾漫游', debug=False,
    bootloader_ignore_signals=False, strip=False, upx=False,
    console=False, disable_windowed_traceback=False,
    icon=[str(project / 'data' / 'tide.ico')],
)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='桌面版')

