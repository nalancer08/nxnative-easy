#!/usr/bin/env python3
"""Build from this checkout and export an unsigned lightweight IPA in one command."""
import argparse
from contextlib import contextmanager
from contextlib import ExitStack
import hashlib
import tempfile
import fcntl
from datetime import datetime, timezone
import importlib.util
import json
import os
from pathlib import Path
from typing import Any
import plistlib
import re
import subprocess
import sys
import zipfile

REPO = Path(__file__).resolve().parents[1]


def preparation_stamp():
    release = json.loads((REPO / 'desktop/release.json').read_text())
    revision = subprocess.run(['git', '-C', str(REPO), 'rev-parse', 'HEAD'],
                              capture_output=True, text=True).stdout.strip()
    if not revision:
        source = REPO / 'SOURCE_REVISION'
        revision = source.read_text().strip() if source.is_file() else None
    return dict(easy_version=release['version'], easy_build=release['build'],
                source_revision=revision, prepared_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))


@contextmanager
def build_lock(game=None):
    # Coordinate generated checkout files and a game's caches across app versions.
    identities=[str(REPO)]
    if game is not None:identities.append('game:'+str(Path(game).resolve()))
    held=[]
    try:
        for identity in identities:
            digest=hashlib.sha256(identity.encode()).hexdigest()[:20]
            lock=open(Path(tempfile.gettempdir())/('nxnative-ios-'+digest+'.lock'),'a')
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError as error:
                lock.close()
                raise ValueError('Another build or cache operation is active; wait for it to finish.') from error
            held.append(lock)
        yield
    finally:
        for lock in reversed(held):fcntl.flock(lock,fcntl.LOCK_UN);lock.close()


def load_builder(package_metadata=None):
    spec = importlib.util.spec_from_file_location('nxnative_builder', REPO / 'scripts/build_ipa_from_nsp.py')
    assert spec is not None and spec.loader is not None
    builder: Any = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = builder
    spec.loader.exec_module(builder)
    # Our splitter and native transfer use directories; do not silently migrate
    # existing working games to upstream's image-only content format.
    builder.ROMFS_IMAGE = False
    # Easy's explicit cleanup preview owns deletion; preserve previous chains.
    builder.PRUNE_STALE_CHAINS = False
    # Restore only regenerable files for this target. Let the engine match
    # fingerprints, shared reflection, pulling support and compiler versions.
    from refresh_cache import restore
    original_shaders = builder.build_shaders

    def prepared_shaders(py, repo, sh, xlate, env, logs, g, pkg_key=None, mac=False, seen=None, pull=None):
        try:
            restore(sh, builder.chain_of(repo), mac)
        except (ValueError, OSError, EOFError) as error:
            raise builder.BuildError(str(error)) from error
        return original_shaders(py, repo, sh, xlate, env, logs, g, pkg_key, mac, seen, pull)
    builder.build_shaders = prepared_shaders
    # Preserve the venv executable path: resolving its symlink selects global Python.
    builder.TOOL_PATHS.insert(0, str(Path(sys.executable).parent))
    if os.environ.get('NXE_BUNDLED_TOOLS'):
        tools=Path(os.environ['NXE_BUNDLED_TOOLS'])
        builder.TOOL_PATHS[:0]=[str(tools/'bin')]
    if package_metadata is not None:
        metadata_spec = importlib.util.spec_from_file_location('nxnative_inspection', REPO/'scripts/inspect_game.py')
        assert metadata_spec is not None and metadata_spec.loader is not None
        metadata = importlib.util.module_from_spec(metadata_spec)
        metadata_spec.loader.exec_module(metadata)
        value = json.loads(Path(package_metadata).read_text())
        def checked_family(folder, from_package=None, from_contents=None, want=None):
            application,family = metadata.family_from_metadata(folder, value)
            if want is not None and want != application:
                raise ValueError('Requested game differs from the verified metadata.')
            return application,family
        builder.scan_nsps = checked_family
    return builder


