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

    # --- DAFTAR BAB (PERBAIKAN) ---
    st.markdown("### 📖 Daftar Bab")
    
    # Sekarang kita loop list yang sudah diratakan
    for token in flat_toc:
        if token['level'] == 2:
            st.markdown(f"""
            <a href="#{token['id']}" class="toc-link">
                {token['name']}
            </a>
            """, unsafe_allow_html=True)
            
    st.markdown("---")
    st.markdown("<div style='font-size: 12px; opacity: 0.7;'>Gumpalan by D.V. Christian</div>", unsafe_allow_html=True)

# ============================================================================
# 4. RENDER UTAMA
# ============================================================================

# Anchor Link Top
st.markdown("<div id='link-to-top'></div>", unsafe_allow_html=True)

# CSS
st.markdown(styles.get_custom_css(st.session_state.theme, st.session_state.font_size), unsafe_allow_html=True)

# Progress Bar
st.markdown('<div class="progress-container"><div class="progress-bar" id="progressBar"></div></div>', unsafe_allow_html=True)

# Back to Top
st.markdown("""
<a href="#link-to-top" class="back-to-top">
    ↑ 
</a>
""", unsafe_allow_html=True)

# Konten Cerita
st.markdown(f"""
<div class="main-content">
    <div class="story-text">
        {html_story}
    </div>
</div>
""", unsafe_allow_html=True)