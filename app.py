"""Antarmuka Streamlit untuk skrining visual stroberi."""

from io import BytesIO

import streamlit as st
from PIL import Image

from inferensi import CLASSES, MODEL, NEG, RUN, Predictor, pick_run, read_rgb

st.set_page_config(page_title="Periksa Stroberi", page_icon="🍓", layout="wide")


def info(nama, gejala, saran):
    return {"nama": nama, "gejala": gejala, "saran": saran}


INFO_PENYAKIT = {
    "healthy": info(
        "Tampak sehat",
        "Tidak tampak gejala khas pada bagian yang difoto.",
        "Periksa juga bawah daun, bunga dan buah lain secara berkala. Jaga kebersihan kebun.",
    ),
    "angular_leafspot": info(
        "Bercak daun bersudut",
        "Bercak basah dibatasi tulang daun, tampak tembus cahaya jika diterawang.",
        "Hindari menyentuh tanaman basah. Kurangi percikan air dan bersihkan alat antarpetak.",
    ),
    "anthracnose_fruit_rot": info(
        "Busuk buah antraknosa",
        "Bercak cekung gelap, kadang dengan massa jingga atau merah muda di tengah.",
        "Pisahkan buah bergejala, gunakan mulsa bersih dan arahkan air ke pangkal tanaman.",
    ),
    "blossom_blight": info(
        "Hawar bunga",
        "Bunga menjadi cokelat atau hitam, mengering dan gagal membentuk buah.",
        "Singkirkan bunga rusak saat kering, perbaiki aliran udara dan periksa kemungkinan kerusakan cuaca bersama penyuluh.",
    ),
    "calciumdeficiency": info(
        "Dugaan kekurangan kalsium",
        "Tepi daun muda mengering atau terbakar. Daun baru dapat berubah bentuk.",
        "Jaga kelembapan media tetap stabil. Periksa akar, pH dan hasil uji hara sebelum mengubah pemupukan.",
    ),
    "gray_mold": info(
        "Kapang abu-abu",
        "Jaringan melunak dan kecokelatan, sering diselimuti kapang abu-abu berbulu.",
        "Pisahkan buah busuk dari panen sehat. Bersihkan sisa tanaman dan tingkatkan ventilasi.",
    ),
    "leaf_scorch": info(
        "Gosong daun",
        "Bintik kecil ungu kemerahan menyatu, lalu tepi daun tampak kering seperti terbakar.",
        "Buang daun mati saat tanaman kering. Kurangi kelembapan tajuk dan hindari penyiraman dari atas.",
    ),
    "leaf_spot": info(
        "Bercak daun",
        "Bercak bulat bertepi ungu dengan bagian tengah pucat atau keabu-abuan.",
        "Bersihkan daun sakit dan sisa tanaman. Atur jarak tanaman agar daun cepat kering.",
    ),
    "powdery_mildew_fruit": info(
        "Embun tepung pada buah",
        "Lapisan putih menyerupai tepung pada buah. Biji tampak menonjol dan buah dapat berubah bentuk.",
        "Pisahkan buah bergejala, periksa bawah daun dan perbaiki sirkulasi udara.",
    ),
    NEG: info(
        "Objek di luar kategori stroberi",
        "Model tidak mengenali bagian tanaman stroberi dengan jelas.",
        "Ambil ulang foto satu daun, bunga atau buah stroberi yang memenuhi bingkai.",
    ),
    "powdery_mildew_leaf": info(
        "Embun tepung pada daun",
        "Serbuk putih di bawah daun dengan tepi menggulung.",
        "Periksa daun sekitar dan perbaiki ventilasi di antara tanaman.",
    ),
    "bukan_daun_stroberi": info(
        "Di luar kategori daun",
        "Model lama tidak mengenali daun stroberi.",
        "Foto ulang satu daun stroberi dengan pencahayaan merata.",
    ),
}


@st.cache_resource
def load(folder, version):
    return Predictor(folder / MODEL)


st.title("🍓 Periksa Stroberi")
try:
    folder = pick_run()
    version = tuple(
        (f.name, f.stat().st_mtime_ns)
        for f in (folder / MODEL, folder / "labels.json", folder / "calibration.json")
        if f.is_file()
    )
    predictor = load(folder, version)
except (OSError, ValueError, RuntimeError, KeyError, TypeError, ImportError) as exc:
    st.error(f"Paket model gagal dibaca. {exc}")
    st.stop()

if set(CLASSES).issubset(predictor.labels):
    subject = "bagian tanaman stroberi (daun, bunga, atau buah)"
else:
    subject = "daun stroberi"
    st.warning(
        f"Model lama aktif. Hanya gunakan foto daun. Model {RUN} belum tersedia."
    )
st.write(f"Foto satu {subject} dengan cahaya merata. Pastikan gejala terlihat jelas.")
st.caption(
    f"{folder.name} · {len(predictor.labels)} kelas · Ambang {predictor.threshold:.2%} · "
    + ("Terkalibrasi" if predictor.calibrated else "Tanpa kalibrasi")
)
if NEG not in predictor.labels and "bukan_daun_stroberi" not in predictor.labels:
    st.caption("Model ini belum dilatih untuk menolak foto di luar kategori.")
left, right = st.columns(2, gap="large")
with left, st.container(border=True):
    st.subheader("Foto tanaman")
    mode = st.radio(
        "Sumber",
        ["Unggah foto", "Kamera"],
        horizontal=True,
        label_visibility="collapsed",
    )
    file = (
        st.file_uploader(
            f"Pilih foto {subject}", type=["jpg", "jpeg", "png", "webp", "bmp"]
        )
        if mode == "Unggah foto"
        else st.camera_input(f"Foto {subject}")
    )
    image = None
    if file is not None:
        try:
            image = read_rgb(BytesIO(file.getvalue()))
            st.image(image, width="stretch")
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError):
            st.error("Foto tidak dapat dibaca. Coba file lain atau perkecil ukurannya.")
with right, st.container(border=True):
    st.subheader("Hasil pemeriksaan")
    if image is None:
        st.info("Unggah atau ambil foto untuk memulai.")
    else:
        try:
            with st.spinner("Memeriksa foto…"):
                label, p, status = predictor.predict(image)
        except (ValueError, RuntimeError) as exc:
            st.error(str(exc))
            st.stop()
        item = INFO_PENYAKIT.get(
            label,
            info(label, "Informasi belum tersedia.", "Konsultasikan dengan penyuluh."),
        )
        if status == "tidak yakin":
            st.warning(
                "Model tidak yakin. Ambil ulang foto yang tajam dari sudut berbeda."
            )
        else:
            if status == "ditolak":
                st.warning(item["nama"])
            else:
                st.success(item["nama"])
            st.markdown("**Ciri umum**")
            st.write(item["gejala"])
            st.markdown("**Saran awal**")
            st.write(item["saran"])
        st.metric("Skor tertinggi", f"{p.max():.2%}")
        with st.expander("Semua skor model"):
            for i in (-p).argsort():
                key = predictor.labels[i]
                title = INFO_PENYAKIT.get(key, {}).get("nama", key)
                st.progress(float(p[i]), text=f"{title} · {p[i]:.2%}")
st.caption(
    "Hasil ini hanya untuk skrining awal. Konfirmasikan penyebab gejala dengan penyuluh sebelum menentukan penanganan."
)
