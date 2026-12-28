"""Build from the app root after npm --prefix web run build."""
from hashlib import file_digest
from pathlib import Path
import os
import sys
import PyInstaller.__main__
from splash_build import ART

host_only = '--host-only' in sys.argv[1:]
args = [arg for arg in sys.argv[1:] if arg not in {'--host-only', '--hybrid-v3'}]
release_manifest = None
if '--release-manifest' in args:
    index = args.index('--release-manifest')
    release_manifest = Path(args[index + 1]).resolve()
    del args[index:index + 2]
web = Path(args[0] if args else 'web/dist').resolve()
assert (web/'index.html').exists()
# The browser and Windows resources must carry the same approved application icon.
# Fail instead of building an EXE with a stale frontend icon.
icon = Path('web/public/app-icon.ico').resolve()
assert icon.is_file() and (web/'app-icon.ico').read_bytes() == icon.read_bytes()
assert (web/'app-icon.png').read_bytes() == Path('web/public/app-icon.png').read_bytes()
for filename in ('social-github.png', 'social-bilibili.png'):
    assert (web/filename).read_bytes() == (Path('web/public')/filename).read_bytes()
work = Path('.local/desktop-build/host' if host_only else '.local/desktop-build').resolve()
name = 'SCUT-Senior-Harness-Launcher' if host_only else 'SCUT-Senior-Harness-BYOK'
dist = '.local/desktop-build/host-release' if host_only else '.local/desktop'
options = [
    '--onefile','--windowed','--noconfirm','--noupx','--name='+name,
    '--icon='+str(icon),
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
active_manifest = release_manifest or store/'active.json'
assert active_manifest.name == 'active.json' and active_manifest.is_file()
version = json.loads(active_manifest.read_text(encoding='utf8'))['active_corpus_version']
assert Path(version).name == version and version.startswith('corpus-')
candidate = store/'candidates'/version
model = Path('.local/models/bge-small-zh-v1.5').resolve()
# A project host always uses the canonical external corpus and model; never bundle duplicate snapshots.
if not host_only:
    # Permit packaging a verified release pointer without changing the live host.
    options.append('--add-data='+str(active_manifest)+';corpus-store')
    files = [candidate/'metadata.json', candidate/'validation.json']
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
    reranker = store.parent / 'models/bge-reranker-base'
    notices = Path('resources/retrieval/bge-reranker-base').resolve()
    manifest = json.loads((notices / 'manifest.json').read_text(encoding='utf-8'))
    for filename, expected in manifest['sha256'].items():
        asset = reranker / filename
        if not asset.is_file():
            raise FileNotFoundError(f'缺少完整桌面包所需的模型文件 {asset}')
        with asset.open('rb') as handle:
            if file_digest(handle, 'sha256').hexdigest() != expected:
                raise ValueError(f'重排模型文件校验失败 {asset}')
        files.append(asset)
    for filename in ('LICENSE', 'manifest.json'):
        notice = notices / filename
        if not notice.is_file():
            raise FileNotFoundError(notice)
        options.append('--add-data=' + str(notice) + ';models/bge-reranker-base')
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
options.extend(['--splash=' + str(ART / 'atmosphere.png'), '--splash-center=primary'])
entry = Path(__file__).with_name('launcher.py').resolve()
invocation = PyInstaller.__main__.generate_parser().parse_args(options + [str(entry)])
spec = Path(PyInstaller.__main__.run_makespec(**vars(invocation)))
# Keep Analysis and EXE options generated by PyInstaller. Swap only the
# default image-only Splash target for the custom scene before building.
source = spec.read_text(encoding='utf-8')
anchor = 'splash = Splash('
if source.count(anchor) != 1:
    raise RuntimeError('Unexpected PyInstaller splash spec format')
spec.write_text(source.replace(anchor, 'from splash_build import HarnessSplash\n\nsplash = HarnessSplash('),
                encoding='utf-8')
PyInstaller.__main__.run(['--noconfirm', '--distpath=' + dist, '--workpath=' + str(work), str(spec)])
