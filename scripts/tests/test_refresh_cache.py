"""Use the engine image reader with synthetic shader payloads only."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import refresh_cache as cache

TITLE = '010000000000ABCD'


class Graphics(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.game = Path(tmp.name).resolve()
        self.shader = self.game / (TITLE + '_build') / 'shader'
        self.name = 'b-' + cache.chain()
        self.lib = cache.library_tools()
        self.files = {'inputs.tsv': f'game\t{TITLE}\ninputs\t123456789abc\n'.encode(),
                      'demo_b.metallib': b'shader bytes' * 100000}
        for kind in ('cache', 'ios'):
            folder = self.shader / kind
            folder.mkdir(parents=True)
            self.lib.write(self.files, str(folder / (self.name + '.img')))
        self.ios = self.shader / 'ios' / (self.name + '.img')
        self.mac = self.shader / 'cache' / self.ios.name
        self.stamp = self.ios.with_suffix('.key')
        self.stamp.write_text('validated by the builder\n')
        (self.shader / ('mac-' + self.stamp.name)).write_text(self.stamp.read_text())

    def pack(self):
        preview, _ = cache.report(self.game)
        return cache.compress(self.game, preview['token'])

    def test_invalid_chain_header_leaves_cache_untouched(self):
        header = self.game / 'dm/gfx/nvn/dmsh_chain.h'
        header.parent.mkdir(parents=True)
        before = self.ios.read_bytes()
        with patch.object(cache, 'REPO', self.game):
            for invalid in ('', '#define DMSH_CHAIN "invalid"', '// #define DMSH_CHAIN "123456789abc"'):
                header.write_text(invalid)
                with self.assertRaisesRegex(ValueError, 'DMSH_CHAIN'):
                    cache.advice(self.game, TITLE, 'ios')
        self.assertEqual(self.ios.read_bytes(), before)

    def test_round_trip_and_restore_only_needed_destinations(self):
        original = self.ios.read_bytes()
        saved = self.pack()
        self.assertGreater(saved, 0)
        self.assertFalse(self.ios.exists())
        self.assertEqual(cache.advice(self.game, TITLE, 'mac'), 'compressed')
        cache.restore(self.shader, cache.chain(), True)
        self.assertEqual(self.mac.read_bytes(), original)
        self.assertFalse(self.ios.exists())
        cache.restore(self.shader, cache.chain(), False)
        self.assertEqual(self.ios.read_bytes(), original)
        self.assertFalse(list(self.shader.rglob('*.nxe-gz')))

    def test_damaged_or_stale_archive_never_overwrites_data(self):
        self.pack()
        archive = next(self.mac.parent.glob('*.nxe-gz'))
        archive.write_bytes(archive.read_bytes()[:-10])
        cache.restore(self.shader, cache.chain(), True)
        self.assertTrue(archive.exists())
        self.assertFalse(self.mac.exists())
        self.mac.write_bytes(b'newer output')
        cache.restore(self.shader, cache.chain(), True)
        self.assertEqual(self.mac.read_bytes(), b'newer output')

    def test_preview_change_link_and_wrong_identity(self):
        preview, _ = cache.report(self.game)
        self.ios.unlink()
        self.ios.symlink_to(self.mac)
        with self.assertRaises(ValueError):
            cache.compress(self.game, preview['token'])
        self.assertTrue(self.mac.exists())
        self.lib.write(dict(self.files, **{'inputs.tsv': b'game\tOTHER\n'}), str(self.mac))
        self.assertEqual(cache.report(self.game)[0]['bytes'], 0)

    def test_stale_archive_is_not_expanded_and_compression_requires_exclusive_use(self):
        import build_ios
        import subprocess
        token = cache.report(self.game)[0]['token']
        command = [sys.executable, str(Path(cache.__file__)), str(self.game), '--compress', token]
        with build_ios.build_lock(self.game):
            held = subprocess.run(command, capture_output=True, text=True, timeout=30)
            self.assertNotEqual(held.returncode, 0)
            self.assertIn('Another build', held.stderr)
            self.assertTrue(self.mac.is_file())
        completed = subprocess.run(command, capture_output=True, text=True, check=True, timeout=30)
        import json
        self.assertGreater(json.loads(completed.stdout)['saved'], 0)
        cache.restore(self.shader, '000000000000', False)
        self.assertFalse(self.mac.exists())
        self.assertEqual(len(list(self.shader.rglob('*.nxe-gz'))), 2)

    def test_preflight(self):
        self.assertEqual(cache.advice(self.game, TITLE, 'ios'), 'tables')
        profile = self.shader.parent / 'profile' / TITLE
        profile.mkdir(parents=True)
        for name in ('cb_extent.tsv', 'c1_full.tsv'):
            (profile / name).write_text(self.lib.table_head(self.mac.with_suffix('')) + ' extra\n')
        self.assertEqual(cache.advice(self.game, TITLE, 'ios'), 'candidate')
        self.stamp.unlink()
        self.assertEqual(cache.advice(self.game, TITLE, 'ios'), 'incomplete')
        self.ios.rename(self.ios.with_name('b-000000000000.img'))
        self.assertEqual(cache.advice(self.game, TITLE, 'ios'), 'chain')
        self.assertEqual(cache.advice(self.game, '0123456789ABCDEF', 'mac'), 'missing')
        with self.assertRaises(ValueError):
            cache.advice(self.game, '../outside', 'mac')
