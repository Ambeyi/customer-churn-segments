import unittest
from metrics import evaluate


class MetricTests(unittest.TestCase):
    def test_known_confusion(self):
        r = evaluate([1, 0, 1, 0], [.9, .8, .2, .1], .5)
        self.assertEqual([r[k] for k in ['tp', 'fp', 'tn', 'fn']], [1, 1, 1, 1])
        self.assertEqual(r['f1'], .5)
        self.assertEqual(r['error_cost'], 6)

    def test_equality_selects(self):
        self.assertEqual(evaluate([1], [.5], .5)['tp'], 1)

    def test_no_selected(self):
        r = evaluate([1, 0], [.1, .2], .9)
        self.assertIsNone(r['precision'])
        self.assertEqual(r['recall'], 0)

    def test_single_class(self):
        self.assertIsNone(evaluate([0], [.1], .5)['recall'])
        self.assertIsNone(evaluate([1], [.9], .5)['specificity'])

    def test_costs(self):
        self.assertEqual(evaluate([0, 1], [1, 0], .5, 2, 7)['error_cost'], 9)

    def test_invalid(self):
        for labels, scores in [([], []), ([1], []), ([2], [.1]), ([1], [float('nan')]), ([0], [1.1])]:
            with self.assertRaises(ValueError):
                evaluate(labels, scores, .5)
        for threshold in [-.1, 1.1, float('inf')]:
            with self.assertRaises(ValueError):
                evaluate([1], [.5], threshold)
        with self.assertRaises(ValueError):
            evaluate([1], [.5], .5, -1)

    def test_endpoints(self):
        self.assertEqual(evaluate([0, 1], [0, 1], 0)['selected'], 2)
        self.assertEqual(evaluate([0, 1], [0, 1], 1)['selected'], 1)


if __name__ == '__main__':
    unittest.main()
