# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['game.py'],
    pathex=['C:/Users/Administrator/Documents/Codex/2026-12-12/15s-blender/work/explore/deps'],
    binaries=[],
    datas=[('data', 'data')],
    hiddenimports=['glcontext.wgl', 'moderngl.mgl'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='唐岛湾漫游·总馆南教精修版',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir='D:/唐岛湾漫游',
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['data/tide.ico'],
)

