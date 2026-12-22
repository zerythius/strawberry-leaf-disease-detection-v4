"""Bridge between the UI and the existing calibrated TFLite predictor."""

import base64
import binascii
import re
from io import BytesIO

from PIL import Image

from inferensi import read_rgb

LIMIT_MB = 12
LIMIT_BYTES = LIMIT_MB * 1024**2
MAX_PIXELS = 50_000_000
FORMATS = ("JPEG", "PNG", "WEBP", "BMP")


def screen(event, model):
    """Return JSON primitives only. Do not persist uploads or base64 inputs."""
    if not isinstance(event, dict) or not isinstance(event.get("id"), str):
        return {"error": "Permintaan tidak dikenali. Silakan pilih foto lagi."}
    request_id = event["id"]
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,60}", request_id):
        return {"error": "Kode pemeriksaan tidak dikenali."}

    def fail(message):
        return {"id": request_id, "error": message}

    payload = event.get("photo")
    if not isinstance(payload, str) or not payload:
        return fail("Pilih satu foto tanaman untuk memulai.")
    if len(payload) > 4 * ((LIMIT_BYTES + 2) // 3):
        return fail(f"Ukuran foto melebihi {LIMIT_MB} MB. Coba perkecil berkas.")
    try:
        binary = base64.b64decode(payload, validate=True)
        if len(binary) > LIMIT_BYTES:
            return fail(f"Ukuran foto melebihi {LIMIT_MB} MB.")
        with Image.open(BytesIO(binary), formats=FORMATS) as im:
            if im.width * im.height > MAX_PIXELS:
                return fail("Resolusi foto terlalu besar. Gunakan foto di bawah 50 megapiksel.")
            if getattr(im, "is_animated", False):
                return fail("Gunakan satu foto diam.")
        photo = read_rgb(BytesIO(binary))
    except (ValueError, OSError, SyntaxError, binascii.Error, Image.DecompressionBombError):
        return fail("Foto tidak terbaca. Pilih berkas JPG, PNG, WebP, atau BMP yang valid.")

    try:
        label, probs, status = model.predict(photo)
    except (ValueError, RuntimeError, OSError):
        return fail("Pemeriksaan gagal. Coba lagi atau periksa paket model.")
    return {
        "id": request_id,
        "status": status,
        "label": label,
        "max": float(probs.max()),
        "scores": dict(zip(model.labels, map(float, probs))),
        "width": photo.width,
        "height": photo.height,
    }
