import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import model
import analyze


class SurveyChecks(unittest.TestCase):
    def test_data(self):
        analyze.check()

    def test_retention(self):
        self.assertEqual([round(x, 1) for _, x in analyze.gains()], [65.4, 17.5, 6.1, 3.8])

    def test_request(self):
        self.assertEqual(model.request_ms(2, 10, 4, 1, 2, 3), 15)
        self.assertEqual(model.request_ms(2, 10, 4, 7, 2, 3), 27)

    def test_memory(self):
        self.assertAlmostEqual(model.memory_gb(16.06, 32, 4096, 128), 33.239869184)

    def test_limit(self):
        batch, limit = model.crossover(0)
        self.assertAlmostEqual(batch, 31.2)
        self.assertEqual(round(limit), 3927)
        self.assertTrue(math.isinf(model.crossover(4096)[0]))
        self.assertGreater(model.crossover(2048)[0], batch)

    def test_fraction(self):
        self.assertAlmostEqual(model.stage_speedup(0.5, 2), 4/3)
        with self.assertRaises(ValueError):
            model.stage_speedup(1.1, 2)
        with self.assertRaises(ValueError):
            model.crossover(-1)

    def test_scienceqa(self):
        self.assertEqual({k: round(v, 2) for k, v in analyze.losses()},
                         {'NAT': 7.64, 'TXT': 8.36, 'IMG': 16.24, 'Overall': 9.20})

    def test_layerskip(self):
        rows = [r for r in analyze.rows('benchmarks') if r['panel'] == '6d']
        self.assertEqual([float(r['value_b']) for r in rows if r['unit'] == 'x'], [1.86, 1.81])
        self.assertEqual([(r['value_a'], r['value_b']) for r in rows if r['unit'] == 'tok/s'],
                         [('62.7', '127.9'), ('37.2', '70.2')])

    def test_table_s1(self):
        rows = analyze.rows('benchmarks')
        self.assertEqual([float(r['value_b']) for r in rows if r['variant_b'] == 'MiniKV-Pyramid'], [34.65])
        self.assertEqual([float(r['value_b']) for r in rows if r['variant_b'] == 'ECHO'], [1.14, 14.4])
        self.assertEqual([round(100*(float(r['value_b'])/float(r['value_a'])-1))
                          for r in rows if r['panel'] == '7a' and 'different settings' not in r['model_or_workload']],
                         [-39, -14, -24, -45])

    def test_magicdec(self):
        self.assertEqual([float(r['speedup']) for r in analyze.rows('magicdec')],
                         [.95, 1.01, 1, .94, 1.13, 1.20, 1.30, 1.32, 1.27, 1.38, 1.51, 1.60])

    def test_both_curves(self):
        for draft, start, end in [(2, 52, 2356.3), (4, 31.2, 3927.2)]:
            batch, limit = model.crossover(0, draft)
            self.assertAlmostEqual(batch, start)
            self.assertEqual(round(limit, 1), end)
            for n in [0, 1024, 2048]:
                b, _ = model.crossover(n, draft)
                self.assertAlmostEqual((16.06e9+b*n*131072)/2e12, (draft+1)*b*16.06e9/312e12)
            self.assertTrue(math.isinf(model.crossover(math.ceil(limit), draft)[0]))

    def test_reference_order(self):
        refs = analyze.rows('references')
        self.assertTrue(all(r['id'] == r['zh_id'] for r in refs))
        self.assertEqual([r['key'] for r in refs[68:70]],
                         ['xia2024speculative', 'zhou2024efficientinference'])
        self.assertEqual(refs[70]['key'], 'wang2024modelcompression')
        self.assertEqual(sum('Prior surveys' in r['sections'] for r in refs), 15)
        self.assertNotIn('Serving systems', next(r for r in refs if r['key'] == 'wang2024q')['sections'])

    def test_site_data(self):
        import json
        text = (analyze.ROOT / 'site/data.js').read_text(encoding='utf-8')
        data = json.loads(text.split('const DATA = ', 1)[1].strip().rstrip(';'))
        for table in ['benchmarks', 'interactions', 'retention', 'magicdec', 'references']:
            self.assertEqual(analyze.rows(table), data[table])
        for d in (2, 4):
            self.assertEqual(list(model.crossover(0, d)), data['limits'][str(d)])
            self.assertEqual(list(model.crossover(0, d, gflop=16.0)), data['fit'][str(d)])
        for lang in ['en', 'zh']:
            readme = 'README_zh.md' if lang == 'zh' else 'README.md'
            abstract = data['abstracts'][lang]
            self.assertTrue(abstract.strip())
            self.assertEqual((analyze.ROOT / readme).read_text(encoding='utf-8').count(abstract), 1)
            self.assertEqual(len(data['figures'][lang]), 10)
            for n in range(1, 11):
                self.assertTrue((analyze.ROOT / 'assets' / lang / f'fig{n:02d}.png').is_file())

    def test_plotted_curve_approximation(self):
        for draft, n, observed in [(4, 0, 31.317), (4, 1560.62, 52.096),
                                    (4, 3140.38, 158.662), (2, 0, 52.195),
                                    (2, 1266.14, 113.303)]:
            self.assertAlmostEqual(model.crossover(n, draft, gflop=16.0)[0], observed, delta=0.04)

    def test_survey_citation(self):
        root = analyze.ROOT
        bib = (root / 'CITATION.bib').read_text(encoding='utf-8').strip()
        page = (root / 'index.html').read_text(encoding='utf-8')
        cff = (root / 'CITATION.cff').read_text(encoding='utf-8')
        self.assertIn(f'<code id="citation">{bib}</code>', page)
        self.assertIn('preferred-citation:', cff)
        self.assertIn('10.48550/arXiv.2612.27335', cff)
        self.assertIn('10.48550/arXiv.2612.27335', bib)
        for filename in ['README.md', 'README_zh.md', 'index.html']:
            text = (root / filename).read_text(encoding='utf-8')
            self.assertIn(bib, text)
            for path in ['abs', 'pdf']:
                self.assertIn(f'href="https://arxiv.org/{path}/2612.27335"', text)
            for filename in ['CITATION.bib', 'data/references.bib']:
                self.assertIn(f'href="{filename}"', text)
