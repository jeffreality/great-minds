import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import gm


class Discovery(unittest.TestCase):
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
            gm.select(personas='steve-krug', exclude='JBB/steve-krug')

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
                     '../personas/jeffrey-berthiaume.md','file:///home/test/record', '/home/test/file']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                gm.check_link(gm.ROOT/'docs/index.html',path)
        for path in ['../.gitignore','../LICENSE','../personas/ROSTER.md']:
            gm.check_link(gm.ROOT/'docs/index.html',path)

    def test_unresolved_and_duplicate_maturity_evidence(self):
        criteria = gm.load('catalog/taxonomy.json')['maturity_criteria']
        with self.assertRaisesRegex(ValueError,'unresolved'):
            gm.evidence_level({'source_record':'uninspected'}, 'actual evidence', criteria)
        with self.assertRaisesRegex(ValueError,'reused evidence'):
            gm.evidence_level({'source_record':'same','use_case':'same'}, 'same', criteria)
