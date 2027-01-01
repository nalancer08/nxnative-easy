#!/usr/bin/env python3
"""Read-only build advice and reversible cold storage for generated shader libraries."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import zlib
import sys
import tempfile

REPO = Path(__file__).resolve().parents[1]
TITLE = re.compile(r'[0-9A-F]{16}')
LIBRARY = re.compile(r'b-([0-9a-f]{12})\.img')
ARCHIVE = re.compile(r'(b-[0-9a-f]{12}\.img)\.(\d{1,12})\.([0-9a-f]{64})\.nxe-gz')
CHUNK = 2 << 20


def chain():
    header = (REPO / 'dm/gfx/nvn/dmsh_chain.h').read_text()
    match = re.search(r'^#define DMSH_CHAIN "([0-9a-f]{12})"$', header, re.MULTILINE)
    if match is None:
        raise ValueError('Missing or invalid DMSH_CHAIN in dmsh_chain.h')
    return match[1]


def library_tools():
    sys.path.insert(0, str(REPO / 'dm/tools'))
    import shader_lib
    return shader_lib


def available(path):
    return path.is_file() and not path.is_symlink() and path.stat().st_nlink == 1


def shader_folder(root, title, kind):
    if not TITLE.fullmatch(title) or kind not in ('cache', 'ios'):
        raise ValueError('Invalid shader destination')
    folder = root / (title + '_build') / 'shader' / kind
    if folder.resolve() != folder or not folder.is_dir():
        return None
    return folder


def stamped(path, title):
    # Never compress RomFS, app bundles, linked files or a partial generation.
    if not available(path) or not LIBRARY.fullmatch(path.name) or path.with_suffix('').exists():
        return False
    lib = library_tools()
    base = path.with_suffix('')
    try:
        stamp = lib.read_stamp(base)
        return (stamp.get('game') == title and bool(re.fullmatch('[a-f0-9]{12}', stamp.get('inputs', '')))
                and lib.has_library(base))
    except (ValueError, OSError, KeyError, IndexError):
        return False


def report(folder):
    root = folder.resolve(strict=True)
    items = []
    for work in sorted(root.glob('*_build')):
        title = work.name[:-6]
        if not TITLE.fullmatch(title):
            continue
        for kind in ('cache', 'ios'):
            directory = shader_folder(root, title, kind)
            if not directory:
                continue
            for path in sorted(directory.glob('b-*.img')):
                if stamped(path, title):
                    s = path.stat()
                    items.append([str(path.relative_to(root)), s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns])
    return dict(bytes=sum(item[3] for item in items), token=hashlib.sha256(json.dumps(items).encode()).hexdigest()), items


def stream(source, sink, limit):
    digest = hashlib.sha256()
    size = 0
    while block := source.read(CHUNK):
        size += len(block)
        if size > limit:
            raise ValueError('Shader cache exceeds recorded size')
        digest.update(block)
        if sink is not None:
            sink.write(block)
    if size != limit:
        raise ValueError('Incomplete shader cache')
    return digest.hexdigest()


def publish(tmp, destination, old, before):
    # No replacement of an existing file. On interruption either copy suffices.
    if not available(old) or old.resolve() != old or old.stat().st_ctime_ns != before.st_ctime_ns:
        raise ValueError('Cache changed while processing')
    os.link(tmp, destination)
    tmp.unlink()
    fd = os.open(destination.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
        current = old.lstat()
        if (current.st_dev, current.st_ino, current.st_size, current.st_mtime_ns) != (
                before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns):
            raise ValueError('Cache changed while processing')
        old.unlink()
        os.fsync(fd)
    finally:
        os.close(fd)


def compress(folder, token):
    # Called under the same per-game and per-checkout locks as preparation.
    root = folder.resolve(strict=True)
    preview, items = report(root)
    if not items or preview['token'] != token:
        raise ValueError('Review the updated inventory first')
    saved = 0
    for relative, device, inode, size, modified in items:
        path = root / relative
        before = path.lstat()
        if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (device, inode, size, modified):
            raise ValueError('Stale preview')
        with tempfile.TemporaryDirectory(prefix='.nxe-pack-', dir=path.parent) as stage:
            tmp = Path(stage) / 'archive'
            with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as src, tmp.open('xb') as raw:
                with gzip.GzipFile(fileobj=raw, mode='wb', compresslevel=3, mtime=0) as dst:
                    digest = stream(src, dst, size)
                raw.flush()
                os.fsync(raw.fileno())
            gain = size - tmp.stat().st_size
            if gain <= 0:
                continue
            with gzip.open(tmp, 'rb') as src:
                if stream(src, None, size) != digest:
                    raise ValueError('Compression check failed')
            publish(tmp, path.with_name(f'{path.name}.{size}.{digest}.nxe-gz'), path, before)
            saved += gain
    return saved


def restore(shader, generation, mac):
    """Expand only the generation the engine will actually read. Caller holds build_lock."""
    root = shader.parent.parent.resolve()
    title = shader.parent.name[:-6]
    if not TITLE.fullmatch(title) or shader != root / (title + '_build') / 'shader':
        return
    for kind in (('cache',) if mac else ('cache', 'ios')):
        folder = shader_folder(root, title, kind)
        if not folder:
            continue
        destination = folder / f'b-{generation}.img'
        if os.path.lexists(destination) or os.path.lexists(destination.with_suffix('')):
            continue
        matching = list(folder.glob(destination.name + '.*.nxe-gz'))
        if len(matching) != 1:
            continue
        path = matching[0]
        match = ARCHIVE.fullmatch(path.name)
        if not match or not available(path):
            continue
        before = path.lstat()
        size = int(match[2])
        if size > shutil.disk_usage(folder).free - (128 << 20):
            raise OSError('Free space to expand the compressed shader cache before preparing this game.')
        with tempfile.TemporaryDirectory(prefix='.nxe-unpack-', dir=folder) as stage:
            tmp = Path(stage) / destination.name
            try:
                with gzip.open(path, 'rb') as src, tmp.open('xb') as dst:
                    digest = stream(src, dst, size)
                    dst.flush()
                    os.fsync(dst.fileno())
                if digest != match[3] or not stamped(tmp, title):
                    raise ValueError('Invalid shader cache')
            except (gzip.BadGzipFile, EOFError, ValueError, zlib.error):
                # Leave the damaged file alone. An absent image invalidates
                # reuse in the engine and triggers a fresh build.
                print('Damaged graphics archive retained. Rebuilding affected shaders.', file=sys.stderr)
                continue
            publish(tmp, destination, path, before)


def advice(folder, title, target):
    root = folder.resolve(strict=True)
    if not TITLE.fullmatch(title) or target not in ('mac', 'ios'):
        raise ValueError('Unknown game or platform')
    generation = chain()
    kind = 'cache' if target == 'mac' else 'ios'
    current = shader_folder(root, title, kind)
    if not current:
        return 'missing'
    name = 'b-' + generation
    lib = current / name
    key = current.parent / ('mac-' + name + '.key') if target == 'mac' else current / (name + '.key')
    if not lib.is_dir() and not lib.with_suffix('.img').is_file():
        if any(ARCHIVE.fullmatch(p.name) and available(p) for p in current.glob(name + '.img.*.nxe-gz')):
            return 'compressed'
        return 'chain' if any(current.glob('b-*')) else 'missing'
    if not key.is_file() or key.is_symlink() or key.stat().st_size == 0:
        return 'incomplete'
    tools = library_tools()
    stamp = tools.read_stamp(lib)
    if not stamp.get('inputs') or stamp.get('game') != title or not tools.has_library(lib):
        return 'incomplete'
    if target == 'ios':
        shared = shader_folder(root, title, 'cache')
        if not shared or tools.read_stamp(shared / name) != stamp:
            return 'incomplete'
    profile = REPO / 'dm/games' / title
    if not profile.exists():
        profile = current.parent.parent / 'profile' / title
    for table in ('c1_full.tsv', 'cb_extent.tsv'):
        p = profile / table
        if not p.is_file():
            return 'tables'
        with p.open('rb') as f:
            head = tools.table_head(lib).encode()
            if not (f.readline(512).strip() + b" ").startswith(head + b" "):
                return 'tables'
    return 'candidate'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    cmd = parser.add_mutually_exclusive_group(required=True)
    cmd.add_argument('--plan', nargs=2)
    cmd.add_argument('--scan', action='store_true')
    cmd.add_argument('--compress')
    args = parser.parse_args()
    if args.plan:
        print(json.dumps(dict(plan=advice(args.folder, *args.plan))))
    elif args.scan:
        print(json.dumps(report(args.folder)[0]))
    else:
        from build_ios import build_lock
        with build_lock(args.folder):
            print(json.dumps(dict(saved=compress(args.folder, args.compress))))


if __name__ == '__main__':
    main()
