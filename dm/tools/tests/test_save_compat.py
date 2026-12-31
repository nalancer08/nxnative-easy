"""Save identity follows packed game content, not Finder metadata or host ISA."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import save_compat


class SaveIdentity(unittest.TestCase):
    def test_arm32_identity_and_finder_sidecars(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            code, files = root / 'code', root / 'romfs'
            code.mkdir(); files.mkdir()
            (code / 'main.fixups.tsv').write_text('# ARCH\t32\n# BUILD_ID\t' + '1' * 32 + '\n')
            (files / 'game.bin').write_bytes(b'original content')
            before = save_compat.manifest('0100000000010000', '1.0', code, files)
            (code / '._main.fixups.tsv').write_bytes(b'Finder sidecar, not a module')
            (files / '._game.bin').write_bytes(b'Finder sidecar, not game data')
            (files / '.DS_Store').write_bytes(b'Finder view options')
            self.assertEqual(save_compat.manifest('0100000000010000', '1.0', code, files), before)
            (files / 'game.bin').write_bytes(b'different content')
            self.assertNotEqual(save_compat.manifest('0100000000010000', '1.0', code, files)['identity'], before['identity'])

    def test_missing_original_build_id_still_blocks_continuity(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            code, files = root / 'code', root / 'romfs'
            code.mkdir(); files.mkdir()
            (code / 'main.fixups.tsv').write_text('# ARCH\t32\n')
            (code / '._main.fixups.tsv').write_text('# BUILD_ID\t' + '1' * 32 + '\n')
            with self.assertRaisesRegex(ValueError, 'Missing original build ID: main'):
                save_compat.manifest('0100000000010000', '1.0', code, files)
