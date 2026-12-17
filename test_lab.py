import unittest
import numpy as np
from lab import v4


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV4(unittest.TestCase):
    def test_experiment(self):
        r = v4()
        check(r['routes'].sum(axis=1), [1, 1])
        check(np.count_nonzero(r['routes'], axis=1), [2, 2])
        check(r['replay'], [[.7, 1.7], [-.3, 1.9]])
        parts = [r[k] for k in ('router', 'expert', 'interaction', 'shared')]
        check(parts, [-1, 1, 1.2, .3])
        check(r['replay'][0, 0] + sum(parts), r['full'])
        check(r['full'], 2.2)


if __name__ == "__main__":
    unittest.main()
