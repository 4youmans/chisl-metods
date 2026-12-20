import importlib.util
from pathlib import Path
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load(lesson):
    file = ROOT / f"lesson_{lesson:02}" / "homework" / f"hw-{lesson}.py"
    spec = importlib.util.spec_from_file_location(f"lesson_{lesson}", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class NumericalMethods(unittest.TestCase):
    def test_errors(self):
        m = load(1)
        self.assertEqual(m.errors(9, 10), (1, 0.1))
        self.assertEqual(m.errors(0, 0), (0, 0))

    def test_bisection(self):
        m = load(8)
        root, _ = m.bisect_root(lambda x: x*x-2, 1, 2, 1e-10)
        self.assertAlmostEqual(root, 2**0.5, places=9)
        self.assertEqual(m.bisect_root(lambda x: x, 0, 2), (0, []))
        with self.assertRaises(ValueError):
            m.bisect_root(lambda x: x*x+1, 0, 2)

    def test_gaussian(self):
        m = load(10)
        x, swaps = m.gaussian([[0, 2], [1, 1]], [4, 3])
        np.testing.assert_allclose(x, [1, 2])
        self.assertEqual(swaps, 1)
        with self.assertRaises(ValueError):
            m.gaussian([[1, 2], [2, 4]], [3, 6])

    def test_jacobi(self):
        m = load(11)
        a = np.array([[4., 1.], [1., 3.]])
        b = np.array([1., 2.])
        x, history, converged = m.jacobi(a, b)
        self.assertTrue(converged)
        np.testing.assert_allclose(a@x, b, atol=1e-8)
        self.assertLess(history[-1][1], history[0][1])

    def test_interpolation(self):
        m = load(12)
        xs, ys = [0, 1, 2], [0, 1, 4]
        self.assertEqual(m.linear(xs, ys, 0.5), 0.5)
        self.assertAlmostEqual(m.lagrange(xs, ys, 1.5), 2.25)
        self.assertEqual(m.linear(xs, ys, 2), 4)
        with self.assertRaises(ValueError):
            m.linear(xs, ys, 3)
        with self.assertRaises(ValueError):
            m.lagrange([0, 0], [1, 2], 0)


if __name__ == "__main__":
    unittest.main()
