import streamlit as st
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
from PIL import Image
import io
from datetime import datetime

st.set_page_config(
    page_title="PulmoPal Desktop - Bantu Rapikan Garis Paru-paru",
    page_icon="🫁",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #F4F7FE !important;
        color: #0B152B;
    }

    /* Full Desktop Width */
    .block-container {
        padding-top: 2.5rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
        max-width: 1440px !important;
    }

    /* Header bar Desktop */
    .top-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #FFFFFF;
        padding: 18px 28px;
        border-radius: 22px;
        box-shadow: 0 6px 20px rgba(74, 133, 246, 0.06);
        border: 1px solid #E5EDFF;
        margin-bottom: 1.5rem;
    }
    .greeting-title {
        font-size: 1.5rem;
        font-weight: 800;
        color: #0B152B;
        margin: 0;
        line-height: 1.2;
    }
    .greeting-date {
        font-size: 0.92rem;
        color: #6B7280;
        margin-top: 4px;
    }
    .badge-pill {
        background: #EBF2FF;
        padding: 10px 20px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.9rem;
        color: #2563EB;
        border: 1px solid #DCE7FF;
        white-space: nowrap;
    }

    /* Hero Card */
    .hero-card {
        background: linear-gradient(180deg, #EBF2FF 0%, #D6E4FF 55%, #FFFFFF 100%);
        border-radius: 24px;
        padding: 20px 22px;
        text-align: center;
        box-shadow: 0 10px 26px rgba(74, 133, 246, 0.10);
        border: 1px solid #DCE7FF;
        margin-bottom: 16px;
    }
    .mascot-name {
        text-align: left;
        font-weight: 800;
        font-size: 1.05rem;
        color: #0B152B;
        margin-bottom: 8px;
    }
    .speech-bubble {
        display: inline-block;
        background: #FFFFFF;
        color: #1F2937;
        padding: 10px 16px;
        border-radius: 16px;
        font-size: 0.88rem;
        font-weight: 600;
        box-shadow: 0 6px 14px rgba(11, 21, 43, 0.05);
        margin-bottom: 10px;
        position: relative;
        max-width: 95%;
    }
    .speech-bubble:after {
        content: '';
        position: absolute;
        bottom: -7px;
        left: 50%;
        transform: translateX(-50%);
        border-width: 7px 7px 0;
        border-style: solid;
        border-color: #FFFFFF transparent transparent transparent;
    }

    /* Stat Cards Desktop */
    .stat-row {
        display: flex;
        gap: 12px;
        justify-content: center;
        margin-top: 12px;
    }
    .stat-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 12px 14px;
        flex: 1;
        text-align: left;
        box-shadow: 0 4px 12px rgba(11, 21, 43, 0.04);
        border: 1px solid #EEF2FF;
    }
    .stat-label {
        font-size: 0.74rem;
        font-weight: 600;
        color: #6B7280;
        margin-bottom: 3px;
    }
    .stat-value {
        font-size: 1.35rem;
        font-weight: 800;
        color: #0B152B;
    }

    /* Section Title */
    .section-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #0B152B;
        margin: 2px 0 8px 0;
    }

    /* Primary Button */
    .stButton > button, .stDownloadButton > button {
        background-color: #0B152B !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 999px !important;
        padding: 0.7rem 1.4rem !important;
        font-weight: 700 !important;
        width: 100% !important;
        box-shadow: 0 6px 16px rgba(11, 21, 43, 0.16) !important;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background-color: #1D3566 !important;
    }

    /* ==========================================
       PILL TABS BULAT & LEGA (ANTI KEPOTONG)
       ========================================== */
    div[data-testid="stTabs"] > div > div[role="tablist"] {
        background: #FFFFFF !important;
        padding: 8px 10px !important;
        border-radius: 999px !important;
        gap: 10px !important;
        box-shadow: 0 4px 16px rgba(74, 133, 246, 0.08) !important;
        border: 1px solid #E5EDFF !important;
        margin-bottom: 20px !important;
        width: fit-content !important;
        overflow: visible !important;
    }
    button[data-baseweb="tab"] {
        border-radius: 999px !important;
        padding: 10px 26px !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
        color: #6B7280 !important;
        background-color: transparent !important;
        border: none !important;
        margin: 0 !important;
        white-space: nowrap !important;
        overflow: visible !important;
        height: auto !important;
        min-height: 42px !important;
        transition: all 0.2s ease !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #4A85F6 !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(74, 133, 246, 0.28) !important;
    }
    button[data-baseweb="tab"]:hover {
        color: #2563EB !important;
    }
    button[data-baseweb="tab"][aria-selected="true"]:hover {
        color: #FFFFFF !important;
    }
    button[data-baseweb="tab"] p {
        font-weight: 700 !important;
        margin: 0 !important;
        padding: 0 2px !important;
    }
    [data-baseweb="tab-highlight"],
    [data-baseweb="tab-border"] {
        display: none !important;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: #F8FAFF;
        border: 2px dashed #C7D8FF;
        border-radius: 16px;
        padding: 10px;
    }

    /* Streamlit native border container as White Card */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF !important;
        border-radius: 20px !important;
        border: 1px solid #EAF0FF !important;
        box-shadow: 0 6px 20px rgba(74, 133, 246, 0.05) !important;
        padding: 12px 16px !important;
        margin-bottom: 16px !important;
    }

    /* Step Guide Horizontal Bar */
    .guide-bar {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 16px;
    }
    .guide-item {
        background: #FFFFFF;
        border: 1px solid #EAF0FF;
        border-radius: 16px;
        padding: 12px 16px;
        font-size: 0.85rem;
        color: #374151;
        box-shadow: 0 4px 12px rgba(74, 133, 246, 0.04);
    }

    /* Conclusion & Use-Cases Box */
    .conclusion-box {
        background: linear-gradient(135deg, #F0F5FF 0%, #FFFFFF 100%);
        border: 1px solid #D6E4FF;
        border-radius: 18px;
        padding: 18px 22px;
        margin-top: 14px;
        margin-bottom: 14px;
    }
    .conclusion-badge {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .usecase-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 10px;
        margin-top: 12px;
    }
    .usecase-item {
        background: #FFFFFF;
        border: 1px solid #E5EDFF;
        border-radius: 14px;
        padding: 12px 14px;
        font-size: 0.83rem;
        color: #374151;
    }
    </style>
""", unsafe_allow_html=True)

def get_mascot_svg():
    return """
    <svg width="115" height="105" viewBox="0 0 140 130" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M18 35 L21 43 L29 46 L21 49 L18 57 L15 49 L7 46 L15 43 Z" fill="#FFFFFF" opacity="0.9"/>
      <path d="M122 50 L124.5 56.5 L131 59 L124.5 61.5 L122 68 L119.5 61.5 L113 59 L119.5 56.5 Z" fill="#FFFFFF" opacity="0.9"/>
      <rect x="44" y="96" width="16" height="22" rx="8" fill="#2563EB"/>
      <rect x="80" y="96" width="16" height="22" rx="8" fill="#2563EB"/>
      <rect x="28" y="28" width="84" height="78" rx="38" fill="url(#bodyGrad)"/>
      <circle cx="42" cy="34" r="14" fill="#3B82F6"/>
      <circle cx="98" cy="34" r="14" fill="#3B82F6"/>
      <ellipse cx="26" cy="70" rx="10" ry="16" transform="rotate(20 26 70)" fill="#3B82F6"/>
      <ellipse cx="114" cy="70" rx="10" ry="16" transform="rotate(-20 114 70)" fill="#3B82F6"/>
      <ellipse cx="55" cy="58" rx="12" ry="14" fill="#FFFFFF"/>
      <ellipse cx="85" cy="58" rx="12" ry="14" fill="#FFFFFF"/>
      <circle cx="57" cy="59" r="6.5" fill="#0B152B"/>
      <circle cx="83" cy="59" r="6.5" fill="#0B152B"/>
      <circle cx="59.5" cy="56" r="2.3" fill="#FFFFFF"/>
      <circle cx="85.5" cy="56" r="2.3" fill="#FFFFFF"/>
      <path d="M63 72 Q70 79 77 72" stroke="#0B152B" stroke-width="3.2" stroke-linecap="round" fill="none"/>
      <defs>
        <linearGradient id="bodyGrad" x1="70" y1="28" x2="70" y2="106" gradientUnits="userSpaceOnUse">
          <stop stop-color="#60A5FA"/>
          <stop offset="1" stop-color="#2563EB"/>
        </linearGradient>
      </defs>
    </svg>
    """

def preprocessing_array(img_gray, mask_gray, size=(512, 512)):
    img = cv2.resize(img_gray, size, interpolation=cv2.INTER_AREA)
    mask = cv2.resize(mask_gray, size, interpolation=cv2.INTER_NEAREST)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    img = clahe.apply(img)
    img = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX)
    _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
    return img, mask

def buat_mask_otomatis(img_gray, size=(512, 512)):
    """Membuat masker paru-paru awal otomatis dari citra CXR mentah."""
    img = cv2.resize(img_gray, size, interpolation=cv2.INTER_AREA)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    img_prep = clahe.apply(img)
    img_prep = cv2.normalize(img_prep, None, 0, 255, cv2.NORM_MINMAX)
    blur = cv2.GaussianBlur(img_prep, (7, 7), 0)

    # Paru-paru pada CXR cenderung lebih gelap -> invert Otsu threshold
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Buang area putih di tepi gambar (background luar badan)
    h, w = thresh.shape
    mask_ff = np.zeros((h + 2, w + 2), np.uint8)
    for x in range(w):
        if thresh[0, x] == 255:
            cv2.floodFill(thresh, mask_ff, (x, 0), 0)
        if thresh[h - 1, x] == 255:
            cv2.floodFill(thresh, mask_ff, (x, h - 1), 0)
    for y in range(h):
        if thresh[y, 0] == 255:
            cv2.floodFill(thresh, mask_ff, (0, y), 0)
        if thresh[y, w - 1] == 255:
            cv2.floodFill(thresh, mask_ff, (w - 1, y), 0)

    # Rapikan noise & lubang kecil di dalam paru-paru
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
    clean = cv2.morphologyEx(clean, cv2.MORPH_CLOSE, kernel, iterations=2)
    return img_prep, clean

def pisah_paru(mask_biner):
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(mask_biner)
    komponen = []
    for i in range(1, num_labels):
        area = stats[i, cv2.CC_STAT_AREA]
        if area > 500:
            komponen.append((area, i, centroids[i][0]))
    komponen.sort(key=lambda x: x[0], reverse=True)
    komponen = komponen[:2]
    komponen.sort(key=lambda x: x[2])
    hasil_paru = []
    for _, idx, _ in komponen:
        m = np.zeros_like(mask_biner)
        m[labels == idx] = 255
        hasil_paru.append(m)
    return hasil_paru

def orientasi(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])

def hitung_hull_dasar(pts):
    pts = sorted(list(set(pts)))
    if len(pts) <= 2:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and orientasi(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and orientasi(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]

def gabung_hull(kiri, kanan):
    n1, n2 = len(kiri), len(kanan)
    if n1 == 0: return kanan
    if n2 == 0: return kiri
    i_kanan = max(range(n1), key=lambda i: (kiri[i][0], kiri[i][1]))
    i_kiri = min(range(n2), key=lambda i: (kanan[i][0], kanan[i][1]))

    a, b = i_kanan, i_kiri
    done = False
    while not done:
        done = True
        while orientasi(kanan[b], kiri[a], kiri[(a + 1) % n1]) >= 0:
            if (a + 1) % n1 == i_kanan: break
            a = (a + 1) % n1
        while orientasi(kiri[a], kanan[b], kanan[(n2 + b - 1) % n2]) <= 0:
            if (n2 + b - 1) % n2 == i_kiri: break
            b = (n2 + b - 1) % n2
            done = False
    atas_a, atas_b = a, b

    a, b = i_kanan, i_kiri
    done = False
    while not done:
        done = True
        while orientasi(kiri[a], kanan[b], kanan[(b + 1) % n2]) >= 0:
            if (b + 1) % n2 == i_kiri: break
            b = (b + 1) % n2
        while orientasi(kanan[b], kiri[a], kiri[(n1 + a - 1) % n1]) <= 0:
            if (n1 + a - 1) % n1 == i_kanan: break
            a = (n1 + a - 1) % n1
            done = False
    bawah_a, bawah_b = a, b

    hull = []
    idx = atas_a
    hull.append(kiri[idx])
    while idx != bawah_a:
        idx = (idx + 1) % n1
        hull.append(kiri[idx])
    idx = bawah_b
    hull.append(kanan[idx])
    while idx != atas_b:
        idx = (idx + 1) % n2
        hull.append(kanan[idx])
    return hull

def dnc_hull(points):
    unik_x = sorted(list(set(p[0] for p in points)))
    if len(unik_x) <= 5:
        return hitung_hull_dasar(points)
    mid_x = unik_x[len(unik_x) // 2]
    left_pts = [p for p in points if p[0] < mid_x]
    right_pts = [p for p in points if p[0] >= mid_x]
    if not left_pts or not right_pts:
        return hitung_hull_dasar(points)
    return gabung_hull(dnc_hull(left_pts), dnc_hull(right_pts))

def ambil_titik_hull_melengkung(mask_tunggal, eps_ratio=0.003):
    contours, _ = cv2.findContours(mask_tunggal, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours: return []
    cnt = max(contours, key=cv2.contourArea)
    pts_asli = [(int(p[0][0]), int(p[0][1])) for p in cnt]
    hull_pts = dnc_hull(sorted(list(set(pts_asli)), key=lambda p: (p[0], p[1])))
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, eps_ratio * peri, True)
    titik_rapi = [(int(p[0][0]), int(p[0][1])) for p in approx]
    return hull_pts if len(titik_rapi) < 3 else titik_rapi

def ambil_titik_hull_dnc(mask_tunggal, rasio_bawah=0.25, step_bawah=20):
    contours, _ = cv2.findContours(mask_tunggal, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours: return []
    cnt = max(contours, key=cv2.contourArea)
    pts_asli = [(int(p[0][0]), int(p[0][1])) for p in cnt]
    hull_pts = dnc_hull(sorted(list(set(pts_asli)), key=lambda p: (p[0], p[1])))
    if len(hull_pts) < 3: return hull_pts
    ys = [p[1] for p in pts_asli]
    y_min, y_max = min(ys), max(ys)
    batas_y_bawah = y_max - int((y_max - y_min) * rasio_bawah)
    titik_atas_samping = [p for p in hull_pts if p[1] < batas_y_bawah]
    titik_bawah_asli = sorted([p for p in pts_asli if p[1] >= batas_y_bawah], key=lambda p: p[0])
    if len(titik_bawah_asli) > 2:
        titik_bawah_melengkung = titik_bawah_asli[::step_bawah]
        if titik_bawah_asli[-1] not in titik_bawah_melengkung:
            titik_bawah_melengkung.append(titik_bawah_asli[-1])
    else:
        titik_bawah_melengkung = titik_bawah_asli
    gabung = list(set(titik_atas_samping + titik_bawah_melengkung))
    cx = sum(p[0] for p in gabung) / len(gabung)
    cy = sum(p[1] for p in gabung) / len(gabung)
    gabung.sort(key=lambda p: np.arctan2(p[1] - cy, p[0] - cx))
    return gabung

def hitung_dice_iou(pred_mask, gt_mask):
    pred = (pred_mask > 0).astype(np.uint8)
    gt = (gt_mask > 0).astype(np.uint8)
    inter = np.sum(pred & gt)
    union = np.sum(pred | gt)
    dice = (2.0 * inter) / (np.sum(pred) + np.sum(gt) + 1e-7)
    iou = inter / (union + 1e-7)
    return dice, iou

def buat_kesimpulan_otomatis(dice, iou, waktu_ms, mode_label="Auto-Masking"):
    if dice >= 0.90:
        status = "Sangat Baik (Presisi Tinggi)"
        bg, fg = "#DCFCE7", "#166534"
        ringkas = (
            f"Garis pembentuk area paru-paru berhasil mengikuti masker ({mode_label}) dengan sangat rapat "
            f"(<b>Dice {dice*100:.1f}%</b>, <b>IoU {iou*100:.1f}%</b>) hanya dalam <b>{waktu_ms:.1f} ms</b>. "
            f"Hasil ini sudah siap dipakai untuk tahap analisis lanjutan tanpa perlu banyak koreksi manual."
        )
    elif dice >= 0.80:
        status = "Baik (Cukup Akurat)"
        bg, fg = "#DBEAFE", "#1E40AF"
        ringkas = (
            f"Pemetaan area paru-paru ({mode_label}) tergolong baik (<b>Dice {dice*100:.1f}%</b>, <b>IoU {iou*100:.1f}%</b>) "
            f"dalam <b>{waktu_ms:.1f} ms</b>. Jika bagian lekukan bawah masih terasa kurang pas, coba geser "
            f"slider <b>Batas Area / Kerapatan Titik</b> di panel kiri."
        )
    else:
        status = "Perlu Disesuaikan"
        bg, fg = "#FEF3C7", "#92400E"
        ringkas = (
            f"Kecocokan area saat ini ({mode_label}) berada di angka <b>Dice {dice*100:.1f}%</b> & <b>IoU {iou*100:.1f}%</b> "
            f"({waktu_ms:.1f} ms). Jika foto Rontgen agak gelap atau miring, coba beralih ke metode "
            f"<b>Ikuti Kontur Asli (approxPolyDP)</b> atau kecilkan nilai step/epsilon."
        )
    return f"""
    <div class="conclusion-box">
        <span class="conclusion-badge" style="background:{bg}; color:{fg};">● {status}</span>
        <div style="font-size:0.95rem; font-weight:700; color:#0B152B; margin-bottom:4px;">Kesimpulan Hasil Pemetaan</div>
        <div style="font-size:0.88rem; color:#374151; line-height:1.55;">{ringkas}</div>
        <div style="font-size:0.88rem; font-weight:700; color:#0B152B; margin-top:14px;">Hasil pemetaan ini bisa dipakai untuk apa saja?</div>
        <div class="usecase-grid">
            <div class="usecase-item"><b>🎯 Fokus Analisis AI</b><br>Memisahkan area paru-paru agar model deteksi penyakit tidak terganggu area tulang/latar.</div>
            <div class="usecase-item"><b>📏 Hitung Luas & Simetri</b><br>Membandingkan proporsi ukuran paru kiri & kanan untuk membantu evaluasi visual.</div>
            <div class="usecase-item"><b>🧹 Rapikan Dataset</b><br>Menyempurnakan batas masker yang berlubang atau bergerigi sebelum pelatihan model.</div>
        </div>
        <div style="font-size:0.75rem; color:#6B7280; margin-top:10px;">
            <i>Catatan: PulmoPal adalah alat bantu riset dan pemetaan visual citra, bukan pengganti diagnosis dokter.</i>
        </div>
    </div>
    """

def gambar_titik_hull(ax, base_img, semua_hull, judul):
    ax.imshow(base_img, cmap="gray")
    for hull_pts in semua_hull:
        if len(hull_pts) >= 2:
            pts_arr = np.array(hull_pts + [hull_pts[0]])
            ax.plot(pts_arr[:, 0], pts_arr[:, 1], "-", linewidth=2.0, color="#60A5FA")
            ax.scatter(pts_arr[:-1, 0], pts_arr[:-1, 1], s=22, color="#FDE047")
    ax.set_title(judul, fontsize=11, fontweight="bold", color="#0B152B", pad=10)
    ax.axis("off")

def load_grayscale(uploaded_file):
    return np.array(Image.open(uploaded_file).convert("L"))

if "last_dice" not in st.session_state:
    st.session_state.last_dice = "--%"
if "last_iou" not in st.session_state:
    st.session_state.last_iou = "--%"
if "last_msg" not in st.session_state:
    st.session_state.last_msg = "Halo! Cukup upload 1 foto Rontgen dada, biar aku yang buatkan garis paru-parunya otomatis! 🫁"

today_str = datetime.now().strftime("%d %B %Y")
st.markdown(f"""
<div class="top-header">
    <div>
        <p class="greeting-title">PulmoPal — Bantu Rapikan Garis Paru-paru</p>
        <p class="greeting-date">Dashboard pemetaan otomatis area paru-paru pada foto Rontgen Dada (CXR) • {today_str}</p>
    </div>
    <div class="badge-pill">⚡ Auto-Mask + Convex Hull DnC</div>
</div>
""", unsafe_allow_html=True)

col_left, col_right = st.columns([1, 2.35], gap="large")

with col_left:
    st.markdown(f"""
    <div class="hero-card">
        <div class="mascot-name">Pulmo</div>
        <div class="speech-bubble">{st.session_state.last_msg}</div>
        <div>{get_mascot_svg()}</div>
        <div class="stat-row">
            <div class="stat-card">
                <div class="stat-label">🎯 Kecocokan (Dice)</div>
                <div class="stat-value">{st.session_state.last_dice}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">🧩 Akurasi (IoU)</div>
                <div class="stat-value">{st.session_state.last_iou}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown('<div class="section-title">⚙️ Pilih Gaya Garis</div>', unsafe_allow_html=True)
        metode = st.radio(
            "Pilih Metode Convex Hull",
            ("Halus di Bagian Bawah (DnC Fix)", "Ikuti Kontur Asli (approxPolyDP)"),
            label_visibility="collapsed"
        )
        st.divider()
        if "DnC" in metode:
            st.caption("Cocok agar lekukan bawah paru-paru tetap terlihat alami, tidak terpotong lurus.")
            rasio_bawah = st.slider(
                "Batas Area Lengkungan Bawah (Rasio)", 0.10, 0.50, 0.25, 0.05,
                help="Seberapa besar bagian bawah paru-paru yang ingin tetap melengkung alami."
            )
            step_bawah = st.slider(
                "Kerapatan Titik Garis Bawah (Step)", 5, 50, 20, 1,
                help="Angka lebih kecil = titik lebih rapat & garis lebih mulus."
            )
        else:
            st.caption("Menyederhanakan garis tepi otomatis agar titik sudutnya lebih rapi.")
            eps_ratio = st.slider(
                "Tingkat Kehalusan Garis (Epsilon Ratio)", 0.001, 0.020, 0.003, 0.001, format="%.3f",
                help="Angka lebih kecil = garis lebih detail mengikuti bentuk asli."
            )

with col_right:
    tab1, tab2 = st.tabs(["🖼️ Uji Satu Foto", "📁 Uji Banyak Foto (Batch)"])

    with tab1:
        st.markdown("""
        <div class="guide-bar">
            <div class="guide-item"><b>1️⃣ Upload 1 Foto</b><br>Cukup masukkan foto Rontgen dada (CXR).</div>
            <div class="guide-item"><b>2️⃣ Atur Gaya Garis</b><br>Pilih metode di panel sebelah kiri.</div>
            <div class="guide-item"><b>3️⃣ Lihat Kesimpulan</b><br>Masker dibuat otomatis & hasil siap diunduh.</div>
        </div>
        """, unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="section-title">Upload Foto Rontgen Dada (CXR)</div>', unsafe_allow_html=True)
            img_file = st.file_uploader(
                "Cukup upload 1 foto Rontgen dada (.png / .jpg) — masker paru akan dibuat otomatis!",
                type=["png", "jpg", "jpeg"],
                key="single_img"
            )
            punya_mask = st.checkbox("Saya punya Masker Pembanding (Ground Truth) untuk uji Dice/IoU", value=False)
            mask_file = None
            if punya_mask:
                mask_file = st.file_uploader("Upload Masker Pembanding (Opsional)", type=["png", "jpg", "jpeg"], key="single_mask")

        if img_file:
            img_gray = load_grayscale(img_file)
            if mask_file is not None:
                img_prep, mask_awal = preprocessing_array(img_gray, load_grayscale(mask_file))
                mode_label = "Evaluasi vs Masker Pembanding"
            else:
                img_prep, mask_awal = buat_mask_otomatis(img_gray)
                mode_label = "Auto-Masking Otomatis"

            t0 = time.perf_counter()
            paru_list = pisah_paru(mask_awal)
            mask_hull = np.zeros_like(mask_awal)
            semua_hull = []

            for p in paru_list:
                if "DnC" in metode:
                    hull_pts = ambil_titik_hull_dnc(p, rasio_bawah=rasio_bawah, step_bawah=step_bawah)
                else:
                    hull_pts = ambil_titik_hull_melengkung(p, eps_ratio=eps_ratio)
                semua_hull.append(hull_pts)
                if len(hull_pts) >= 3:
                    poly = np.array(hull_pts, dtype=np.int32).reshape((-1, 1, 2))
                    cv2.fillPoly(mask_hull, [poly], 255)
            waktu_ms = (time.perf_counter() - t0) * 1000
            dice, iou = hitung_dice_iou(mask_hull, mask_awal)

            st.session_state.last_dice = f"{dice*100:.1f}%"
            st.session_state.last_iou = f"{iou*100:.1f}%"
            st.session_state.last_msg = f"Selesai dalam {waktu_ms:.1f} ms! Cek kesimpulannya di bawah ya ✨"

            with st.container(border=True):
                st.markdown(f'<div class="section-title">Hasil Pemetaan • {mode_label}</div>', unsafe_allow_html=True)
                fig, ax = plt.subplots(1, 3, figsize=(15, 5.2))
                fig.patch.set_facecolor("#FFFFFF")
                gambar_titik_hull(ax[0], img_prep, semua_hull, "1. Foto Asli + Garis Bantu")
                ax[1].imshow(mask_awal, cmap="gray")
                judul_mask = "2. Masker Pembanding" if mask_file is not None else "2. Masker Otomatis"
                ax[1].set_title(judul_mask, fontsize=11, fontweight="bold", color="#0B152B", pad=10)
                ax[1].axis("off")
                gambar_titik_hull(ax[2], mask_hull, semua_hull, f"3. Hasil Akhir (Convex Hull)\n{waktu_ms:.1f} ms")
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)

                st.markdown(buat_kesimpulan_otomatis(dice, iou, waktu_ms, mode_label), unsafe_allow_html=True)

                buf = io.BytesIO()
                fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
                st.download_button(
                    label="📥 Download Hasil Gambar (PNG)",
                    data=buf.getvalue(),
                    file_name=f"seg_{img_file.name}",
                    mime="image/png"
                )
                plt.close(fig)
        else:
            st.info("Upload **1 foto Rontgen dada (CXR)** di atas untuk langsung melihat hasil pemetaan otomatis beserta kesimpulannya.")

    with tab2:
        with st.container(border=True):
            st.markdown('<div class="section-title">Masukkan Banyak Foto Rontgen Sekaligus</div>', unsafe_allow_html=True)
            batch_imgs = st.file_uploader(
                "Upload Kumpulan Foto Rontgen (CXR) — masker akan dibuat otomatis untuk setiap foto",
                type=["png", "jpg", "jpeg"],
                accept_multiple_files=True,
                key="batch_img"
            )
            punya_batch_mask = st.checkbox("Saya juga punya Kumpulan Masker Pembanding (opsional, nama file harus sama)", value=False)
            batch_masks = []
            if punya_batch_mask:
                batch_masks = st.file_uploader("Upload Kumpulan Masker Pembanding", type=["png", "jpg", "jpeg"], accept_multiple_files=True, key="batch_mask")

        if batch_imgs:
            if st.button("🚀 Proses Semua Foto"):
                mask_dict = {f.name: f for f in batch_masks} if batch_masks else {}
                rekap = []
                progress = st.progress(0)

                for idx, img_f in enumerate(batch_imgs):
                    img_gray = load_grayscale(img_f)
                    if img_f.name in mask_dict:
                        img_prep, mask_awal = preprocessing_array(img_gray, load_grayscale(mask_dict[img_f.name]))
                        mode_item = "vs Masker"
                    else:
                        img_prep, mask_awal = buat_mask_otomatis(img_gray)
                        mode_item = "Auto-Mask"

                    t0 = time.perf_counter()
                    paru_list = pisah_paru(mask_awal)
                    mask_hull = np.zeros_like(mask_awal)
                    for p in paru_list:
                        if "DnC" in metode:
                            hull_pts = ambil_titik_hull_dnc(p, rasio_bawah=rasio_bawah, step_bawah=step_bawah)
                        else:
                            hull_pts = ambil_titik_hull_melengkung(p, eps_ratio=eps_ratio)
                        if len(hull_pts) >= 3:
                            poly = np.array(hull_pts, dtype=np.int32).reshape((-1, 1, 2))
                            cv2.fillPoly(mask_hull, [poly], 255)
                    waktu_ms = (time.perf_counter() - t0) * 1000
                    dice, iou = hitung_dice_iou(mask_hull, mask_awal)

                    rekap.append({
                        "Nama File": img_f.name,
                        "Mode": mode_item,
                        "Kecocokan (Dice)": round(dice, 4),
                        "Akurasi Area (IoU)": round(iou, 4),
                        "Waktu (ms)": round(waktu_ms, 3)
                    })
                    progress.progress((idx + 1) / len(batch_imgs))

                if rekap:
                    df = pd.DataFrame(rekap)
                    avg_dice = df["Kecocokan (Dice)"].mean()
                    avg_iou = df["Akurasi Area (IoU)"].mean()
                    avg_ms = df["Waktu (ms)"].mean()
                    st.session_state.last_dice = f"{avg_dice*100:.1f}%"
                    st.session_state.last_iou = f"{avg_iou*100:.1f}%"
                    st.session_state.last_msg = f"Berhasil merapikan {len(df)} foto sekaligus! 🎉"

                    with st.container(border=True):
                        st.markdown('<div class="section-title">Rekap Hasil Batch</div>', unsafe_allow_html=True)
                        st.dataframe(df, use_container_width=True)
                        st.markdown(buat_kesimpulan_otomatis(avg_dice, avg_iou, avg_ms, "Batch"), unsafe_allow_html=True)
                        csv = df.to_csv(index=False).encode("utf-8")
                        st.download_button(
                            label="📥 Download Rekap Tabel (CSV)",
                            data=csv,
                            file_name="hasil_segmentasi.csv",
                            mime="text/csv"
                        )
