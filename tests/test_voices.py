"""Run against a plain download as well as a Git checkout."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import gm


class VoiceGuides(unittest.TestCase):
    def test_each_guide_is_optional_and_bound_to_one_public_persona(self):
        guides = [p for p in gm.catalog() if 'voice' in p]
        self.assertTrue(guides)
        for row in guides:
            with self.subTest(persona=row['id']):
                path = 'voices/' + row['id'] + '.md'
                guide = (gm.ROOT/path).read_bytes()
                self.assertEqual(row['voice'], {'path':path, 'sha256':hashlib.sha256(guide).hexdigest()})
                plain = gm.packet(personas=row['id'])
                self.assertNotIn('<!-- BEGIN voices/', plain)
                styled = gm.packet(personas=row['id'], voice=row['qualified_id'])
                self.assertEqual(styled.count('<!-- BEGIN voices/'), 1)
                self.assertIn(guide.decode(), styled)
                self.assertIn((gm.ROOT/row['path']).read_text(), styled)
                self.assertNotIn(gm.parse_profile(guide.decode())[1].strip(), (gm.ROOT/'docs/data.js').read_text())

    def test_voice_does_not_change_the_selected_panel(self):
        first, second = [p for p in gm.catalog() if 'voice' in p][:2]
        with self.assertRaisesRegex(ValueError, 'unknown persona'):
            gm.packet(personas=first['id'], voice=second['id'])
        missing = next(p for p in gm.catalog() if 'voice' not in p)
        with self.assertRaisesRegex(ValueError, 'no public voice'):
            gm.packet(personas=missing['id'], voice=missing['id'])
        panel = first['id'] + ',' + second['id']
        self.assertNotIn('BEGIN ' + second['voice']['path'], gm.packet(personas=panel, voice=first['id']))
        with self.assertRaises(ValueError):
            gm.packet(personas=panel, voice='../private/notes')

    def test_changed_guide_cannot_pass_packet_hash_check(self):
        row = next(p for p in gm.catalog() if 'voice' in p)
        row['voice']['sha256'] = '0'*64
        with patch.object(gm, 'catalog', return_value=[row]), self.assertRaisesRegex(ValueError, 'stale voice'):
            gm.packet(personas=row['id'], voice=row['id'])

    def test_invalid_or_private_guides_fail(self):
        row = next(p for p in gm.catalog() if 'voice' in p)
        schema = gm.load('schemas/voice.schema.json')
        meta, body = gm.parse_profile((gm.ROOT/row['voice']['path']).read_text())
        edits = [{'visibility':'private'}, {'transcript':'raw'}, {'persona':'someone-else'},
                 {'sections':['nonexistent section']}, {'moves':['same','same']}, {'limits':''},
                 {'schema_version':True}, {'basis':'unverified'}]
        for change in edits:
            revised = {**meta, **change}
            data = '---\n' + '\n'.join(k+': '+json.dumps(v) for k,v in revised.items()) + '\n---\n' + body
            with self.subTest(change=change), patch.object(Path,'read_bytes',return_value=data.encode()):
                with self.assertRaises(ValueError):
                    gm.voice_record(row['id'], schema)
        original = (gm.ROOT/row['voice']['path']).read_bytes()
        for value in ('research/source.md', 'private/clip', '../docs/qa/shot.png', 'test.local.md',
                      'file:///home/speaker/notes', 'person@example.invalid', 'clip.mp3',
                      '[source](../research/notes.md)', 'https://example.invalid/recording'):
            with self.subTest(value=value), patch.object(Path,'read_bytes',return_value=original+value.encode()):
                with self.assertRaisesRegex(ValueError,'protected'):
                    gm.voice_record(row['id'], schema)

    def test_evidence_is_citable_but_never_automatic_reading(self):
        evidence = 'reference/evidence/UPSTREAM-SOURCES.md'
        self.assertTrue(gm.public_path(evidence).is_file())
        for path in (evidence, 'research/notes.md', 'docs/qa/review.md', 'voices/fred-rogers.md',
                     'upstream/EXAMPLE-PR-DRAFT.md', 'voices/notes.local.md'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                gm.reading_path(path)

    def test_local_material_cannot_enter_a_download(self):
        for path in ('docs/qa/review.md', 'research/notes.md', 'voices/example.local.md',
                     'voices/raw/notes.md', 'voices/clip.wav', 'upstream/EXAMPLE-PR-DRAFT.md'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                gm.check_link(gm.ROOT/'README.md', path)

    @unittest.skipUnless(shutil.which('git'), 'requires git')
    def test_ignore_rules_and_forced_tracking(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            def git(*args):
                return subprocess.run(['git','-C',str(root),*args], capture_output=True, check=True)
            git('init','-q')
            shutil.copyfile(gm.ROOT/'.gitignore',root/'.gitignore')
            secret = ['research/raw.md', 'docs/qa/note.md', 'private/raw.md', 'voices/raw.mp4',
                      'voices/notes.local.md', 'voices/drafts/raw.md', 'upstream/EXAMPLE-PR-DRAFT.md']
            for path in secret+['voices/example.md']:
                (root/path).parent.mkdir(parents=True,exist_ok=True)
                (root/path).write_text('test')
            git('add','.')
            self.assertEqual(git('ls-files').stdout.splitlines(), [b'.gitignore', b'voices/example.md'])
            secret.append('voices/UNREVIEWED.MD')
            (root/secret[-1]).write_text('test')
            git('add','-f','--',*secret)
            with patch.object(gm,'ROOT',root):
                self.assertEqual(gm.tracked_local_files(),sorted(secret))
