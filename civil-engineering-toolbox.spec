# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

hidden_imports = (
    collect_submodules('controller')
    + collect_submodules('model')
    + collect_submodules('src')
    + [
        'cherrypy',
        'cheroot',
        'routes',
        'mako',
        'mako.cache',
        'mako.lookup',
    ]
)

a = Analysis(
    ['Main.py'],
    pathex=['.'],
    binaries=[],
    datas=[
        ('view', 'view'),
        ('static', 'static'),
    ],
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='CivilEngineeringToolbox',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
)
