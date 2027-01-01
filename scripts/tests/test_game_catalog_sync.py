"""New profiles reach the live catalog and both compatibility links."""
import importlib.util
import json
import re
import shutil
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('catalog_sync',ROOT/'scripts/sync_game_catalog.py')
assert spec is not None and spec.loader is not None
sync=importlib.util.module_from_spec(spec);spec.loader.exec_module(sync)
ID='0100000000000001'

class GameCatalogSync(unittest.TestCase):
    def test_switch2_small_caption_and_spanish_render_keep_the_platform_limit(self):
        source='<td><img src="docs/images/bananza.jpg" alt="Donkey Kong Bananza"><small><b><a href="notes">Donkey Kong Bananza</a></b><br>Switch 2, Mac only, from a dump</small></td>'
        row=sync.gallery_rows(source)[0]
        self.assertEqual(row['caption'],'Switch 2, Mac only, from a dump')
        self.assertEqual(sync.gallery_rows(source.replace('Switch 2, Mac only, from a dump','Switch 2, sólo Mac, carpeta extraída'))[0]['caption'],row['caption'])
    def test_nup_and_nested_program_limits_stay_bilingual_and_idempotent(self):
        source=self.source().replace('~1 GB','Switch 2, Mac only, from a NUP')
        sync.sync(self.root,write=True,upstream_html=source)
        self.assertEqual(sync.sync(self.root),[])
        self.assertEqual(json.loads((self.root/sync.CATALOG).read_text())['games'][0]['caption'],'Switch 2, Mac only, from a NUP')

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        (self.root/'dm/games').mkdir(parents=True)
        (self.root/'docs/images').mkdir(parents=True)
        (self.root/'desktop/NxNativeEasy').mkdir(parents=True)
        for name in ['README.md','README-es.md']:
            (self.root/name).write_text(f'Personal intro\n{sync.START}\n{sync.END}\nPersonal footer\n')
        self.add_game(ID,'Example',image=True)

    def add_game(self,title,name,image=True):
        folder=self.root/'dm/games'/title;folder.mkdir()
        (folder/'README.md').write_text('# '+name)
        (folder/'game.tsv').write_text(f'name\t{name}\nbuild\tv0\t1.0\n')
        table=self.root/'dm/games/README.md'
        with table.open('a') as out:out.write(f'| [{name}]({title}/README.md) | `{title}` |\n')
        if image:(self.root/f'docs/images/{title}.png').write_bytes(b'synthetic image')

    def source(self,title=ID,name='Example'):
        return f'<table><td><img src="docs/images/{title}.png" alt="{name}"><br>{name}<sub>~1 GB</sub></td></table>'

    def test_console_groups_are_disjoint_counted_and_linked_in_both_languages(self):
        second='0400000000000001';self.add_game(second,'Switch 2 Example',image=False)
        sync.sync(self.root,write=True,upstream_html=self.source())
        games=json.loads((self.root/sync.CATALOG).read_text())['games']
        self.assertEqual({g['id']:g['console'] for g in games},{ID:'switch1',second:'switch2'})
        self.assertIsNone(next(g['artwork'] for g in games if g['id']==second))
        for name in ['README.md','README-es.md']:
            text=(self.root/name).read_text()
            site=sync.SITE+('es/' if name=='README-es.md' else '')
            self.assertIn(f'[Nintendo Switch 1 · 1]({site}?console=switch1#games)',text)
            self.assertIn(f'[Nintendo Switch 2 · 1]({site}?console=switch2#games)',text)
            self.assertIn('(dm/games/README.md#games)',text)
        self.assertEqual(sync.sync(self.root),[])

    def test_addition_and_version_change_propagate_everywhere_and_are_idempotent(self):
        sync.sync(self.root,write=True,upstream_html=self.source())
        other='0100000000000002';self.add_game(other,'Another Game')
        with self.assertRaises(ValueError):sync.sync(self.root)
        sync.sync(self.root,write=True,upstream_html=self.source(other,'Another Game'))
        with (self.root/f'dm/games/{ID}/game.tsv').open('a') as out:out.write('build\tv1\t2.0\n')
        with self.assertRaises(ValueError):sync.sync(self.root)
        sync.sync(self.root,write=True)
        games=json.loads((self.root/sync.CATALOG).read_text())['games']
        self.assertEqual(len(games),2)
        self.assertEqual(next(g for g in games if g['id']==ID)['versions'],['1.0','2.0'])
        self.assertEqual(set(json.loads((self.root/sync.ART).read_text())),{ID,other})
        for name in ['README.md','README-es.md']:
            text=(self.root/name).read_text()
            self.assertIn('Personal intro',text);self.assertIn('Personal footer',text)
            self.assertIn('[Nintendo Switch 1 · 2]',text)
        self.assertEqual(sync.sync(self.root),[])

    def test_upstream_bold_title_is_not_repeated_in_caption_and_blank_notes_are_stable(self):
        source=self.source().replace('<sub>~1 GB</sub>', '<sub><b>Example</b><br>~1 GB</sub>')
        sync.sync(self.root,write=True,upstream_html=source)
        self.assertEqual(json.loads((self.root/sync.CATALOG).read_text())['games'][0]['caption'], '~1 GB')
        source=source.replace('<br>~1 GB', '')
        sync.sync(self.root,write=True,upstream_html=source)
        self.assertEqual(json.loads((self.root/sync.CATALOG).read_text())['games'][0]['caption'], '')
        self.assertEqual(sync.sync(self.root), [])

    def test_missing_mapped_image_or_game_note_stops_before_writing(self):
        sync.sync(self.root,write=True,upstream_html=self.source())
        original=(self.root/'README.md').read_text()
        (self.root/f'docs/images/{ID}.png').unlink()
        with self.assertRaises(ValueError):sync.sync(self.root,write=True)
        self.assertEqual((self.root/'README.md').read_text(),original)
        (self.root/f'dm/games/{ID}/README.md').unlink()
        with self.assertRaises(ValueError):sync.outputs(self.root,self.source())

    def test_external_image_is_rejected(self):
        outside=self.root/'outside.png';outside.write_bytes(b'synthetic')
        image=self.root/f'docs/images/{ID}.png';image.unlink();image.symlink_to(outside)
        with self.assertRaises(ValueError):sync.outputs(self.root,self.source())

    def test_upstream_validation_limits_reach_catalog(self):
        table=self.root/'dm/games/README.md'
        original=table.read_text()
        for note,status in [('1.0 (provisional Mac profile)','provisional'),('1.0 (Mac boot only)','boot')]:
            table.write_text(original.rstrip()+' '+note+' |\n')
            game=json.loads(sync.outputs(self.root)[sync.CATALOG])['games'][0]
            self.assertEqual(game['validation'],status)

    def test_repository_catalog_is_current(self):
        self.assertEqual(sync.sync(ROOT),[])
        for name in ['README.md','README-es.md']:
            catalog=(ROOT/name).read_text().split(sync.START)[1].split(sync.END)[0]
            self.assertNotRegex(catalog,r'!\[|<img\b|<picture\b')

    def test_readmes_show_only_localized_product_screens(self):
        for name,lang in [('README.md','en'),('README-es.md','es')]:
            with self.subTest(name=name):
                page=(ROOT/name).read_text()
                expected=[f'docs/readme/{screen}-{lang}.webp'
                          for screen in ('library','update','iphone','controller')]
                sources=re.findall(r'(?:!\[[^\]]+\]\(|<img\b[^>]*\bsrc=")([^")]+)',page)
                self.assertCountEqual(sources,expected)
                self.assertEqual(len(re.findall(r'!\[|<img\b|<picture\b',page,re.I)),len(expected))
                for relative in expected:
                    path=ROOT/relative
                    self.assertEqual(path.resolve().parent,ROOT/'docs/readme')
                    self.assertEqual(path.read_bytes()[8:12],b'WEBP')

    def test_nested_program_uses_its_parent_application_in_the_catalog(self):
        child='0100000000000002';folder=self.root/'dm/games'/child;folder.mkdir()
        (folder/'game.tsv').write_text(f'name\tNested program\nprogram_of\t{ID}\n')
        with (self.root/f'dm/games/{ID}/game.tsv').open('a') as out:out.write(f'programs\t1={child}\n')
        sync.sync(self.root,write=True,upstream_html=self.source())
        self.assertEqual([g['id'] for g in sync.inventory(self.root)],[ID])
        self.assertNotIn(child,(self.root/'README.md').read_text())
        (folder/'game.tsv').write_text(f'name\tNested program\nprogram_of\t{child}\n')
        with self.assertRaises(ValueError):sync.inventory(self.root)

    def test_removed_profile_is_removed_from_every_generated_surface(self):
        other='0100000000000002';self.add_game(other,'Another Game')
        sync.sync(self.root,write=True,upstream_html=self.source()+self.source(other,'Another Game'))
        shutil.rmtree(self.root/'dm/games'/ID)
        table=self.root/'dm/games/README.md';table.write_text('\n'.join(line for line in table.read_text().splitlines() if ID not in line)+'\n')
        sync.sync(self.root,write=True)
        self.assertNotIn(ID,json.loads((self.root/sync.ART).read_text()))
        self.assertEqual([g['id'] for g in json.loads((self.root/sync.CATALOG).read_text())['games']],[other])
        for name in ['README.md','README-es.md']:
            self.assertIn('[Nintendo Switch 1 · 1]',(self.root/name).read_text())
