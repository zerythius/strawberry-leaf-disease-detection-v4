"""Evaluasi TFLite tanpa jaringan, dengan atau tanpa subfolder label."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from sklearn.metrics import ConfusionMatrixDisplay, precision_recall_fscore_support

from inferensi import EXTS, ROOT, Predictor, read_rgb


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--images", type=Path, default=ROOT / "field_test")
    ap.add_argument(
        "--model", type=Path, help="File .tflite, bawaan mengikuti aplikasi"
    )
    ap.add_argument("--labels", type=Path)
    ap.add_argument("--calib", type=Path)
    ap.add_argument("--threshold", type=float)
    ap.add_argument("--out", type=Path, default=Path("hasil_uji.csv"))
    ap.add_argument("--png", type=Path, default=Path("hasil_cm.png"))
    args = ap.parse_args()
    if not args.images.is_dir():
        ap.error(f"Folder tidak ditemukan {args.images}")
    predictor = Predictor(args.model, args.labels, args.calib, args.threshold)
    labels = predictor.labels
    print(predictor.path, "T =", predictor.temperature, "ambang =", predictor.threshold)
    if not predictor.calibrated:
        print("Model lama tanpa calibration.json.")
    files = sorted(
        p for p in args.images.rglob("*") if p.is_file() and p.suffix.lower() in EXTS
    )
    unknown = {
        p.relative_to(args.images).parts[0] for p in files if p.parent != args.images
    } - set(labels)
    if unknown:
        ap.error(
            f"Folder di luar label model {unknown}. Periksa run yang aktif dan nama folder."
        )
    rows = []
    for path in files:
        rel = path.relative_to(args.images)
        try:
            im = read_rgb(path)
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
            print("Dilewati", rel, exc)
            continue
        label, p, status = predictor.predict(im)
        rows.append(
            {
                "file": rel.as_posix(),
                "label_sebenarnya": rel.parts[0] if len(rel.parts) > 1 else "",
                "prediksi": label,
                "keyakinan": p.max(),
                "status": status,
                "run": predictor.path.parent.name,
                "temperature": predictor.temperature,
                "threshold": predictor.threshold,
                "top3": " | ".join(
                    f"{labels[i]} {p[i]:.2%}" for i in (-p).argsort()[:3]
                ),
            }
        )
    if not rows:
        ap.error("Tidak ada gambar yang dapat dibaca.")
    args.out.parent.mkdir(exist_ok=True, parents=True)
    table = pd.DataFrame(rows)
    table.to_csv(args.out, index=False, encoding="utf-8-sig")
    df = table[table.label_sebenarnya != ""]
    print(args.out, len(table), "foto valid,", len(df), "berlabel")
    if df.empty:
        print("Tanpa label, hanya prediksi disimpan.")
        return
    actual, pred = df.label_sebenarnya, df.prediksi
    pr, rec, f1, n = precision_recall_fscore_support(
        actual, pred, labels=labels, zero_division=0
    )
    metrics = pd.DataFrame(
        {"kelas": labels, "n": n, "precision": pr, "recall": rec, "f1": f1}
    )
    present = n > 0
    correct = actual == pred
    high = df.status != "tidak yakin"
    metrics.loc[len(labels)] = [
        "macro",
        len(df),
        pr[present].mean(),
        rec[present].mean(),
        f1[present].mean(),
    ]
    metrics.loc[len(labels), "accuracy"] = correct.mean()
    metrics.loc[len(labels), "coverage"] = high.mean()
    metrics.loc[len(labels), "accuracy_confident"] = (
        correct[high].mean() if high.any() else np.nan
    )
    summary = args.out.with_name(args.out.stem + "_metrik.csv")
    metrics.to_csv(summary, index=False, encoding="utf-8-sig")
    print(metrics.round(4).to_string(index=False))
    fig, ax = plt.subplots(figsize=(12, 10), layout="constrained")
    ConfusionMatrixDisplay.from_predictions(
        actual,
        pred,
        labels=labels,
        xticks_rotation=45,
        values_format="d",
        cmap="Blues",
        ax=ax,
        colorbar=False,
    )
    plt.setp(ax.get_xticklabels(), ha="right", rotation_mode="anchor")
    ax.set(
        title=f"Uji lapangan • {predictor.path.parent.name} • n = {len(df)}",
        xlabel="Prediksi",
        ylabel="Label sebenarnya",
    )
    args.png.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(args.png, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(summary, args.png)


if __name__ == "__main__":
    main()
