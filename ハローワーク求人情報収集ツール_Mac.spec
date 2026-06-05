# -*- mode: python ; coding: utf-8 -*-
import certifi
import os

CA_BUNDLE = certifi.where()

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        (CA_BUNDLE, 'certifi'),
    ],
    hiddenimports=[
        'lxml',
        'lxml._elementpath',
        'lxml.etree',
        'bs4',
        'requests',
        'requests.adapters',
        'requests.auth',
        'requests.cookies',
        'requests.exceptions',
        'requests.packages.urllib3',
        'urllib3',
        'urllib3.util.retry',
        'certifi',
        'openpyxl',
        'openpyxl.styles',
        'openpyxl.utils',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'numpy', 'pandas', 'scipy', 'matplotlib', 'PIL', 'Pillow',
        'PyQt5', 'PyQt6', 'PySide2', 'PySide6',
        'wx', 'gi', 'gtk',
        'IPython', 'jupyter',
        'test', 'unittest',
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

# onedir mode: macOS .app には onedir が必須（onefile は macOS セキュリティと非互換）
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='HelloWorkJobScraper',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='HelloWorkJobScraper',
)

app = BUNDLE(
    coll,
    name='ハローワーク求人情報収集ツール.app',
    icon=None,
    bundle_identifier='com.hellowork.jobscraper',
    info_plist={
        'CFBundleShortVersionString': '1.2.0',
        'CFBundleVersion': '1.2.0',
        'NSHighResolutionCapable': True,
        'LSBackgroundOnly': False,
        'CFBundleName': 'ハローワーク求人情報収集ツール',
        'CFBundleDisplayName': 'ハローワーク求人情報収集ツール',
        'LSEnvironment': {
            'LANG': 'ja_JP.UTF-8',
        },
    },
)
