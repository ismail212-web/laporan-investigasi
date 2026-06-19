"""
Laporan Investigasi Lapangan — YesssCredit
Streamlit App untuk pengisian formulir investigasi kredit digital
"""

import streamlit as st
import pandas as pd
from datetime import date
from io import BytesIO

st.set_page_config(
    page_title="Laporan Investigasi Lapangan",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.main-header {
    background: linear-gradient(135deg, #1a237e 0%, #283593 60%, #1565c0 100%);
    padding: 28px 32px; border-radius: 14px; margin-bottom: 28px; color: white;
}
.main-header h1 { margin:0; font-size:26px; font-weight:700; }
.main-header p  { margin:6px 0 0; font-size:14px; opacity:0.85; }
.section-title {
    display:flex; align-items:center; gap:10px;
    font-size:15px; font-weight:700; color:#1a237e;
    margin-bottom:16px; padding-bottom:10px; border-bottom:2px solid #e8f0fe;
}
.badge { background:#1a237e; color:white; border-radius:6px; padding:2px 10px; font-size:12px; font-weight:700; }
.badge-tag { background:#e8f0fe; color:#1a237e; border-radius:20px; padding:3px 12px; font-size:12px; font-weight:600; }
.q-label { font-size:13.5px; font-weight:600; color:#37474f; margin:14px 0 4px; }
.q-sub   { font-size:12px; color:#78909c; margin-bottom:6px; font-style:italic; }
.info-box { background:#e8f0fe; border-left:4px solid #1a237e; border-radius:6px;
            padding:12px 16px; font-size:13px; color:#1a237e; margin:10px 0; }
[data-testid="stSidebar"] { background:#f8f9ff; border-right:1.5px solid #e8ecf0; }
.stButton > button {
    background: linear-gradient(135deg, #1a237e, #1565c0);
    color:white; border:none; border-radius:8px;
    font-weight:600; padding:10px 24px; font-size:14px; width:100%;
}
hr { border:none; border-top:1.5px solid #e8ecf0; margin:24px 0; }
</style>
""",
    unsafe_allow_html=True,
)

# ── Session state defaults ────────────────────────────────────────────────────
DEFAULTS = {
    "nama_klien": "",
    "no_kontrak": "",
    "tgl_investigasi": date.today(),
    "nama_investigator": "",
    "cabang": "",
    "status_aset": "DITERIMA",
    "a1": "",
    "a1_ket": "",
    "a2_s1": "",
    "a2_h1": "",
    "a2_i1": "",
    "a2_s2": "",
    "a2_h2": "",
    "a2_i2": "",
    "a3": "",
    "a3_lama": "",
    "a3_pk": "",
    "a3_pm": "",
    "b1": "",
    "b_pk": "",
    "b_pm": "",
    "b_kerja": "",
    "b_nohp": "",
    "b2": "",
    "b3": "",
    "b4": "",
    "c1": "",
    "c2": "",
    "c3_ll": "",
    "c3_ar": "",
    "c4_jt": "",
    "c4_as": "",
    "c5": "",
    "d1": "",
    "d2_p": "",
    "d2_b": "",
    "e1": "",
    "e2_p": "",
    "e3_k": "",
    "e3_km": "",
    "e3_h": "",
    "e4": "",
    "f1": "",
    "f2_p": "",
    "f3_s": "",
    "f3_h": "",
    "f3_n": "",
    "f4": "",
    "f5": "",
    "f6t": "",
    "f6_im": "",
    "f6_imd": "",
    "f7": "",
    "f8": "",
    "f9": "",
    "f10": "",
    "g1_d": "",
    "g1_m": "",
    "g2_s": "",
    "g2_cl": "",
    "g3": "",
    "g4": "",
    "g5_u": "",
    "g5_p": "",
    "g6": "",
    "g7_m": "Cash",
    "g7_b": "",
    "g8": "",
    "g9": "",
    "catatan": "",
    "ttd_tempat": "",
    "ttd_nama": "",
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Helpers ───────────────────────────────────────────────────────────────────
def sec(icon, title, badge=""):
    bdg = f'<span class="badge-tag">{badge}</span>' if badge else ""
    st.markdown(
        f'<div class="section-title"><span class="badge">{icon}</span>{title}{bdg}</div>',
        unsafe_allow_html=True,
    )


def ql(text, sub=""):
    st.markdown(f'<div class="q-label">{text}</div>', unsafe_allow_html=True)
    if sub:
        st.markdown(f'<div class="q-sub">{sub}</div>', unsafe_allow_html=True)


def yn(key, label=""):
    return st.radio(
        label or key,
        ["— Pilih —", "Ya", "Tidak", "Tidak Tahu"],
        key=key,
        horizontal=True,
        label_visibility="collapsed",
    )


STATUS_BG = {
    "DITERIMA": ("#e8f5e9", "#2e7d32"),
    "DIJUAL": ("#fff8e1", "#f57f17"),
    "UOPD": ("#fce4ec", "#c62828"),
    "GESTUN": ("#ede7f6", "#4527a0"),
}

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔍 Investigasi Lapangan")
    st.markdown("---")
    st.markdown("**Tipe Kasus / Status Aset**")
    opts = {
        "✅ DITERIMA — Digunakan Sendiri": "DITERIMA",
        "💸 DIJUAL — Aset Dijual": "DIJUAL",
        "⚠️ UOPD — Data Dipinjamkan": "UOPD",
        "🔴 GESTUN — Gesek Tunai": "GESTUN",
    }
    sel = st.radio(
        "status", list(opts.keys()), key="status_radio", label_visibility="collapsed"
    )
    st.session_state["status_aset"] = opts[sel]
    st.markdown("---")
    st.markdown("**Seksi Formulir**")
    for s in [
        "📋 Identitas",
        "A. Eksistensi",
        "B. Keluarga",
        "C. Aplikasi",
        "D/E/F/G. Verifikasi",
        "📎 Foto",
        "✍️ TTD",
    ]:
        st.markdown(f"&nbsp;&nbsp;• {s}", unsafe_allow_html=True)
    st.markdown("---")
    st.caption("YesssCredit · Sistem Investigasi Digital")

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="main-header">
  <h1>🔍 Laporan Investigasi Lapangan</h1>
  <p>YesssCredit — Formulir Investigasi Kredit Digital · Isi dengan lengkap dan akurat</p>
</div>""",
    unsafe_allow_html=True,
)

# ── IDENTITAS ─────────────────────────────────────────────────────────────────
sec("📋", "Identitas Laporan")
c1, c2, c3 = st.columns(3)
with c1:
    st.text_input(
        "Nama Klien *", key="nama_klien", placeholder="Nama lengkap sesuai KTP"
    )
    st.text_input("No. Kontrak", key="no_kontrak", placeholder="Nomor kontrak kredit")
with c2:
    st.date_input("Tanggal Investigasi *", key="tgl_investigasi")
    st.text_input(
        "Nama Investigator *",
        key="nama_investigator",
        placeholder="Nama petugas lapangan",
    )
with c3:
    st.text_input("Cabang / Area", key="cabang", placeholder="Nama cabang")
    bg, fg = STATUS_BG.get(st.session_state["status_aset"], ("#e8ecf0", "#333"))
    st.markdown(
        f"""<div style="margin-top:8px;padding:10px 14px;border-radius:8px;
        font-size:13px;font-weight:600;background:{bg};color:{fg};border:1px solid {fg}44;">
        Status Aset: {st.session_state['status_aset']}</div>""",
        unsafe_allow_html=True,
    )

st.markdown("<hr>", unsafe_allow_html=True)

# ── SEKSI A ───────────────────────────────────────────────────────────────────
sec("A", "Eksistensi Klien di Alamat Terdaftar (Domisili / KTP)")

ql("A1. Apakah tetangga atau pihak sekitar mengenal klien?")
ca1, ca1k = st.columns([1, 2])
with ca1:
    yn("a1")
with ca1k:
    st.text_input(
        "Keterangan:", key="a1_ket", placeholder="Nama tetangga / pihak yang ditemui"
    )

ql("A2. Jika tidak ada yang mengenal — konfirmasi ke minimal 2 sumber:")
c1, c2, c3 = st.columns(3)
with c1:
    st.text_input("Nama Sumber 1", key="a2_s1")
    st.text_input("Nama Sumber 2", key="a2_s2")
with c2:
    st.text_input("Hubungan dg Klien (1)", key="a2_h1", placeholder="Tetangga/RT/dll")
    st.text_input("Hubungan dg Klien (2)", key="a2_h2", placeholder="Tetangga/RT/dll")
with c3:
    st.text_input(
        "Keterangan Sumber 1", key="a2_i1", placeholder="Informasi yang diperoleh"
    )
    st.text_input(
        "Keterangan Sumber 2", key="a2_i2", placeholder="Informasi yang diperoleh"
    )

ql("A3. Apakah klien tinggal di alamat terdaftar?")
yn("a3")
if st.session_state.get("a3") == "Ya":
    st.text_input(
        "Sudah berapa lama tinggal?",
        key="a3_lama",
        placeholder="Contoh: 5 tahun, sejak 2018",
    )
elif st.session_state.get("a3") == "Tidak":
    ca3a, ca3b = st.columns(2)
    with ca3a:
        st.text_input("Sejak kapan pindah?", key="a3_pk")
    with ca3b:
        st.text_input("Pindah ke mana?", key="a3_pm")

st.markdown("<hr>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# A+. INVESTIGASI MENDALAM DEBITUR
# ─────────────────────────────────────────────────────────────
sec("A+", "Investigasi Mendalam Debitur", badge="Penyidikan Lapangan")

ql(
    "A+.1 Bagaimana reputasi debitur menurut lingkungan sekitar?",
    "Karakter, perilaku sosial, keterlibatan masyarakat, dan hubungan dengan tetangga.",
)
st.text_area(
    "Hasil Keterangan Lingkungan",
    key="ai1",
    height=80,
)

ql(
    "A+.2 Kapan terakhir debitur terlihat berada di lokasi?",
    "Catat tanggal, jam, dan siapa yang memberikan informasi.",
)
st.text_area(
    "Informasi Keberadaan Terakhir",
    key="ai2",
    height=80,
)

ql(
    "A+.3 Apakah terdapat indikasi debitur sengaja menghindari penagihan?",
    "Nomor tidak aktif, berpindah alamat tanpa pemberitahuan, menolak ditemui, dll.",
)
st.text_area(
    "Indikasi Penghindaran",
    key="ai3",
    height=80,
)

ql("A+.4 Kendaraan yang diketahui dimiliki atau digunakan debitur?")
st.text_area(
    "Data Kendaraan",
    key="ai4",
    height=80,
)

ql("A+.5 Aset lain yang diketahui dimiliki debitur?")
st.text_area(
    "Rumah, tanah, usaha, kendaraan, dll",
    key="ai5",
    height=80,
)

# ── SEKSI B ───────────────────────────────────────────────────────────────────
sec("B", "Bertemu Keluarga Klien")

ql("B1. Apakah klien pulang / ada di alamat saat investigasi?")
yn("b1")

if st.session_state.get("b1") == "Tidak":
    st.markdown(
        '<div class="info-box">🔎 Klien tidak ada — tanyakan informasi berikut:</div>',
        unsafe_allow_html=True,
    )
    cb1, cb2 = st.columns(2)
    with cb1:
        st.text_input("Sejak kapan pergi?", key="b_pk")
        st.text_input("Pindah ke mana?", key="b_pm")
    with cb2:
        st.text_input("Kerja di mana?", key="b_kerja")
        st.text_input("No. HP / Kontak:", key="b_nohp")
elif st.session_state.get("b1") == "Ya":
    st.markdown(
        '<div class="info-box">✅ Klien ada — lanjutkan pertanyaan berikut:</div>',
        unsafe_allow_html=True,
    )
    cb1, cb2 = st.columns(2)
    with cb1:
        st.text_input("Kerja di mana?", key="b_kerja")
        st.text_input("No. HP klien:", key="b_nohp")
        ql("B3. Siapa yang menggunakan barang yang dikreditkan?")
        st.text_input(
            "Pengguna barang:", key="b3", placeholder="Nama / hubungan dengan klien"
        )
    with cb2:
        ql("B2. Apakah klien / keluarga mengetahui pengajuan kredit?")
        yn("b2")
        ql("B4. Apakah klien ikut saat proses pengajuan kredit?")
        yn("b4")
    if st.session_state.get("b4") == "Ya":
        st.markdown(
            '<div class="info-box">📌 Klien ikut pengajuan → lanjutkan ke Seksi C</div>',
            unsafe_allow_html=True,
        )

st.markdown("<hr>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# B+. ANALISIS KEMAMPUAN BAYAR
# ─────────────────────────────────────────────────────────────
sec("B+", "Analisis Kemampuan Bayar", badge="Financial Profiling")

ql("B+.1 Sumber penghasilan utama debitur saat ini?")
st.text_area(
    "Penghasilan Utama",
    key="bp1",
    height=80,
)

ql("B+.2 Estimasi penghasilan bulanan?")
st.text_input(
    "Estimasi Penghasilan",
    key="bp2",
)

ql("B+.3 Apakah terdapat usaha sampingan?")
st.text_area(
    "Usaha Tambahan",
    key="bp3",
    height=80,
)

ql("B+.4 Apakah terdapat indikasi kesulitan keuangan?")
st.text_area(
    "Analisis Investigator",
    key="bp4",
    height=80,
)

ql("B+.5 Apakah debitur masih memiliki kemampuan untuk melakukan pembayaran?")
st.radio(
    "",
    [
        "Masih Mampu",
        "Mampu Sebagian",
        "Tidak Mampu",
        "Perlu Verifikasi Lanjutan",
    ],
    key="bp5",
)

# ── SEKSI C ───────────────────────────────────────────────────────────────────
sec("C", "Pengisian Aplikasi", badge="Wajib jika bertemu klien")

ql(
    "C1. Saat pengajuan, klien bertemu dengan siapa pertama kali?",
    "SC / Promotor / Pihak Toko",
)
st.text_area(
    "Jawaban C1:",
    key="c1",
    height=70,
    placeholder="Sebutkan nama dan peran orang yang pertama ditemui klien saat pengajuan...",
)
ql("C2. Siapa yang mengisi formulir aplikasi kredit?")
st.text_input(
    "Yang mengisi:", key="c2", placeholder="Klien sendiri / Sales / Promotor / lainnya"
)
ql(
    "C3. Apakah sempat diproses di leasing lain? Ada arahan manipulasi data?",
    "Pekerjaan, alamat, kontak alternatif — apakah ada arahan dari SC/promotor/toko?",
)
cc3a, cc3b = st.columns(2)
with cc3a:
    st.text_input("Leasing lain:", key="c3_ll", placeholder="Nama leasing / tidak ada")
with cc3b:
    st.text_input(
        "Arahan manipulasi (jika ada):", key="c3_ar", placeholder="Jelaskan..."
    )
ql(
    "C4. Siapa yang menjawab telepon dari YesssCredit?",
    "Apakah ada arahan Sales? Apakah diberi kertas panduan oleh Sales?",
)
cc4a, cc4b = st.columns(2)
with cc4a:
    st.text_input("Yang menjawab telepon:", key="c4_jt", placeholder="Nama / hubungan")
with cc4b:
    st.text_input(
        "Arahan / kertas panduan Sales:",
        key="c4_as",
        placeholder="Ada / tidak — jelaskan",
    )
ql(
    "C5. Apa alasan utama keterlambatan pembayaran kredit?",
    "Sampaikan hanya bahwa ada keterlambatan, jangan sebut jumlah",
)
st.text_area(
    "Alasan keterlambatan:",
    key="c5",
    height=80,
    placeholder="Catat alasan yang disampaikan klien / keluarga...",
)

st.markdown("<hr>", unsafe_allow_html=True)

# ── VERIFIKASI ASET ───────────────────────────────────────────────────────────
status = st.session_state["status_aset"]

if status == "DITERIMA":
    sec("D", "Verifikasi Aset", badge="DITERIMA — Digunakan Sendiri")
    ql("D1. Apakah klien benar mengajukan kredit?")
    yn("d1")
    ql(
        "D2. Siapa yang menggunakan aset dari kredit tersebut?",
        "Jika klien yang menggunakan → minta tunjukkan buktinya (foto aset atau kardus)",
    )
    cd1, cd2 = st.columns(2)
    with cd1:
        st.text_input("Pengguna aset:", key="d2_p", placeholder="Nama / hubungan")
    with cd2:
        st.text_input(
            "Bukti yang ditunjukkan:",
            key="d2_b",
            placeholder="Foto, kardus, faktur, dll.",
        )

elif status == "DIJUAL":
    sec("E", "Verifikasi Aset", badge="DIJUAL")
    ql("E1. Apakah klien benar mengajukan kredit?")
    yn("e1")
    ql(
        "E2. Siapa yang menggunakan aset dari kredit tersebut?",
        "Jika klien yang menggunakan → minta bukti",
    )
    st.text_input("Pengguna aset:", key="e2_p", placeholder="Nama / hubungan")
    ql("E3. Jika aset dijual — kapan, ke mana, dan berapa harga penjualannya?")
    ce1, ce2, ce3 = st.columns(3)
    with ce1:
        st.text_input("Kapan dijual:", key="e3_k", placeholder="Bulan / tahun")
    with ce2:
        st.text_input("Dijual ke mana:", key="e3_km", placeholder="Nama pembeli / toko")
    with ce3:
        st.text_input("Harga penjualan:", key="e3_h", placeholder="Rp...")
    ql("E4. Mengapa aset dijual?", "Kebutuhan mendesak / alasan lain?")
    st.text_area(
        "Alasan penjualan:",
        key="e4",
        height=80,
        placeholder="Catat alasan yang disampaikan klien...",
    )

elif status == "UOPD":
    sec("F", "Verifikasi Aset", badge="UOPD — Data Dipinjamkan")
    ql("F1. Apakah klien benar mengajukan kredit?")
    yn("f1")
    ql(
        "F2. Siapa yang menggunakan aset dari kredit tersebut?",
        "Jika klien yang menggunakan → minta bukti",
    )
    st.text_input("Pengguna aset:", key="f2_p", placeholder="Nama")
    ql("F3. Jika bukan klien — siapa pengguna aset? Hubungan? No. HP?")
    cf1, cf2, cf3 = st.columns(3)
    with cf1:
        st.text_input("Nama pengguna aset:", key="f3_s")
    with cf2:
        st.text_input("Hubungan dg klien:", key="f3_h")
    with cf3:
        st.text_input("No. HP pengguna:", key="f3_n")
    ql("F4. Apa yang dijanjikan sehingga klien bersedia meminjamkan datanya?")
    st.text_area(
        "Jawaban F4:", key="f4", height=70, placeholder="Iming-iming / janji..."
    )
    ql("F5. Apakah orang tersebut datang bersama klien saat pengajuan?")
    yn("f5")
    ql("F6a. Apakah klien menanyakan kenapa tidak pakai KTP / data sendiri?")
    yn("f6t")
    cf6a, cf6b = st.columns(2)
    with cf6a:
        ql("F6b. Apakah klien mendapatkan imbalan?")
        yn("f6_im")
    with cf6b:
        st.text_input(
            "Jumlah / bentuk imbalan:", key="f6_imd", placeholder="Uang / barang / dll."
        )
    ql("F7. Apakah Sales mengetahui aset akan digunakan orang lain?")
    yn("f7")
    ql("F8. Apakah orang tersebut menyuruh klien mencari orang lain untuk pengajuan?")
    yn("f8")
    ql(
        "F9. Apa yang dijanjikan jika klien berhasil membawa orang dan kreditnya disetujui?"
    )
    st.text_input("Jawaban F9:", key="f9", placeholder="Janji / imbalan...")
    ql(
        "F10. Siapa saja yang hadir saat pengajuan? Saling mengenal? Ada nasabah lain di toko?"
    )
    st.text_area(
        "Jawaban F10:", key="f10", height=70, placeholder="Daftar nama yang hadir..."
    )

elif status == "GESTUN":
    sec("G", "Verifikasi Aset", badge="GESTUN — Gesek Tunai")
    ql("G1. Dari mana klien mengetahui gestun? Minta medsos dan bukti percakapan.")
    cg1, cg2 = st.columns(2)
    with cg1:
        st.text_input(
            "Sumber info gestun:", key="g1_d", placeholder="Medsos / kenalan / dll."
        )
    with cg2:
        st.text_input(
            "Platform / bukti percakapan:", key="g1_m", placeholder="WA / IG / dll."
        )
    ql("G2. Saat ke toko, dengan siapa? Bertemu siapa? Siapa yang melakukan cek limit?")
    cg3, cg4 = st.columns(2)
    with cg3:
        st.text_input(
            "Pergi ke toko bersama:", key="g2_s", placeholder="Nama pendamping"
        )
    with cg4:
        st.text_input(
            "Yang melakukan cek limit:", key="g2_cl", placeholder="Nama / jabatan"
        )
    ql("G3. Leasing apa yang digunakan untuk cek limit sebelumnya?")
    st.text_input("Nama leasing:", key="g3", placeholder="Nama perusahaan leasing")
    ql("G4. Pengisian data dilakukan oleh siapa?")
    st.text_input(
        "Yang mengisi data:", key="g4", placeholder="Klien / Sales / orang lain"
    )
    ql("G5. Berapa uang yang diterima klien? Berapa persen potongan dari harga normal?")
    cg5, cg6 = st.columns(2)
    with cg5:
        st.text_input("Jumlah uang diterima:", key="g5_u", placeholder="Rp...")
    with cg6:
        st.text_input("Persentase potongan:", key="g5_p", placeholder="Contoh: 30%")
    ql("G6. Siapa yang memberikan uang tersebut?")
    st.text_input("Pemberi uang:", key="g6", placeholder="Nama / jabatan / hubungan")
    ql("G7. Cash atau transfer? Minta bukti transfer.")
    cg7, cg8 = st.columns(2)
    with cg7:
        st.radio(
            "Metode:", ["Cash", "Transfer", "Lainnya"], key="g7_m", horizontal=True
        )
    with cg8:
        st.text_input(
            "Bukti transfer:", key="g7_b", placeholder="Ada / tidak — no. rekening"
        )
    ql("G8. Uang tersebut digunakan untuk apa?")
    st.text_area(
        "Kegunaan uang:",
        key="g8",
        height=70,
        placeholder="Bayar hutang / kebutuhan / modal usaha / dll.",
    )
    ql("G9. Apakah Sales mengetahui bahwa klien tidak menerima aset tersebut?")
    yn("g9")

st.markdown("<hr>", unsafe_allow_html=True)

# ── FOTO ──────────────────────────────────────────────────────────────────────
sec("📎", "Foto & Lampiran")
cf1, cf2 = st.columns(2)
with cf1:
    st.markdown("**📸 Foto Lokasi / Alamat Klien**")
    fl = st.file_uploader(
        "Foto lokasi:",
        type=["jpg", "jpeg", "png"],
        key="f_lok",
        label_visibility="collapsed",
    )
    if fl:
        st.image(fl, caption="Foto Lokasi", use_container_width=True)
with cf2:
    st.markdown("**📸 Foto Aset / Bukti**")
    fa = st.file_uploader(
        "Foto aset:",
        type=["jpg", "jpeg", "png"],
        key="f_aset",
        label_visibility="collapsed",
    )
    if fa:
        st.image(fa, caption="Foto Aset", use_container_width=True)
st.text_area(
    "📝 Catatan Tambahan Investigator:",
    key="catatan",
    height=90,
    placeholder="Informasi tambahan yang tidak tercakup di atas...",
)

st.markdown("<hr>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# KESIMPULAN INVESTIGATOR
# ─────────────────────────────────────────────────────────────
sec("H", "Kesimpulan Investigator", badge="Wajib Diisi")

st.text_area(
    "Analisis dan Kesimpulan Investigator",
    key="kesimpulan_investigator",
    height=180,
    placeholder="""
Jelaskan:

• Keberadaan debitur
• Kondisi ekonomi
• Kondisi aset
• Indikasi fraud
• Indikasi pengalihan aset
• Potensi penagihan
• Rekomendasi tindak lanjut
""",
)

st.selectbox(
    "Rekomendasi Investigator",
    [
        "Debitur Ditemukan",
        "Debitur Tidak Ditemukan",
        "Aset Ditemukan",
        "Aset Tidak Ditemukan",
        "Indikasi Fraud",
        "Indikasi Pengalihan Aset",
        "Layak Dilakukan Penagihan",
        "Perlu Investigasi Lanjutan",
        "Direkomendasikan Proses Hukum",
    ],
    key="rekomendasi_investigator",
)

# ── TANDA TANGAN ─────────────────────────────────────────────────────────────
sec("✍️", "Tanda Tangan & Pengesahan")
cttd1, cttd2 = st.columns(2)
with cttd1:
    st.text_input(
        "Tempat investigasi:", key="ttd_tempat", placeholder="Nama kota / daerah"
    )
with cttd2:
    st.markdown(
        f"**Tanggal:** {st.session_state['tgl_investigasi'].strftime('%d %B %Y')}"
    )
st.text_input(
    "Nama Investigator (tanda tangan):",
    key="ttd_nama",
    placeholder="Nama lengkap petugas yang melakukan investigasi",
)

st.markdown("<hr>", unsafe_allow_html=True)

# ── EXPORT ────────────────────────────────────────────────────────────────────
st.markdown("### 📥 Simpan & Ekspor Laporan")
cbtn1, cbtn2 = st.columns([3, 1])

with cbtn1:
    if st.button("📥 Download Laporan sebagai Excel (.xlsx)"):
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill, Alignment
            from openpyxl.utils import get_column_letter

            wb = Workbook()
            ws = wb.active
            ws.title = "Laporan Investigasi"
            ss = st.session_state

            # column widths
            for i, w in enumerate([5, 26, 5, 26, 5, 26], 1):
                ws.column_dimensions[get_column_letter(i)].width = w

            def hdr(text, r, c1=1, c2=6, bg="1A237E", fc="FFFFFF", sz=11, h=24):
                ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
                cell = ws.cell(row=r, column=c1, value=text)
                cell.font = Font(bold=True, color=fc, size=sz, name="Arial")
                cell.fill = PatternFill("solid", start_color=bg)
                cell.alignment = Alignment(
                    horizontal="center", vertical="center", wrap_text=True
                )
                ws.row_dimensions[r].height = h

            def row2(label, value, r, bg_label="F8F9FF"):
                ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
                ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
                lc = ws.cell(row=r, column=1, value=label)
                vc = ws.cell(row=r, column=3, value=str(value) if value else "—")
                lc.font = Font(bold=True, size=10, name="Arial")
                vc.font = Font(size=10, name="Arial")
                lc.fill = PatternFill("solid", start_color=bg_label)
                lc.alignment = Alignment(vertical="center", wrap_text=True)
                vc.alignment = Alignment(vertical="center", wrap_text=True)
                ws.row_dimensions[r].height = 18

            STATUS_BG_XL = {
                "DITERIMA": "E8F5E9",
                "DIJUAL": "FFF8E1",
                "UOPD": "FCE4EC",
                "GESTUN": "EDE7F6",
            }
            r = 1
            hdr("LAPORAN INVESTIGASI LAPANGAN — YesssCredit", r, sz=14, h=32)
            r += 1
            hdr(
                f"Status Kasus: {ss['status_aset']}",
                r,
                bg=STATUS_BG_XL.get(ss["status_aset"], "E8F0FE"),
                fc="1A237E",
                h=22,
            )
            r += 2

            hdr("IDENTITAS LAPORAN", r)
            r += 1
            for label, key in [
                ("Nama Klien", "nama_klien"),
                ("No. Kontrak", "no_kontrak"),
                ("Tanggal Investigasi", "tgl_investigasi"),
                ("Nama Investigator", "nama_investigator"),
                ("Cabang / Area", "cabang"),
            ]:
                row2(label, ss[key], r)
                r += 1
            r += 1

            hdr("A. EKSISTENSI KLIEN DI ALAMAT TERDAFTAR", r)
            r += 1
            row2("A1. Tetangga mengenal klien?", ss["a1"], r)
            r += 1
            row2("A1. Keterangan:", ss["a1_ket"], r)
            r += 1
            row2("A2. Sumber 1", f"{ss['a2_s1']} ({ss['a2_h1']}): {ss['a2_i1']}", r)
            r += 1
            row2("A2. Sumber 2", f"{ss['a2_s2']} ({ss['a2_h2']}): {ss['a2_i2']}", r)
            r += 1
            row2("A3. Klien tinggal di alamat?", ss["a3"], r)
            r += 1
            if ss["a3"] == "Ya":
                row2("A3. Sudah berapa lama:", ss["a3_lama"], r)
                r += 1
            else:
                row2("A3. Pindah sejak:", ss["a3_pk"], r)
                r += 1
                row2("A3. Pindah ke mana:", ss["a3_pm"], r)
                r += 1
            r += 1

            hdr("B. BERTEMU KELUARGA KLIEN", r)
            r += 1
            row2("B1. Klien ada di alamat?", ss["b1"], r)
            r += 1
            row2("Kerja di mana:", ss["b_kerja"], r)
            r += 1
            row2("No. HP:", ss["b_nohp"], r)
            r += 1
            row2("B2. Tahu pengajuan kredit?", ss["b2"], r)
            r += 1
            row2("B3. Pengguna barang kredit:", ss["b3"], r)
            r += 1
            row2("B4. Ikut saat pengajuan?", ss["b4"], r)
            r += 1
            r += 1

            hdr("C. PENGISIAN APLIKASI", r)
            r += 1
            for label, key in [
                ("C1. Bertemu siapa pertama:", "c1"),
                ("C2. Yang mengisi aplikasi:", "c2"),
                ("C3. Leasing lain:", "c3_ll"),
                ("C3. Arahan manipulasi:", "c3_ar"),
                ("C4. Yang menjawab telp:", "c4_jt"),
                ("C4. Arahan Sales:", "c4_as"),
                ("C5. Alasan keterlambatan:", "c5"),
            ]:
                row2(label, ss[key], r)
                r += 1
            r += 1

            stat = ss["status_aset"]
            hdr(
                f"VERIFIKASI ASET — {stat}",
                r,
                bg=STATUS_BG_XL.get(stat, "E8F0FE"),
                fc="1A237E",
            )
            r += 1

            if stat == "DITERIMA":
                row2("D1. Klien benar mengajukan kredit?", ss["d1"], r)
                r += 1
                row2("D2. Pengguna aset:", ss["d2_p"], r)
                r += 1
                row2("D2. Bukti yang ditunjukkan:", ss["d2_b"], r)
                r += 1
            elif stat == "DIJUAL":
                row2("E1. Klien benar mengajukan kredit?", ss["e1"], r)
                r += 1
                row2("E2. Pengguna aset:", ss["e2_p"], r)
                r += 1
                row2("E3. Dijual kapan:", ss["e3_k"], r)
                r += 1
                row2("E3. Dijual ke mana:", ss["e3_km"], r)
                r += 1
                row2("E3. Harga jual:", ss["e3_h"], r)
                r += 1
                row2("E4. Alasan dijual:", ss["e4"], r)
                r += 1
            elif stat == "UOPD":
                for label, key in [
                    ("F1. Klien benar mengajukan?", "f1"),
                    ("F2. Pengguna aset:", "f2_p"),
                    ("F3. Nama pengguna aset:", "f3_s"),
                    ("F3. Hubungan dg klien:", "f3_h"),
                    ("F3. No. HP pengguna:", "f3_n"),
                    ("F4. Janji kepada klien:", "f4"),
                    ("F5. Datang bersama klien?", "f5"),
                    ("F6a. Tanya kenapa pakai data klien?", "f6t"),
                    ("F6b. Klien dapat imbalan?", "f6_im"),
                    ("F7. Sales tahu?", "f7"),
                    ("F8. Suruh cari orang lain?", "f8"),
                    ("F9. Janji jika bawa orang:", "f9"),
                    ("F10. Yang hadir saat pengajuan:", "f10"),
                ]:
                    row2(label, ss[key], r)
                    r += 1
            elif stat == "GESTUN":
                for label, key in [
                    ("G1. Sumber info gestun:", "g1_d"),
                    ("G1. Medsos / bukti:", "g1_m"),
                    ("G2. Pergi bersama:", "g2_s"),
                    ("G2. Yang cek limit:", "g2_cl"),
                    ("G3. Leasing cek limit:", "g3"),
                    ("G4. Yang mengisi data:", "g4"),
                    ("G5. Uang diterima:", "g5_u"),
                    ("G5. Persen potongan:", "g5_p"),
                    ("G6. Pemberi uang:", "g6"),
                    ("G7. Metode:", "g7_m"),
                    ("G7. Bukti transfer:", "g7_b"),
                    ("G8. Uang digunakan:", "g8"),
                    ("G9. Sales tahu klien tak terima aset?", "g9"),
                ]:
                    row2(label, ss[key], r)
                    r += 1
            r += 1

            hdr("TANDA TANGAN & PENGESAHAN", r)
            r += 1
            row2("Tempat:", ss["ttd_tempat"], r)
            r += 1
            row2("Tanggal:", str(ss["tgl_investigasi"]), r)
            r += 1
            row2("Nama Investigator:", ss["ttd_nama"], r)
            r += 1

            if ss.get("catatan"):
                r += 1
                hdr("CATATAN TAMBAHAN", r)
                r += 1
                row2("Catatan:", ss["catatan"], r)

            buf = BytesIO()
            wb.save(buf)
            buf.seek(0)
            fname = (
                f"Investigasi_{ss['nama_klien'].replace(' ','_') or 'Klien'}"
                f"_{ss['tgl_investigasi'].strftime('%Y%m%d')}.xlsx"
            )
            st.download_button(
                label="⬇️ Klik di sini untuk mengunduh file Excel",
                data=buf.read(),
                file_name=fname,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
            st.success(f"✅ Laporan berhasil dibuat: **{fname}**")
        except Exception as e:
            st.error(f"Gagal membuat file Excel: {e}")

with cbtn2:
    if st.button("🔄 Reset Formulir"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()

st.markdown(
    """
<div style="text-align:center;padding:20px 0 10px;font-size:12px;color:#90a4ae;">
    YesssCredit · Sistem Investigasi Lapangan Digital ·
    Data ini bersifat rahasia dan hanya untuk keperluan investigasi internal
</div>""",
    unsafe_allow_html=True,
)