def verify_ipa(path):
    from split_ipa import validate_entries, removed_signature
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        validate_entries(entries)
        if any(removed_signature(e.filename) for e in entries):
            raise ValueError('Expected an unsigned IPA, but signing resources were found.')
        roots = [e.filename for e in entries if e.filename.startswith('Payload/')
                 and len(e.filename.split('/')) == 3 and e.filename.endswith('.app/Info.plist')]
        if len(roots) != 1:
            raise ValueError('Expected a single app Info.plist.')
        info = plistlib.loads(archive.read(roots[0]))
        executable = info.get('CFBundleExecutable')
        prefix = roots[0][:-len('Info.plist')]
        if not isinstance(executable, str) or '/' in executable or '\\' in executable or prefix+executable not in archive.namelist():
            raise ValueError('Missing or invalid app executable.')
        return info


def choose_keys_folder():
    result=subprocess.run(['/usr/bin/osascript','-e',
        'POSIX path of (choose folder with prompt "Select your own folder containing prod.keys")'],
        capture_output=True,text=True,check=True)
    return Path(result.stdout.rstrip('\n'))


def select_keys(args):
    # Never silently discover keys next to a game or in a bundled/default location.
    folder=args.keys_folder
    if args.keys is not None:
        keys=args.keys.expanduser()
    else:
        folder=folder if folder is not None else choose_keys_folder()
        keys=folder.expanduser()/'prod.keys'
    resolved=keys.resolve()
    if REPO==resolved or REPO in resolved.parents:
        raise ValueError('Select your own keys outside the source repository.')
    if not resolved.is_file() or not resolved.stat().st_size:
        raise ValueError('The selected folder must contain your own readable prod.keys.')
    return resolved


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('game_dir', nargs='?', type=Path, help='folder containing one game and its updates')
    keys=p.add_mutually_exclusive_group()
    keys.add_argument('--keys-folder',type=Path,help='explicit external folder containing your own prod.keys')
    keys.add_argument('-k','--keys',type=Path,help='explicit path to your own prod.keys (legacy CLI option)')
    p.add_argument('-l', '--language', help='first build defaults to es-419; later builds retain identity settings')
    p.add_argument('--bundle-id', help='use the SAME effective identifier when updating an installed app')
    p.add_argument('--app-name')
    p.add_argument('--export-dir',type=Path,help='destination parent; creates a named game/platform folder and replaces only verified managed exports')
    p.add_argument('--package-metadata',type=Path,help='verified preflight metadata; changed inputs are rejected')
    p.add_argument('--package', help='explicit game update, such as v327680')
    p.add_argument('--gpu', help='pipeline archive target; first build defaults to none')
    p.add_argument('--show-fps', action=argparse.BooleanOptionalAction, default=None, help='retain FPS display choice across builds')
    p.add_argument('--app-only', action='store_true', help='rebuild app from existing valid caches, without keys or re-extraction')
    p.add_argument('--full-only', action='store_true', help='keep full IPA without exporting RomFS')
    p.add_argument('--dry-run', action='store_true', help='show configuration without keys, builds or dependency installation')
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    if args.game_dir is None:
        if sys.platform != 'darwin':
            raise ValueError('Provide a game folder.')
        result = subprocess.run(['/usr/bin/osascript', '-e',
            'POSIX path of (choose folder with prompt "Select the folder containing one game")'],
            capture_output=True, text=True, check=True)
        args.game_dir = Path(result.stdout.rstrip('\n'))
    game = args.game_dir.expanduser().resolve(strict=True)
    if not game.is_dir():
        raise ValueError('Game folder is not a directory.')
    # Keep game data and credentials out of the source checkout.
    if game == REPO or REPO in game.parents:
        raise ValueError('Keep game folders outside the source repository.')
    packages = [p for p in game.iterdir() if p.is_file() and p.suffix.lower() in {'.nsp','.xci','.nsz','.xcz'}]
    if not packages:
        raise ValueError('No NSP/XCI/NSZ/XCZ files directly in this game folder.')
    previous = None
    if args.app_only:
        archives = sorted(game.glob('*.ipa'),key=lambda p:p.stat().st_mtime,reverse=True)
        if archives: previous = verify_ipa(archives[0])
    state_path = game / 'nxnative-ios.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if not isinstance(state, dict) or state.get('schema',1) != 1:
        raise ValueError('Unsupported nxnative-ios.json; preserve it and check its format.')
    if not state and previous:
        state = {'bundle_id':previous['CFBundleIdentifier'],'app_name':previous.get('CFBundleDisplayName'),
                 'language':previous.get('DMLanguage','es-419'),'gpu':'none'}
    settings = {}
    for key, default in [('language','es-419'),('gpu','none'),('bundle_id',None),('app_name',None)]:
        value = getattr(args,key) if getattr(args,key) is not None else state.get(key,default)
        if value is not None and (not isinstance(value,str) or not value.strip()):
            raise ValueError('Invalid saved setting: '+key)
        settings[key] = value
    settings['show_fps'] = args.show_fps if args.show_fps is not None else state.get('show_fps',str((previous or {}).get('DMShowFPS','YES')).lower() in {'yes','1','true'})
    if not isinstance(settings['show_fps'],bool): raise ValueError('Invalid saved show_fps setting.')
    old_id = state.get('bundle_id')
    if old_id and settings['bundle_id'] != old_id:
        raise ValueError('Bundle ID differs from the previous build. Use a separate game folder for a separate app.')
    output = game / 'Game.ipa'  # Dry-run display only; real builds use isolated staging.
    command = [str(game), '--platform','ios','--team-id','0000000000',
               '--gpu',settings['gpu'],'-l',settings['language'],'--progress',os.environ.get('NXE_PROGRESS','lines'),'-o',str(output)]
    for key in ['bundle_id','app_name']:
        if settings[key]: command += ['--'+key.replace('_','-'), settings[key]]
    command += ['--show-fps' if settings['show_fps'] else '--no-show-fps']
    if args.package: command += ['--package',args.package]
    revision = preparation_stamp()['source_revision'] or 'downloaded-source'
    print('Source checkout:',REPO,flush=True)
    print('Source revision:',revision,flush=True)
    print('Output:',output,flush=True)
    print('Settings:',json.dumps(settings),flush=True)
    if args.dry_run:
        print('Dry run: no build, no key access, no data changes.')
        return 0
    if sys.platform != 'darwin': raise ValueError('Builds require macOS and Xcode.')
    from game_export import export_location, staging, publish
    with build_lock(game), ExitStack() as exports:
        export_folder,export_name,export_parent=export_location(game,'ios',{'CFBundleDisplayName':settings['app_name'] or game.name},args.export_dir,state)
        stage=exports.enter_context(staging(export_folder))
        output=stage/'package-full.ipa'
        command[command.index('-o')+1]=str(output)
        if args.app_only:
            works = [p for p in game.glob('*_build') if re.fullmatch(r'[0-9a-fA-F]{16}_build',p.name)]
            if len(works)!=1: raise ValueError('App-only needs exactly one existing title build directory.')
            work=works[0]; title=work.name[:-6]
            versions=[p for p in work.glob('patched_v*') if p.is_dir() and re.fullmatch(r'patched_v[0-9]+',p.name)]
            package=args.package or ('v'+str(max(int(p.name[9:]) for p in versions)) if versions else None)
            if not package or not re.fullmatch(r'v[0-9]+',package): raise ValueError('No valid cached package found.')
            env=dict(os.environ, GAME=title, W=str(work/'ipa'), PATCHED=str(work/('patched_'+package)),
                     ROMFS=str(work/'extract'/package/'RomFS'), MSL_IOS=str(work/'shader/ios'),
                     FONT_PY=sys.executable, DM_TEAM_ID='0000000000',DM_PSO_GPUS=settings['gpu'],
                     DM_LANG=settings['language'],DM_SHOW_FPS='1' if settings['show_fps'] else '0',
                     PATH=os.pathsep.join([str(Path(sys.executable).parent),'/opt/homebrew/bin',os.environ.get('PATH','')]))
            derived=work/'profile'/title
            if derived.is_dir(): env['DM_GAMES_DIR']=str(derived.parent)
            else: env.pop('DM_GAMES_DIR',None)
            for setting,variable in [('bundle_id','DM_BUNDLE_ID'),('app_name','DM_DISPLAY_NAME')]:
                if settings[setting]: env[variable]=settings[setting]
            subprocess.run(['bash',str(REPO/'dm/ios/tools/build_ipa.sh'),str(output)],cwd=REPO,env=env,check=True)
        else:
            keys = select_keys(args)
            if any(p.suffix.lower() in {'.nsz','.xcz'} for p in packages) and not __import__('importlib.util',fromlist=['find_spec']).find_spec('nsz'):
                subprocess.run([sys.executable,'-m','pip','install','nsz'],check=True)
            builder = load_builder(args.package_metadata) if args.package_metadata else load_builder()
            code = builder.cli(command + ['-k',str(keys)])
            if code: return code
        info = verify_ipa(output)
        actual_id = info['CFBundleIdentifier']
        if old_id and actual_id != old_id: raise ValueError('Built bundle ID changed unexpectedly; do not install.')
        if state.get('title_id') and state['title_id'] != info.get('DMTitleID'):
            raise ValueError('Title ID changed. Keep the existing installation and use a separate game folder.')
        settings['bundle_id'] = actual_id
        from split_ipa import split_ipa
        if os.environ.get('NXE_PROGRESS')=='json' and not args.full_only:
            print(json.dumps({'ev':'stage','name':'Export lightweight IPA','step':'Separating game data','k':0,'n':0}),flush=True)
        # Use the game's real display name, without changing its signed identity.
        title_info=dict(info)
        title_info.setdefault('CFBundleDisplayName',settings['app_name'] or info.get('CFBundleName') or game.name)
        named_folder,export_name,export_parent=export_location(game,'ios',title_info,args.export_dir,state)
        if named_folder != export_folder:
            named_folder.parent.mkdir(parents=True,exist_ok=True)
            export_folder=named_folder
        ipa_name=export_name+'.ipa'
        if args.full_only:
            output.rename(stage/ipa_name)
        else:
            light=split_ipa(output,output_folder=stage/'split',ipa_name=ipa_name,data_folder='Datos/romfs',instructions=False)
            (light/ipa_name).rename(stage/ipa_name)
            (light/'Datos').rename(stage/'Datos')
            light.rmdir()
            output.unlink()  # Only this run's verified, redundant full IPA.
        output.with_name(output.name+'.idx').unlink(missing_ok=True)
        record = dict(schema=1, **settings, title_id=info.get('DMTitleID'), version=info.get('CFBundleShortVersionString'), save_continuity=info.get('DMEasySaveContinuity', 0),
                      **preparation_stamp(), light_ipa=None if args.full_only else str(export_folder/ipa_name), packaging="full" if args.full_only else "split", full_ipa=str(export_folder/ipa_name) if args.full_only else None, light_dir=None if args.full_only else str(export_folder), romfs_path=None if args.full_only else str(export_folder/'Datos/romfs'), export_folder=str(export_folder),export_parent=str(export_parent))
        publish(game,'ios',stage,export_folder,info,record)
        print('Game export:',export_folder,flush=True)
        print('Build complete. Install over the existing app using the same personal account and effective bundle ID.')
        print('The game is not installed or signed by this script. Keep the existing app Documents and saves.')
        return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130) from None
    except (OSError,ValueError,subprocess.SubprocessError,zipfile.BadZipFile) as error:
        print('Error:',error,file=sys.stderr)
        raise SystemExit(1) from error
