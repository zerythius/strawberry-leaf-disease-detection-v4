"""Regression tests for the packaged model and the web adapter."""
import base64
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from inferensi import CLASSES, Predictor
from kondisi import INFO_PENYAKIT
from skrining import screen

ROOT = Path(__file__).resolve().parents[1]


def example(name):
    raw = (ROOT / "contoh" / f"{name}.png").read_bytes()
    return {"id": str(name), "photo": base64.b64encode(raw).decode("ascii")}


class TestWeb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.predictor = Predictor()

    def test_nine_examples(self):
        self.assertEqual(self.predictor.labels, CLASSES)
        for index, label in enumerate(CLASSES, 1):
            with self.subTest(index=index):
                result = screen(example(index), self.predictor)
                self.assertEqual(result["label"], label)
                self.assertEqual(result["status"], "diterima")
                self.assertEqual(list(result["scores"]), CLASSES)
                self.assertAlmostEqual(sum(result["scores"].values()), 1.0)
                self.assertGreaterEqual(result["max"], self.predictor.threshold)
                self.assertNotIn("photo", result)
                for field in ("nama", "gejala", "saran"):
                    self.assertTrue(INFO_PENYAKIT[label][field])

    def test_confidence_and_retry(self):
        good = screen(example(3), self.predictor)
        self.assertAlmostEqual(100 * good["max"], 97.81, places=2)
        low = screen(example("ragu"), self.predictor)
        self.assertEqual(low["status"], "tidak yakin")
        self.assertLess(low["max"], self.predictor.threshold)
        self.assertAlmostEqual(100 * low["max"], 59.16, places=2)

    def test_reject_invalid_requests(self):
        for event in (None, {}, {"id": "<script>"}, {"id": "empty", "photo": ""},
                      {"id": "bad", "photo": "!not-b64!"}, {"id": "invalid", "photo": "ZmFrZQ=="}):
            result = screen(event, self.predictor)
            self.assertIn("error", result)
            self.assertNotIn("scores", result)

    def test_concurrent_photos(self):
        samples = [3, 6, 7, 1, 8, 4] * 2
        with ThreadPoolExecutor(max_workers=3) as pool:
            outputs = pool.map(lambda n: screen(example(n), self.predictor), samples)
            for index, result in zip(samples, outputs):
                self.assertEqual(result["id"], str(index))
                self.assertEqual(result["label"], CLASSES[index - 1])


if __name__ == "__main__":
    unittest.main()
