"""Build from the app root after npm --prefix web run build."""
from pathlib import Path
import os
import sys
import PyInstaller.__main__

host_only = '--host-only' in sys.argv[1:]
args = [arg for arg in sys.argv[1:] if arg != '--host-only']
web = Path(args[0] if args else 'web/dist').resolve()
assert (web/'index.html').exists()
work = Path('.local/desktop-build/host' if host_only else '.local/desktop-build').resolve()
name = 'SCUT-Senior-Launcher' if host_only else 'SCUT-Senior'
dist = '.local/desktop-build/host-release' if host_only else '.local/desktop'
options = [
    '--onefile','--windowed','--noconfirm','--noupx','--name='+name,
    '--distpath='+dist,'--workpath='+str(work),'--specpath='+str(work),
    '--collect-submodules=uvicorn','--collect-data=jsonschema_specifications',
    '--collect-data=certifi','--hidden-import=scut_senior_api.main',
    '--hidden-import=tkinter.ttk','--hidden-import=tkinter.messagebox',
    '--hidden-import=uvicorn','--hidden-import=webbrowser',
]
for module in ('pytest','websockets','watchfiles','huggingface_hub'):
    options.append('--exclude-module='+module)
for src in ('api/migrations','packages/contracts/v1','resources/retrieval'):
    options.append('--add-data='+str(Path(src).resolve())+';'+src)
import json
store = Path('.local/corpus-store').resolve()
version = json.loads((store/'active.json').read_text(encoding='utf8'))['active_corpus_version']
assert Path(version).name == version and version.startswith('corpus-')
candidate = store/'candidates'/version
model = Path('.local/models/bge-small-zh-v1.5').resolve()
# A project host always uses the canonical external corpus and model; never bundle duplicate snapshots.
if not host_only:
    files = [store/'active.json', candidate/'metadata.json', candidate/'validation.json']
    lifecycle = candidate/'lifecycle.json'
    if lifecycle.is_file():
        files.append(lifecycle)
        # Bundle the single shared source asset tree, not another per-corpus copy.
        knowledge = Path('knowledge').resolve()
        visuals = sorted({knowledge/Path(name) for entry in json.loads(lifecycle.read_text(encoding='utf-8'))['sources'].values() for name in entry['files']['assets']})
        for file in visuals:
            assert file.is_file() and file.resolve().is_relative_to(knowledge)
            options.append('--add-data='+str(file)+';knowledge/'+str(file.parent.relative_to(knowledge)))
    for directory, suffix in [('courses','json'),('course-packs','json'),('vectors','db')]:
        files.extend((candidate/directory).glob('*.'+suffix))
    files.extend(model/name for name in ('model.onnx','tokenizer.json','config.json'))
    assert len(list((candidate/'vectors').glob('*.db'))) == len(list((candidate/'courses').glob('*.json'))) > 0
    for file in files:
        assert file.is_file() and file.resolve().is_relative_to(store.parent)
        options.append('--add-data='+str(file)+';'+str(file.parent.relative_to(store.parent)))
options += ['--collect-binaries=onnxruntime','--hidden-import=tokenizers','--hidden-import=numpy',
            '--hidden-import=onnxruntime','--hidden-import=winreg','--hidden-import=ctypes.wintypes']
options.append('--add-data='+str(web)+';web/dist')
options.append('--add-data='+str(Path(__file__).with_name('brand.png').resolve())+';desktop')
lib = Path(sys.base_prefix)/'Library/bin'
if lib.exists():
    os.environ['PATH']=str(lib)+os.pathsep+os.environ['PATH']
PyInstaller.__main__.run(options+[str(Path(__file__).with_name('launcher.py').resolve())])
