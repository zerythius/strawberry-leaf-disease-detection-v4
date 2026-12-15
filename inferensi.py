"""Kontrak bersama notebook, aplikasi dan evaluasi offline."""

import json
import threading
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent / "stroberi"
RUN = "run_9kelas_v4"
CLASSES = [
    "healthy",
    "angular_leafspot",
    "anthracnose_fruit_rot",
    "blossom_blight",
    "calciumdeficiency",
    "gray_mold",
    "leaf_scorch",
    "leaf_spot",
    "powdery_mildew_fruit",
]
NEG = "bukan_stroberi"
EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
SIZE = 224
MODEL = "model_stroberi.tflite"


def pick_run(base=ROOT / "output"):
    for name in (RUN, "run_v4", "run_5kelas_v2"):
        folder = base / name
        required = [MODEL, "labels.json"] + (
            ["calibration.json"] if name == RUN else []
        )
        if all((folder / file).is_file() for file in required):
            return folder
    raise FileNotFoundError(f"Tidak ada paket model lengkap di {base}.")


def read_rgb(source):
    with Image.open(source) as im:
        return ImageOps.exif_transpose(im).convert("RGB")


def pixels(im):
    return np.asarray(
        im.resize((SIZE, SIZE), Image.Resampling.BILINEAR), dtype=np.float32
    )


def calibrate(p, temperature):
    z = np.log(np.clip(np.asarray(p, dtype=np.float64), 1e-30, 1)) / temperature
    exp = np.exp(z - z.max(axis=-1, keepdims=True))
    return exp / exp.sum(axis=-1, keepdims=True)


class Predictor:
    def __init__(self, model=None, labels=None, calib=None, threshold=None):
        if model is None:
            model = pick_run() / MODEL
        self.path = Path(model)
        folder = self.path.parent
        names = json.loads(Path(labels or folder / "labels.json").read_text("utf8"))
        if isinstance(names, dict):
            names = [names[str(i)] for i in range(len(names))]
        if (
            not isinstance(names, list)
            or not names
            or not all(isinstance(x, str) and x for x in names)
            or len(set(names)) != len(names)
        ):
            raise ValueError("labels.json tidak valid.")
        self.labels = names
        file = Path(calib or folder / "calibration.json")
        current = folder.name == RUN or set(CLASSES).issubset(names)
        if current and names not in (CLASSES, CLASSES + [NEG]):
            raise ValueError("Urutan label run baru salah.")
        self.calibrated = file.is_file()
        if self.calibrated or current or calib:
            data = json.loads(file.read_text("utf8"))
            if data.get("labels", names) != names:
                raise ValueError("Kalibrasi berasal dari kelas berbeda.")
            self.temperature = float(data["temperature"])
            self.threshold = float(data["threshold"])
        else:
            self.temperature, self.threshold = 1.0, 0.60
        if threshold is not None:
            self.threshold = float(threshold)
        if (
            not np.isfinite(self.temperature)
            or self.temperature <= 0
            or not 0.60 <= self.threshold <= 1
        ):
            raise ValueError("Periksa temperature (>0) dan threshold (0.60–1).")
        try:
            from ai_edge_litert.interpreter import Interpreter
        except ImportError:
            from tensorflow.lite import Interpreter
        self.lock = threading.Lock()
        self.engine = Interpreter(model_path=str(self.path))
        self.engine.allocate_tensors()
        (self.inp,) = self.engine.get_input_details()
        (self.out,) = self.engine.get_output_details()
        for detail, shape in [
            (self.inp, (1, SIZE, SIZE, 3)),
            (self.out, (1, len(names))),
        ]:
            if tuple(detail["shape"]) != shape or detail["dtype"] != np.float32:
                raise ValueError(
                    f"Tensor harus float32 {shape}, periksa model dan label."
                )

    def raw(self, x):
        with self.lock:
            self.engine.set_tensor(self.inp["index"], np.asarray(x, np.float32)[None])
            self.engine.invoke()
            p = self.engine.get_tensor(self.out["index"])[0].copy()
        if (
            not np.isfinite(p).all()
            or p.min() < 0
            or not np.isclose(p.sum(), 1, atol=1e-4)
        ):
            raise ValueError("Keluaran bukan probabilitas softmax.")
        return p

    def predict(self, im):
        p = calibrate(self.raw(pixels(im)), self.temperature)
        label = self.labels[p.argmax()]
        status = "diterima"
        if p.max() < self.threshold:
            status = "tidak yakin"
        elif label in (NEG, "bukan_daun_stroberi"):
            status = "ditolak"
        return label, p, status
