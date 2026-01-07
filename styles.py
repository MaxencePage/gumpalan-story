# ============================================================================
# KONFIGURASI TEMA
# ============================================================================
THEMES = {
    'limbo': {
        'name': 'Limbo',
        'bg_color': '#2a2d34',
        'text_color': '#c9d1d9',
        'accent_color': '#7d8590',
        'sidebar_bg': 'rgba(42, 45, 52, 0.8)',
        'glass_bg': 'rgba(50, 54, 63, 0.4)',
        'border_color': 'rgba(125, 133, 144, 0.2)',
        'progress_color': '#7d8590',
        'title_color': '#e6edf3',
    },
    'void': {
        'name': 'Void',
        'bg_color': '#0d0d0d',
        'text_color': '#f0f0f0',
        'accent_color': '#ff0040',
        'sidebar_bg': 'rgba(13, 13, 13, 0.95)',
        'glass_bg': 'rgba(20, 20, 20, 0.6)',
        'border_color': 'rgba(255, 0, 64, 0.3)',
        'progress_color': '#ff0040',
        'title_color': '#ffffff',
    }
}

# ============================================================================
# FUNGSI CSS
# ============================================================================
def get_custom_css(theme_name, font_size):
    theme = THEMES[theme_name]
    
    return f"""
    <style>
        /* Hide Streamlit Default Elements */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{
            background-color: transparent !important;
        }}

        .stDeployButton {{
            display: none;
        }}

        [data-testid="stDeployButton"] {{
            display: none;
            visibility: hidden;
        }}
        
        /* Global Styles */
        .stApp {{
            background-color: {theme['bg_color']};
        }}
        
        /* Sidebar Styling */
        [data-testid="stSidebar"] {{
            background: {theme['sidebar_bg']};
            backdrop-filter: blur(10px);
            border-right: 1px solid {theme['border_color']};
        }}
        
        /* Terapkan Courier New HANYA pada elemen teks spesifik di Sidebar */
        /* Kita tidak menggunakan selector bintang (*) agar tidak merusak icon */
        [data-testid="stSidebar"] p, 
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] li {{
            color: {theme['text_color']} !important;
            font-family: 'Courier New', monospace !important;
        }}

        [data-testid="stSidebar"] input {{
            color: {theme['text_color']} !important;
            font-family: 'Courier New', monospace !important;
        }}
        [data-testid="stSidebar"] span.material-icons {{
            font-family: 'Material Icons' !important;
        }}

        [data-testid="stSidebarResizer"] {{
            display: none;
        }}

        /* ============================= */
        /* SIDEBAR OPEN */
        /* ============================= */
        [data-testid="stSidebar"][aria-expanded="true"] {{
            width: 320px;
            min-width: 320px;
            max-width: 320px;
        }}

        /* Geser konten HANYA saat sidebar terbuka */
        [data-testid="stAppViewContainer"][aria-expanded="true"]
        ~ div
        [data-testid="stAppViewContainer"]
        > .main {{
            margin-left: 320px;
        }}

        /* ============================= */
        /* SIDEBAR CLOSED */
        /* ============================= */
        [data-testid="stSidebar"][aria-expanded="false"] {{
            width: 0px;
            min-width: 0px;
        }}

        /* Saat sidebar tutup, konten full */
        [data-testid="stAppViewContainer"][aria-expanded="false"]
        ~ div
        [data-testid="stAppViewContainer"]
        > .main {{
            margin-left: 0px;
        }}

        /* Hilangkan resize handle */
        [data-testid="stSidebarResizer"] {{
            display: none;
        }}

        /* Main Content Area */
        .main-content {{
            max-width: 1500px;
            margin: 0 auto;
            padding: 40px 20px;
            background: {theme['glass_bg']};
            backdrop-filter: blur(20px);
            border: 1px solid {theme['border_color']};
            border-radius: 8px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }}
        
        /* Story Text Styling */
        .story-text {{
            font-family: 'Georgia', serif;
            font-size: {font_size}px;
            line-height: 1.8;
            color: {theme['text_color']};
            
            /* DEFAULT (Desktop): Rata Kanan-Kiri + Pemenggalan Kata */
            text-align: justify;
            
            /* Hyphens: Membantu memotong kata panjang (seperti koran) biar justify lebih rapi */
            -webkit-hyphens: auto;
            -moz-hyphens: auto;
            -ms-hyphens: auto;
            hyphens: auto; 
        }}

        /* KHUSUS HP (Layar di bawah 768px) */
        @media only screen and (max-width: 768px) {{
            .story-text {{
                /* Ubah jadi Rata Kiri di HP biar tidak bolong-bolong */
                text-align: left !important; 
                
                /* Opsional: Sedikit kurangi margin biar teks lebih lebar di HP */
                padding: 0 5px; 
            }}
            
            .main-content {{
                padding: 20px 15px !important; /* Kurangi padding kotak utama di HP */
            }}
        }}

        .story-text h1 {{
            font-size: {font_size + 20}px;
            color: {theme['title_color']};
            text-align: center;
            margin-bottom: 30px;
            font-weight: 300;
            letter-spacing: 2px;
            text-transform: uppercase;
            font-family: 'Courier New', monospace;
            text-shadow: 0 0 10px {theme['accent_color']};
            font-weight: bold;
        }}
        
        .story-text h2 {{
            font-size: {font_size + 6}px;
            color: {theme['title_color']};
            margin-top: 40px;
            margin-bottom: 20px;
            font-weight: 400;
            border-bottom: 1px solid {theme['border_color']};
            padding-bottom: 10px;
            font-family: 'Courier New', monospace;
            font-weight: bold;
            text-shadow: 0 0 8px {theme['accent_color']};
        }}
        
        .story-text hr {{
            border: none;
            border-top: 1px solid {theme['border_color']};
            margin: 40px 0;
        }}
        
        .story-text strong {{
            color: {theme['title_color']};
            font-weight: bold;
        }}
        
        /* Progress Bar */
        .progress-container {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 4px;
            background: rgba(0, 0, 0, 0.3);
            z-index: 9999;
        }}
        
        .progress-bar {{
            height: 100%;
            background: {theme['progress_color']};
            width: 0%;
            transition: width 0.3s ease;
            box-shadow: 0 0 10px {theme['progress_color']};
        }}
        
        /* Back to Top Button */
        .back-to-top {{
            position: fixed;
            bottom: 80px;
            right: 10px;
            background: {theme['accent_color']};
            color: {theme['bg_color']} !important;
            border: 1px solid {theme['border_color']};
            padding: 12px 20px;
            border-radius: 4px;
            text-decoration: none !important; 
            font-family: 'Courier New', monospace;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 1px;
            z-index: 1000;
            transition: all 0.3s ease;
            backdrop-filter: blur(10px);
            display: inline-block;
            text-align: center;
        }}
        
        .back-to-top:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
            color: {theme['bg_color']} !important;
            text-decoration: none !important;
        }}
        
        /* Scrollbar */
        ::-webkit-scrollbar {{
            width: 12px;
        }}
        
        ::-webkit-scrollbar-track {{
            background: {theme['bg_color']};
        }}
        
        ::-webkit-scrollbar-thumb {{
            background: {theme['accent_color']};
            border-radius: 6px;
        }}

        /* Smooth Scrolling untuk seluruh halaman */
        html {{
            scroll-behavior: smooth;
        }}

        /* Styling Daftar Isi di Sidebar */
        .toc-link {{
            display: block;
            padding: 8px 12px;
            margin: 4px 0;
            text-decoration: none !important;
            color: {theme['text_color']} !important;
            background: rgba(255, 255, 255, 0.05);
            border-left: 3px solid transparent;
            border-radius: 4px;
            font-size: 14px;
            font-family: 'Courier New', monospace;
            transition: all 0.2s;
        }}

        .toc-link:hover {{
            background: rgba(255, 255, 255, 0.1);
            border-left: 3px solid {theme['accent_color']};
            color: {theme['accent_color']} !important;
            text-decoration: none !important; /* Hilangkan garis bawah */
        }}

        /* Hapus efek visited (link yang sudah diklik tetap warna normal) */
        a.toc-link:visited {{
            color: {theme['text_color']} !important;
        }}

        /* ========================================= */
        /* STYLING WIDGET CONTROL (RADIO & SLIDER)   */
        /* ========================================= */
        
        /* Memberikan kotak background pada Radio Button dan Slider */
        div[data-testid="stRadio"], 
        div[data-testid="stSlider"] {{
            background-color: rgba(255, 255, 255, 0.03); /* Latar gelap transparan */
            border: 1px solid {theme['border_color']};   /* Garis pinggir tipis */
            border-radius: 8px;                          /* Sudut tumpul */
            padding: 16px;                               /* Jarak dalam agar lega */
            margin-top: 5px;                             /* Jarak dari label di atasnya */
            transition: all 0.3s ease;
        }}

        /* Efek Hover: Saat mouse di atas kotak, border menyala */
        div[data-testid="stRadio"]:hover, 
        div[data-testid="stSlider"]:hover {{
            border-color: {theme['accent_color']};       /* Warna sesuai tema (Merah/Abu) */
            background-color: rgba(255, 255, 255, 0.07); /* Latar sedikit lebih terang */
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }}

        /* Mempercantik teks opsi di dalam Radio Button */
        div[data-testid="stRadio"] label p {{
            font-size: 14px !important;
            font-family: 'Courier New', monospace !important;
        }}

        /* ========================================= */
        /* STYLING GAMBAR DALAM CERITA               */
        /* ========================================= */
        
        .story-text img {{
            display: block;           /* Agar bisa diatur marginnya */
            margin: 40px auto;        /* Jarak atas-bawah 40px, Kiri-Kanan Auto (Tengah) */
            max-width: 100%;          /* Agar tidak melebihi lebar layar HP */
            height: auto;             /* Menjaga proporsi gambar */
            border-radius: 4px;       /* Sudut sedikit melengkung */
            box-shadow: 0 8px 16px rgba(0,0,0,0.4); /* Efek bayangan dramatis */
            opacity: 0.9;             /* Sedikit transparan agar menyatu dengan background gelap */
            transition: all 0.3s ease;
        }}

        /* Efek saat gambar ditunjuk mouse */
        .story-text img:hover {{
            opacity: 1;
            transform: scale(1.01);   /* Zoom in sedikit */
            box-shadow: 0 12px 24px rgba(0,0,0,0.6);
        }}
        
        /* Styling Caption (Teks Miring di bawah gambar) */
        .story-text em {{
            display: block;
            text-align: left;
            font-size: 1em;
            color: {theme['accent_color']};
            opacity: 0.8;
            margin-top: 0px; /* Tarik ke atas mendekati gambar */
            margin-bottom: 0px;
        }}
    </style>
    
    <script>
        window.addEventListener('scroll', function() {{
            var container = window.parent.document.querySelector('[data-testid="stAppViewContainer"]');
            
            if (container) {{
                container.addEventListener('scroll', function() {{
                   var winScroll = container.scrollTop;
                   var height = container.scrollHeight - container.clientHeight;
                   var scrolled = (winScroll / height) * 100;
                   var progressBar = window.parent.document.getElementById("progressBar");
                   if (progressBar) {{
                       progressBar.style.width = scrolled + "%";
                   }}
                }});
            }}
        }});
    </script>
    """
    