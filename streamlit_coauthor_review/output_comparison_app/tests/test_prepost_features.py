from pathlib import Path
import ast
import json
import re
import sys
import unittest

APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP))
from prepost_features import perspective_fields, sample_personas, comparison_cards, NOVELTY_FIELDS


def effective_pair(paper):
    first = json.loads((APP / 'comparison_first_pass' / paper / 'pre_post.json').read_text())
    saved_path = APP / 'comparison_proposals' / paper / 'pre_post.json'
    saved = json.loads(saved_path.read_text()) if saved_path.exists() else {}
    tree = ast.parse((APP / 'app.py').read_text())
    func = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'proposal_seeds')
    namespace = {'re': re}
    exec(compile(ast.Module(body=[func], type_ignores=[]), 'app.py', 'exec'), namespace)
    draft = APP / 'survey_comparison_draft.md'
    seeds = namespace['proposal_seeds'](draft.read_text() if draft.exists() else '')
    seed = seeds.get((paper, 'pre_post'), ('', ''))
    return saved.get('left', seed[0] or first['left']), saved.get('right', seed[1] or first['right'])


class FeatureTests(unittest.TestCase):
    def test_all_50_papers_have_three_fixed_matched_feature_pairs(self):
        manifest = json.loads((APP / 'prepost_persona_assignments.json').read_text())
        self.assertEqual(len(manifest['papers']), 50)
        for paper, selected in manifest['papers'].items():
            with self.subTest(paper=paper):
                left, right = effective_pair(paper)
                before, after = perspective_fields(left), perspective_fields(right)
                self.assertEqual(selected, sample_personas(paper, before, after))
                cards = comparison_cards(left, right, selected)
                self.assertEqual(len(cards), 3)
                self.assertEqual([c['feature'] for c in cards], ['Aggregated novelty', 'Insight', 'Verdict'])
                novelty, insight, verdict = cards
                for field in NOVELTY_FIELDS:
                    self.assertIn(before[novelty['persona']][field], novelty['pre'])
                    self.assertIn(after[novelty['persona']][field], novelty['post'])
                self.assertEqual(insight['pre'], before[insight['persona']]['Insight'])
                self.assertEqual(insight['post'], after[insight['persona']]['Insight'])
                self.assertIn(before[verdict['persona']]['Verdict rationale'], verdict['pre'])
                self.assertIn(after[verdict['persona']]['Verdict rationale'], verdict['post'])

    def test_multiline_novelty_is_not_truncated(self):
        markdown = '#### Perspective 1\n\n**Novelty by dimension**\n\n- **Methodological** First line.\nContinuation line.\n- **Empirical** Empirical text.\n- **Theoretical** Theory text.\n- **Policy** Policy text.\n\n**Insight**\n\nInsight.'
        fields = perspective_fields(markdown)['Perspective 1']
        self.assertIn('Continuation line.', fields['Methodological novelty'])
        self.assertEqual(fields['Empirical novelty'], 'Empirical text.')

    def test_missing_selected_persona_is_not_silently_resampled(self):
        left, right = effective_pair('feds-2019-002')
        self.assertEqual(comparison_cards(left, right, {'Insight': 'Perspective 99'}), [])


if __name__ == '__main__':
    unittest.main()
