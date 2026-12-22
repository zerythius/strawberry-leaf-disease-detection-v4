"""Informasi skrining dalam bahasa Indonesia dari aplikasi Periksa Stroberi."""

from inferensi import NEG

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


