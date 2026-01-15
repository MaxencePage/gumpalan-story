import streamlit as st
import story_data as story
import styles
import markdown
import base64
import re
import os

# 1. SETUP HALAMAN
st.set_page_config(
    page_title="Gumpalan - Cerita Pendek Liminal",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. STATE MANAGEMENT
if 'theme' not in st.session_state:
    st.session_state.theme = 'void'
if 'font_size' not in st.session_state:
    st.session_state.font_size = 18

# ============================================================================
# FUNGSI BANTUAN (HELPER)
# ============================================================================
def flatten_toc(tokens):
    """Membongkar daftar isi bersarang."""
    flat_list = []
    for token in tokens:
        flat_list.append(token)
        if 'children' in token and token['children']:
            flat_list.extend(flatten_toc(token['children']))
    return flat_list

def inject_local_images(text):
    """
    Versi Ringan: Hanya membaca file gambar yang sudah dikompres
    dan mengubahnya menjadi HTML <img> tag.
    """
    # Cari pola ![Alt Text](path/ke/gambar)
    matches = re.findall(r'!\[(.*?)\]\((.*?)\)', text)
    
    for alt_text, img_path in matches:
        # Cek apakah file ada di folder
        if os.path.exists(img_path):
            try:
                with open(img_path, "rb") as image_file:
                    # 1. Baca file & Encode ke Base64 langsung
                    encoded_string = base64.b64encode(image_file.read()).decode()
                    
                    # 2. Tentukan jenis file (jpg/png) dari nama filenya
                    ext = img_path.split('.')[-1].lower()
                    mime_type = "image/png" if ext == 'png' else "image/jpeg"
                    
                    # 3. Buat Tag HTML
                    base64_src = f"data:{mime_type};base64,{encoded_string}"
                    new_html = f'<img src="{base64_src}" alt="{alt_text}">'
                    
                    # 4. Ganti teks Markdown lama dengan HTML baru
                    old_markdown = f"![{alt_text}]({img_path})"
                    text = text.replace(old_markdown, new_html)
                    
            except Exception as e:
                st.error(f"Gagal memuat gambar {img_path}: {e}")
                
    return text

# ============================================================================
# PERSIAPAN KONTEN
# ============================================================================

# 1. Injeksi Gambar
processed_story = inject_local_images(story.STORY_CONTENT)

# 2. Konversi Markdown ke HTML
md = markdown.Markdown(extensions=['toc', 'fenced_code', 'nl2br'])
html_story = md.convert(processed_story)

# 3. Proses TOC
raw_toc = md.toc_tokens
flat_toc = flatten_toc(raw_toc)

# 3. SIDEBAR
with st.sidebar:
    st.markdown("<h2 style='font-family: Courier New; letter-spacing: 2px;'>⚙️ KONTROL</h2>", unsafe_allow_html=True)
    st.markdown("---")
      
    # Audio Player
    # st.markdown("### 🎵 Suara Ambient")
    # col1, col2 = st.columns(2)
    # if col1.button("▶ Play"): st.info("🔊 Ambience liminal...")
    # if col2.button("⏸ Pause"): st.info("🔇 Hening...")

    # st.markdown("---")

    # Pilih Tema
    st.markdown("### 🎨 Pilih Tema Mood Bacaan")
    theme_choice = st.radio(
        "Pilih tema mood bacaan",
        options=['void', 'limbo'],
        format_func=lambda x: styles.THEMES[x]['name'],
        key='theme_radio',
        label_visibility='collapsed'
    )
    st.session_state.theme = theme_choice
    st.markdown("---")
    
    # Ukuran Font
    st.markdown("### 🔠 Atur Ukuran Font Teks")
    st.slider(
        "Atur ukuran font teks",
        min_value=12,
        max_value=30,
        key='font_size',
        label_visibility='collapsed'
    )
    st.markdown("---")

    # --- DAFTAR BAB (EXPANDER + RADIO VERSION) ---
    
    # 1. Siapkan Data
    chapter_map = {token['name']: token['id'] for token in flat_toc if token['level'] == 2}
    
    # --- TAMBAHAN BARU: Masukkan Menu Author Manual ---
    # Key = Teks yang muncul di menu, Value = ID target (harus sama dengan div di bawah)
    chapter_map["Tentang Penulis"] = "about-author" 
    # --------------------------------------------------
    
    # 2. State Management
    if 'selected_chapter' not in st.session_state:
        st.session_state.selected_chapter = list(chapter_map.keys())[0]

    # 3. Widget: Expander membungkus Radio
    st.markdown("### 📖 Navigasi Bab")
    with st.expander("Buka Daftar Bab", expanded=False):
        target_chapter = st.radio(
            "Pilih Bab:",
            options=list(chapter_map.keys()), # "Tentang Penulis" otomatis masuk di paling bawah
            label_visibility='collapsed',
            key='chapter_selector_radio'
        )

    # 4. Logika Javascript Scroll (Tidak perlu diubah, otomatis jalan)
    if target_chapter != st.session_state.selected_chapter:
        st.session_state.selected_chapter = target_chapter
        target_id = chapter_map[target_chapter]
        
        js = f"""
        <script>
            var element = window.parent.document.getElementById('{target_id}');
            if (element) {{
                element.scrollIntoView({{behavior: 'smooth', block: 'start'}});
            }}
        </script>
        """
        st.components.v1.html(js, height=0)
    # -----------------------------------------------
    st.markdown("---")
    st.markdown("<div style='font-size: 14px; opacity: 0.7;'>Gumpalan by D.V. Christian</div>", unsafe_allow_html=True)

# ============================================================================
# 4. RENDER UTAMA
# ============================================================================

# Anchor Link Top
st.markdown("<div id='link-to-top'></div>", unsafe_allow_html=True)

# CSS
st.markdown(styles.get_custom_css(st.session_state.theme, st.session_state.font_size), unsafe_allow_html=True)

# Progress Bar
st.markdown('<div class="progress-container"><div class="progress-bar" id="progressBar"></div></div>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# BACK TO TOP BUTTON (FINAL VERSION - TARGET ELEMENT)
# ----------------------------------------------------------------------------
import streamlit.components.v1 as components

# Script ini akan membuat tombol dan menangani scroll secara internal
js_code = """
<script>
    // Fungsi untuk membuat tombol
    function createBtn() {
        // Cek dulu biar gak dobel
        if (window.parent.document.getElementById('my-scroll-btn')) return;

        var btn = document.createElement("button");
        btn.id = "my-scroll-btn";
        btn.innerHTML = "↑";
        
        // GAYA TOMBOL (CSS INLINE AGAR PASTI JALAN)
        // Kita set style langsung di sini biar tidak terpengaruh CSS luar yang error
        Object.assign(btn.style, {
            position: "fixed",
            bottom: "80px",
            right: "10px",
            width: "50px",
            height: "50px",
            borderRadius: "3px",
            backgroundColor: "#ff0040", // Warna merah tema Void kamu
            color: "black",
            border: "none",
            fontSize: "24px",
            fontWeight: "bold",
            cursor: "pointer",
            zIndex: "999999", // Layer paling atas
            boxShadow: "0 4px 6px rgba(0,0,0,0.3)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transition: "transform 0.2s"
        });

        // EFEK HOVER
        btn.onmouseenter = function() { btn.style.transform = "scale(1.1)"; };
        btn.onmouseleave = function() { btn.style.transform = "scale(1.0)"; };

        // FUNGSI KLIK (INTI DARI MASALAH)
        btn.onclick = function() {
            // Cari elemen div kosong di atas tadi
            var target = window.parent.document.getElementById("link-to-top");
            
            if (target) {
                // Lakukan scroll halus ke elemen tersebut
                target.scrollIntoView({behavior: "smooth", block: "start"});
            } else {
                // Cadangan: Scroll container utama ke 0
                var container = window.parent.document.querySelector('[data-testid="stAppViewContainer"]');
                if (container) container.scrollTo({top: 0, behavior: "smooth"});
            }
        };

        // Masukkan tombol ke layar
        window.parent.document.body.appendChild(btn);
    }

    // Jalankan fungsi setelah jeda sedikit agar halaman siap
    setTimeout(createBtn, 500);
</script>
"""

# Inject ke Streamlit
components.html(js_code, height=0)

# Konten Cerita
st.markdown(f"""
<div class="main-content">
    <div class="story-text">
        {html_story}
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# 5. RENDER ABOUT AUTHOR
# ============================================================================

# Helper function untuk load image ke base64 (biar bisa masuk HTML)
def get_img_as_base64(file_path):
    if not os.path.exists(file_path):
        return ""
    with open(file_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Load Data
author_img = get_img_as_base64(story.AUTHOR_INFO['image'])
name = story.AUTHOR_INFO['name']
bio = story.AUTHOR_INFO['bio']

# --- TAMBAHAN BARU: JANGKAR ID ---
st.markdown("<div id='about-author'></div>", unsafe_allow_html=True)
# ---------------------------------

# Render HTML Author Section (FIX STRUKTUR)
st.markdown(f"""
<div class="main-content" style="margin-top: 20px; border: none; background: transparent; box-shadow: none;">
    <div class="author-box">
        <img src="data:image/jpeg;base64,{author_img}" class="author-avatar" alt="{name}">
        <div class="author-info">
            <div class="author-name">{name}</div>
            <div class="author-bio">{bio}</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)