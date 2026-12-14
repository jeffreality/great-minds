import copy
import io
import json
from pathlib import Path
from types import SimpleNamespace
import sys
import unittest
import zipfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import gm
import media_processing
import persona_intake


class Discovery(unittest.TestCase):
    def test_teddy_is_discoverable_without_a_voice_reference(self):
        teddy = gm.search('Teddy Park')[0]
        self.assertEqual(teddy['id'], 'teddy-park')
        self.assertNotIn('voice', teddy)
        with self.assertRaisesRegex(ValueError, 'no public voice'):
            gm.packet(personas='teddy-park', voice='teddy-park')
        packet = gm.packet(personas='teddy-park')
        self.assertNotIn('BEGIN voices/', packet)
        self.assertNotIn('jeffrey-berthiaume.local.md', packet)

    def test_direct_download_writes_to_the_private_person_queue(self):
        book = b'%PDF-1.7\n'
        with patch.object(persona_intake, 'build_opener') as build, \
             patch.object(persona_intake, 'private_directory',
                          return_value=gm.ROOT/'private/media/todo/teddy-park') as folder, \
             patch.object(Path, 'exists', return_value=False), \
             patch.object(Path, 'is_symlink', return_value=False), \
             patch.object(Path, 'open') as save:
            opener = build.return_value
            opener.open.return_value = io.BytesIO(book)
            destination = persona_intake.save_media(gm.ROOT, 'teddy-park', filename='Book.pdf',
                url='https://files.example.org/book.pdf')
            folder.assert_called_once_with(gm.ROOT, 'media', 'todo', 'teddy-park')
            self.assertEqual(destination.relative_to(gm.ROOT).as_posix(), 'private/media/todo/teddy-park/Book.pdf')
            self.assertEqual(opener.open.call_args.args[0].full_url, 'https://files.example.org/book.pdf')
            save.assert_called_once_with('xb')
            save.return_value.__enter__.return_value.write.assert_called_once_with(book)

    def test_media_rejects_traversal_and_book_landing_pages(self):
        with self.assertRaisesRegex(ValueError, 'provide a valid research source filename'):
            persona_intake.save_media(gm.ROOT, 'teddy-park', filename='../Book.pdf',
                                      url='https://example.org/item')
        self.assertFalse(persona_intake.check_book(b'<html>Book page</html>', '.pdf'))

    def test_processing_keeps_the_first_pass_when_a_source_is_requeued(self):
        person, digest = 'teddy-park', 'a' * 64
        queued = gm.ROOT / 'private/media/todo/teddy-park/Book.epub'
        stored = gm.ROOT / 'private/media/teddy-park/Book.epub'
        real_connect = media_processing.sqlite3.connect
        with patch.object(media_processing, 'private_directory', return_value=gm.ROOT/'private/research'), \
             patch.object(media_processing.sqlite3, 'connect', return_value=real_connect(':memory:')), \
             patch.object(media_processing, 'media_destination', side_effect=[stored, queued, stored]), \
             patch.object(Path, 'rename') as move, media_processing.ledger(gm.ROOT) as db:
            def run(path, waiting, action, model):
                args = SimpleNamespace(file=path, action=action, model=model, verified_model=False,
                    coverage='Chapter one', output=[gm.ROOT/'personas/teddy-park.md'])
                with patch.object(media_processing, 'source_key', return_value=(path, person, digest, waiting)):
                    return media_processing.change(gm.ROOT, db, args)

            run(queued, True, 'complete', media_processing.DEFAULT_MODEL)
            run(stored, False, 'requeue', 'Astra medium')
            with patch.object(media_processing, 'source_key', return_value=(queued, person, digest, True)):
                row, = media_processing.status(gm.ROOT, db, model='Astra medium', file=queued)
            self.assertEqual(row['requested_model'], 'Astra medium')
            self.assertFalse(row['processed_with_model'])
            run(queued, True, 'complete', 'Astra medium')
            with patch.object(media_processing, 'source_key', return_value=(stored, person, digest, False)):
                row, = media_processing.status(gm.ROOT, db, model='Astra medium', file=stored)
            self.assertTrue(row['processed_with_model'])
            self.assertEqual([entry['model'] for entry in row['runs']],
                             [media_processing.DEFAULT_MODEL, 'Astra medium'])
            self.assertEqual(move.call_count, 3)

    def test_media_accepts_an_epub_with_a_trailing_newline_in_its_type_marker(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, 'w') as book:
            book.writestr('mimetype', 'application/epub+zip\n')
        self.assertTrue(persona_intake.check_book(data.getvalue(), '.epub'))

    def test_tracked_private_material_fails_release_validation(self):
        with patch.object(gm, 'tracked_local_files', return_value=['private/fixture.md']):
            self.assertIn('local-only file is tracked: private/fixture.md', gm.validate())

    def test_offline_browser_and_indexes_match_canonical_rows(self):
        outputs = gm.generated()
        raw = outputs['docs/data.js']
        web = json.loads(raw.removeprefix('window.GREAT_MINDS = ').removesuffix(';\n'))
        self.assertEqual(web['personas'], gm.catalog())
        self.assertEqual(web['teams'], gm.teams())
        for path, text in outputs.items():
            self.assertEqual((gm.ROOT / path).read_text(), text)

    def test_stale_generated_content_is_reported(self):
        with patch.object(gm, 'generated', return_value={'docs/data.js':'old'}):
            self.assertIn('stale generated file: docs/data.js', gm.validate())

    def test_search_filters_and_match_explanation(self):
        level = next(p['maturity'] for p in gm.catalog() if p['id'] == 'andrew-ng')
        results = gm.search('error analysis', disciplines='ai', maturity=level)
        self.assertIn('andrew-ng', [r['id'] for r in results])
        self.assertTrue(all(r['matched'] for r in results))
        self.assertTrue(all('ai' in r['disciplines'] and r['maturity'] == level for r in results))
        self.assertTrue(gm.search('', skills='brand-conversation'))
        self.assertFalse(gm.search('', skills='not-a-skill'))

    def test_custom_panels_and_historical_ids(self):
        packet = gm.packet(personas='L20,Jim Henson')
        self.assertIn('Panel: Steve Krug, Jim Henson', packet)
        with self.assertRaisesRegex(ValueError, 'included and excluded'):
            gm.select(personas='steve-krug', exclude=gm.legacy_namespaces()[0] + '/steve-krug')

    def test_route_explains_task_and_preserves_editorial_priority(self):
        ux = gm.route('onboarding permission')[0]
        self.assertEqual(ux['panel'][0]['id'], 'steve-krug')
        self.assertTrue(ux['panel'][0]['limitation'])
        pick = gm.route('architecture decisions replay sparse queue')[0]
        self.assertEqual(pick['team']['id'], 'technical-architecture')
        self.assertTrue(any(c['kind'] == 'unexpected' and c['reason'] for c in pick['connections']))
        self.assertFalse(gm.route('review project decisions'))

    def test_team_packet_loads_only_its_task_section(self):
        packet = gm.packet('technical-architecture')
        self.assertIn('BEGIN workflows/PLAYBOOKS.md#technical-leadership-and-architecture-decisions', packet)
        self.assertIn('## Technical leadership and architecture decisions', packet)
        self.assertNotIn('## Award positioning and submission', packet)
        with self.assertRaisesRegex(ValueError, 'workflow section'):
            gm.workflow_section('workflows/PLAYBOOKS.md#absent')

    def test_roster_brief_routing_and_manual_seats(self):
        team = next(team.copy() for team in gm.teams() if team['id'] == 'technical-architecture')
        alternates = ['jim-henson', 'steve-krug', 'susan-kare']
        roster_ids = alternates + team['personas']
        team['roster'] = dict.fromkeys(roster_ids, 'test focus')
        team['roster']['jim-henson'] = 'a paper kite'
        team['skills'] = ['art-direction', 'agency']
        team['keywords'] = ['art direction']

        def selected(**options):
            return [p['id'] for p in gm.select(team['id'], **options)[1]]

        with patch.object(gm, 'teams', return_value=[team]):
            self.assertEqual(selected(), team['personas'])
            self.assertEqual(selected(brief='unmatchedzzz'), team['personas'])
            result, = gm.route('Jim Henson')
            active = selected(brief='Jim Henson')
            self.assertEqual(active, [p['id'] for p in result['panel']])
            self.assertEqual(active[0], 'jim-henson')
            self.assertEqual(len(active), 3)
            self.assertEqual(result['packet_args'], ['--team', team['id'], '--brief', 'Jim Henson'])
            packet = gm.packet(team['id'], brief='Jim Henson')
            for pid in team['roster']:
                self.assertEqual('BEGIN personas/' + pid + '.md' in packet, pid in active)
            self.assertEqual(gm.route('art direction')[0]['score'], 4)
            self.assertEqual(gm.route('agency')[0]['matched'], ['agency'])
            lead = gm.route('a kite kite paper')[0]['panel'][0]
            self.assertEqual(lead['id'], 'jim-henson')
            self.assertIn('team focus (kite, paper)', lead['matched'])
            person = next(p for p in gm.catalog() if p['id'] == lead['id'])
            self.assertEqual(lead['score'], gm.score_profile('a kite kite paper', person)[0] + 10)
            self.assertEqual(selected(include='steve-krug', exclude='jim-henson', brief='Jim Henson'),
                             ['steve-krug'] + team['personas'][:2])
            explicit = ['susan-kare', 'steve-krug']
            other = [p for p in team['roster'] if p not in explicit]
            self.assertEqual(selected(include=','.join(explicit), exclude=','.join(other)), explicit)
            self.assertEqual(selected(include=','.join(roster_ids[:5])), roster_ids[:5])
            with self.assertRaisesRegex(ValueError, 'one to five'):
                selected(include=','.join(team['roster']))

    def test_roster_and_team_skill_validation(self):
        team = next(team for team in gm.teams() if team['id'] == 'technical-architecture')
        roster = dict.fromkeys(team['personas'] + ['jim-henson'], 'seat focus')
        with patch.object(gm, 'teams', return_value=[dict(team, roster=roster)]):
            gm.generated()
        for field, value in [('roster', list(roster)), ('roster', dict.fromkeys(team['personas'], 'focus')),
                             ('roster', dict(roster, unknown='focus')), ('roster', dict(roster, **{'jim-henson':' '})),
                             ('roster', dict.fromkeys(list(roster)[1:] + ['steve-jobs'], 'focus')),
                             ('skills', ['invented-skill']), ('skills', ['agency', 'agency'])]:
            invalid_team = dict(team, **{field: value})
            with self.subTest(field=field, value=value), patch.object(gm, 'teams', return_value=[invalid_team]):
                with self.assertRaisesRegex(ValueError, 'bad team ' + field):
                    gm.generated()

    def test_visual_identity_discovery_and_full_packets(self):
        people = {
            'Ivan Chermayeff': 'ivan-chermayeff', 'Massimo Vignelli': 'massimo-vignelli',
            'Milton Glaser': 'milton-glaser', 'Paul Rand': 'paul-rand', 'Paula Scher': 'paula-scher',
            'Sagi Haviv': 'sagi-haviv', 'Saul Bass': 'saul-bass', 'Tom Geismar': 'tom-geismar',
        }
        team_id = 'visual-identity-masters'
        methods = ['techniques/VISUAL-PLEASURE.md', 'workflows/VISUAL-IDENTITY-CREATION.md']
        team, default = gm.select(team_id)
        self.assertEqual(set(team['roster']), {*people.values(), 'susan-kare', 'pum-lefebure'})
        self.assertEqual({row['id'] for row in default}, {'paul-rand', 'saul-bass', 'sagi-haviv'})
        for name, pid in people.items():
            with self.subTest(persona=name):
                self.assertEqual(gm.search(name)[0]['id'], pid)
                path = f'personas/{pid}.md'
                packet = gm.packet(personas=pid)
                self.assertIn((gm.ROOT / path).read_text(), packet)
                for method in methods:
                    self.assertEqual(packet.count(f'<!-- BEGIN {method} -->'), 1)
        brief_panels = {
            'logo creation': {'paul-rand', 'saul-bass', 'sagi-haviv'},
            'visual beauty and humanity': {'milton-glaser', 'ivan-chermayeff', 'pum-lefebure'},
            'small-scale symbolic design': {'susan-kare', 'saul-bass', 'sagi-haviv'},
            'corporate identity': {'tom-geismar', 'massimo-vignelli', 'ivan-chermayeff'},
            'brand systems': {'paula-scher', 'pum-lefebure', 'tom-geismar'},
            'creative elevation': {'paul-rand', 'milton-glaser', 'paula-scher'},
        }
        for brief, expected in brief_panels.items():
            with self.subTest(brief=brief):
                route = gm.route(brief)[0]
                self.assertEqual(route['team']['id'], team_id)
                self.assertEqual({row['id'] for row in route['panel']}, expected)
                packet = gm.packet(team_id, brief=brief)
                self.assertEqual(packet.count('<!-- BEGIN personas/'), 3)
                self.assertIn('BEGIN workflows/PLAYBOOKS.md#visual-identity-creation', packet)
                self.assertIn('BEGIN reference/VISUAL-IDENTITY-GALLERY.md', packet)
                for pid in expected:
                    self.assertIn((gm.ROOT / f'personas/{pid}.md').read_text(), packet)
                for method in methods:
                    self.assertEqual(packet.count(f'<!-- BEGIN {method} -->'), 1)
        self.assertEqual(gm.select(team_id, include='jenni-romaniuk', brief='corporate identity')[1][0]['id'],
                         'jenni-romaniuk')

    def test_specialized_creative_and_commercial_briefs_route_to_their_playbooks(self):
        briefs = (
            ('typography and wordmark design', 'visual-identity-masters', 'visual-identity-creation'),
            ('allocate 100 hours across owned products and test willingness to pay',
             'rainmakers', 'the-rainmakers'),
        )
        for brief, team, anchor in briefs:
            with self.subTest(brief=brief):
                route = gm.route(brief)[0]
                self.assertEqual(route['team']['id'], team)
                packet = gm.packet(team, brief=brief)
                self.assertIn(f'<!-- BEGIN workflows/PLAYBOOKS.md#{anchor} -->', packet)
                for row in route['panel']:
                    self.assertIn(f'<!-- BEGIN personas/{row["id"]}.md -->', packet)

    def test_embedded_edits_and_canonical_shortening_detected(self):
        f = gm.ROOT/'personas/jim-henson.md'
        m, body = gm.parse_profile(f.read_text())
        path = 'techniques/PURPOSEFUL-DELIGHT.md'
        original = gm.embedded_text(path, f)
        with patch.object(gm, 'embedded_text', return_value=original.rsplit('\n', 1)[0]):
            with self.assertRaisesRegex(ValueError, 'embedded copy differs'):
                gm.check_embeds(body, m['embedded_readings'], f)
        with self.assertRaisesRegex(ValueError, 'boundaries'):
            gm.check_embeds(body.replace('<!-- END EMBED:', '<!-- Removed:'), m['embedded_readings'], f)
        with self.assertRaisesRegex(ValueError, 'embedded copy differs'):
            gm.check_embeds(body.replace(original, original.replace('1. ', '1. changed ', 1)), m['embedded_readings'], f)

    def test_schema_types_and_invalid_profile_values(self):
        f = gm.ROOT/'personas/amy-brown.md'
        m, body = gm.parse_profile(f.read_text())
        schema = gm.load('schemas/persona.schema.json')
        rules = gm.load('catalog/taxonomy.json')
        for field, value in [('maturity', True), ('maturity', 5), ('activities',['invented-act']),
                             ('capabilities',None), ('source_paths',['private/secret.md']),
                             ('visibility','private'), ('required_readings',['private/file.md'])]:
            with self.subTest(field=field,value=value):
                temp = dict(m, **{field:value})
                raw = '---\n' + '\n'.join(k+': '+json.dumps(v) for k,v in temp.items()) + '\n---\n' + body
                with patch.object(Path, 'read_bytes', return_value=raw.encode()), self.assertRaises(ValueError):
                    gm.row_for(f, 'personas/amy-brown.md', schema, rules)
        with self.assertRaisesRegex(ValueError, 'duplicate key'):
            gm.parse_profile('---\nid: 1\nid: 2\n---\n')

    def test_membership_and_ambiguous_identity(self):
        teams = copy.deepcopy(gm.teams())
        teams[0]['personas'][0] = 'no-such-member'
        with patch.object(gm,'teams',return_value=teams), self.assertRaisesRegex(ValueError,'bad team'):
            gm.generated()
        original = gm.row_for
        def collide(file, *args):
            row = original(file, *args)
            if row['id'] == 'amy-brown':
                row['aliases'] = ['Steve Krug']
            return row
        with patch.object(gm, 'row_for', side_effect=collide), self.assertRaisesRegex(ValueError,'ambiguous identity'):
            gm.generated()

    def test_protected_paths_even_when_they_do_not_exist(self):
        for path in ['../private','../private/missing.md','../.codex-work/token.md','../.git/config',
                     '../personas/example.local.md','file:///home/test/record', '/home/test/file']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                gm.check_link(gm.ROOT/'docs/index.html',path)
        for path in ['../.gitignore','../LICENSE','../personas/ROSTER.md','../personas/amy-brown.md']:
            gm.check_link(gm.ROOT/'docs/index.html',path)

    def test_unresolved_and_duplicate_maturity_evidence(self):
        criteria = gm.load('catalog/taxonomy.json')['maturity_criteria']
        with self.assertRaisesRegex(ValueError,'unresolved'):
            gm.evidence_level({'source_record':'uninspected'}, 'actual evidence', criteria)
        with self.assertRaisesRegex(ValueError,'reused evidence'):
            gm.evidence_level({'source_record':'same','use_case':'same'}, 'same', criteria)
