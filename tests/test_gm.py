import unittest, sys, re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import gm
class GreatMinds(unittest.TestCase):
    def test_project_naming_and_compatible_ids(self):
        self.assertEqual(gm.load('catalog/index.json')['namespace'], 'great-minds')
        self.assertIn('name: great-minds', (gm.ROOT / 'SKILL.md').read_text().splitlines())
        for profile in gm.catalog():
            self.assertEqual(profile['qualified_id'], f"great-minds/{profile['id']}")
        legacy = [prefix + '/steve-jobs' for prefix in gm.legacy_namespaces()]
        for name in ['steve-jobs', 'great-minds/steve-jobs', *legacy]:
            _, selected = gm.select('innovation', name, 'neal-stephenson')
            self.assertIn('steve-jobs', [row['id'] for row in selected])
        self.assertEqual(gm.packet('ux').splitlines()[0], '# Great Minds review packet')

    def test_every_persona_has_one_canonical_identity(self):
        people = {p['id']: p for p in gm.catalog()}
        for pid, person in people.items():
            with self.subTest(persona=pid):
                for value in [pid, person['name'], person['qualified_id'], *person['aliases']]:
                    self.assertEqual(gm.resolve_persona(value, people), pid)
                dossier = (gm.ROOT / person['path']).read_text()
                self.assertIn(dossier.strip(), gm.packet(personas=pid))

    def test_contributor_guides_match(self):
        self.assertEqual((gm.ROOT/'AGENTS.md').read_bytes(), (gm.ROOT/'CODEX.md').read_bytes())

    def test_catalog(self): self.assertEqual(gm.validate(),[])
    def test_ux(self): self.assertEqual(gm.route('review the onboarding UX')[0]['team']['id'],'ux')
    def test_naming(self): self.assertEqual(gm.route('product naming and domain name')[0]['team']['id'],'naming')
    def test_delight(self): self.assertEqual(gm.route('whimsy and delight')[0]['team']['id'],'delight')
    def test_no_match(self):self.assertEqual(gm.route('zzzzunmatched'),[])
    def test_manual(self):
        _,p=gm.select('innovation','steve-jobs','neal-stephenson');ids=[x['id'] for x in p];self.assertIn('steve-jobs',ids);self.assertNotIn('neal-stephenson',ids)
    def test_bad_manual(self):
        with self.assertRaises(ValueError):gm.select('ux','not-real-person')
    def test_packet(self):
        s=gm.packet('delight');self.assertIn('BEGIN personas/jim-henson.md',s);self.assertIn('## Embedded working material: `techniques/PURPOSEFUL-DELIGHT.md`',s);self.assertNotIn('BEGIN private/',s);self.assertNotIn('mail.google.com/mail/u/',s)
    def test_krug_embedded_dependencies(self):
        for s in (gm.packet('launch'),gm.packet('innovation','steve-krug')):
            for path in ['audits/UX-INTUITIVENESS-AUDIT.md','audits/HUMAN-VALIDATION-PROTOCOL.md','templates/UX-REVIEW-WORKSHEET.md','reference/USABILITY-COVERAGE.md']:
                import re
                # Embedded copies adjust relative Markdown links; compare all other text.
                normalize=lambda v:re.sub(r'(\[[^\]\n]+\])\(([^)]+)\)',r'\1(LINK)',v).strip()
                self.assertIn(normalize((gm.ROOT/path).read_text()),normalize(s))
                self.assertIn('## Embedded working material: `'+path+'`',s)
                self.assertNotIn('BEGIN '+path,s)
            self.assertIn('Chapter 13, PDF 193–202',s)
            for i in range(1,21):self.assertIn(f'UX-{i:02}',s)
            for i in range(1,8):self.assertIn(f'HV-{i:02}',s)
    def test_new_panels(self):
        for query,expected in [('contract negotiation','negotiation'),('unit economics','capital-allocation'),('operational quality','operational-quality'),('model evaluation','ai-evaluation'),('servant leadership','people-first'),('product sampling','experience-sampling')]:
            self.assertEqual(gm.route(query)[0]['team']['id'],expected)
            self.assertIn('BEGIN personas/',gm.packet(expected))
    def test_public_packets(self):
        for team in gm.teams():
            with self.subTest(team=team['id']):
                packet = gm.packet(team['id'])
                for persona in team['personas']:
                    self.assertIn(f'BEGIN personas/{persona}.md', packet)
        self.assertTrue(all(row['visibility'] == 'public-cleared' for row in gm.catalog()))

    def test_childlike_wonder_team_and_brief(self):
        result = gm.route('childlike wonder')[0]
        team = result['team']
        self.assertEqual(team['id'], 'childlike-wonder')
        self.assertEqual(len(team['roster']), 6)
        self.assertEqual(len(result['panel']), 3)
        for brief, expected in [('quiet atmosphere beauty', 'hayao-miyazaki'),
                                ('character gesture', 'jim-henson'),
                                ('experimentation prediction', 'richard-feynman')]:
            with self.subTest(brief=brief):
                routed = next(r for r in gm.route(brief) if r['team']['id'] == team['id'])
                self.assertEqual(routed['panel'][0]['id'], expected)
                self.assertEqual(gm.select(team['id'], brief=brief)[1][0]['id'], expected)
        packet = gm.packet(team['id'], brief='Richard Feynman')
        self.assertIn('BEGIN personas/richard-feynman.md', packet)
        self.assertEqual(packet.count('<!-- BEGIN personas/'), 3)

    def test_cross_disciplinary_rosters(self):
        cases = {
            'worldmakers': 'Taylor Swift',
            'impossible-made-real': 'Ron Popeil',
            'beautifully-simple': 'Susan Kare',
            'delightfully-human': 'Derek Sivers',
            'intellectual-honesty': 'Edward Tufte',
            'art-of-anticipation': 'Hayao Miyazaki',
            'quiet-excellence': 'Susan Kare',
            'question-everything': 'John Hegarty',
        }
        for team_id, name in cases.items():
            with self.subTest(team=team_id):
                match = gm.route(team_id.replace('-', ' '))[0]
                team = match['team']
                self.assertEqual(team['id'], team_id)
                self.assertEqual(len(match['panel']), 3)
                selected = gm.select(team_id, brief=name)[1]
                self.assertEqual(selected[0]['name'], name)
                self.assertEqual(len(selected), 3)
                manual = list(team['roster'])[:5]
                packet = gm.packet(team_id, include=','.join(manual))
                self.assertEqual(packet.count('<!-- BEGIN personas/'), len(manual))
                for persona in manual:
                    path = f'personas/{persona}.md'
                    self.assert_dossier_present(packet, path)

    def assert_dossier_present(self, packet, path):
        part = packet.split(f'<!-- BEGIN {path} -->\n\n')[1].split(f'\n<!-- END {path} -->')[0]
        def expand(match):
            method, first = match.groups()
            source = packet.split(f'<!-- BEGIN {first} -->')[1].split(f'<!-- END {first} -->')[0]
            start = f'## Embedded working material: `{method}`'
            end = f'<!-- END EMBED: {method} -->'
            return start + source.split(start)[1].split(end)[0] + end
        restored = re.sub(r'^> See the complete `([^`]+)` above in `([^`]+)`\.$', expand, part, flags=re.M)
        self.assertEqual(restored, (gm.ROOT / path).read_text())

    def test_team_methods_are_shared_once(self):
        for team in gm.teams():
            with self.subTest(team=team['id']):
                packet = gm.packet(team['id'])
                for row in gm.select(team['id'])[1]:
                    self.assert_dossier_present(packet, row['path'])
                    for method in row['embedded_readings']:
                        self.assertEqual(packet.count(f'## Embedded working material: `{method}`'), 1)
                        self.assertNotIn(f'<!-- BEGIN {method} -->', packet)

if __name__=='__main__':unittest.main()
