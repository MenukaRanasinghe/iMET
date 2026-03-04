import streamlit as st

st.set_page_config(
    page_title="My Apps",
    page_icon="ℹ️",
    layout="wide",
)

# Apps data
apps = [
    {
        "key": "azure",
        "name": "Azure VoiceOver",
        "description": "Text to Speech audio creation powered by Azure AI voices",
        "icon": "🎙️",
        "url": "https://azure-voice-over.vercel.app/",
        "tag": "Audio",
        "new_tab": True,
    },
    {
        "key": "h5p",
        "name": "H5P Generator",
        "description": "Auto-generate interactive H5P learning content",
        "icon": "🧩",
        "url": "https://h5p-autogen.streamlit.app/?embedded=true",
        "tag": "Interactive",
        "new_tab": False,
    },
    {
        "key": "study",
        "name": "Study Guide",
        "description": "Generate comprehensive study guides from your materials",
        "icon": "📚",
        "url": "https://study-gen.streamlit.app/?embedded=true",
        "tag": "Education",
        "new_tab": False,
    },
    {
        "key": "podcast",
        "name": "Podcast Creator",
        "description": "Easily create and produce podcasts with AI assistance",
        "icon": "🎧",
        "url": "https://easypodcastcreator.streamlit.app/?embedded=true",
        "tag": "Audio",
        "new_tab": False,
    },
]

# Session state for navigation
if "current_app" not in st.session_state:
    st.session_state.current_app = None

# ── APP VIEW (iframe + back button) ──
if st.session_state.current_app:
    app = next(a for a in apps if a["key"] == st.session_state.current_app)

    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        .stApp { background: #0B0F19; font-family: 'Inter', sans-serif; }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        header[data-testid="stHeader"] {background: transparent;}
        .block-container { padding-top: 1rem; padding-bottom: 0; max-width: 100%; }
        
        /* Back button */
        .stButton > button {
            background: rgba(56, 103, 214, 0.1) !important;
            border: 1px solid rgba(56, 103, 214, 0.3) !important;
            color: rgb(56, 103, 214) !important;
            font-weight: 600 !important;
            border-radius: 8px !important;
        }
        .stButton > button:hover {
            background: rgba(56, 103, 214, 0.2) !important;
            color: #fff !important;
        }
    </style>
    """, unsafe_allow_html=True)

    col_back, col_info = st.columns([1, 11])
    with col_back:
        if st.button("← Back", key="back_btn"):
            st.session_state.current_app = None
            st.rerun()
    with col_info:
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:10px; padding-top:6px;">
            <span style="font-size:20px;">{app['icon']}</span>
            <span style="font-family:Inter,sans-serif; font-size:16px; font-weight:600; color:#F1F5F9;">{app['name']}</span>
            <span style="font-size:10px; font-weight:600; letter-spacing:0.05em; text-transform:uppercase; color:rgb(56,103,214); background:rgba(56,103,214,0.12); padding:3px 8px; border-radius:5px;">{app['tag']}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <iframe src="{app['url']}" 
        style="width:100%; height:85vh; border:1px solid rgba(255,255,255,0.06); border-radius:12px; background:#0B0F19;"
        frameborder="0" allowfullscreen>
    </iframe>
    """, unsafe_allow_html=True)

# ── DASHBOARD VIEW ──
else:
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        .stApp {
            background: #0B0F19;
            font-family: 'Inter', sans-serif;
        }

        .header h1 {
            margin: 0;
            font-size: 26px;
            font-weight: 700;
            color: #F1F5F9;
            letter-spacing: -0.03em;
        }

        .header p {
            margin: 2px 0 0;
            font-size: 14px;
            color: #64748B;
        }

        .app-card {
            background: #111627;
            border: 1px solid rgba(255,255,255,0.05);
            border-top: 3px solid rgb(56, 103, 214);
            border-radius: 14px;
            padding: 28px 24px;
            padding-bottom: 74px;
            overflow: visible;
            height: 230px;
            display: flex;
            flex-direction: column;
            box-sizing: border-box;
            position: relative;
        }

        .card-top {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 14px;
        }

        .card-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            background: rgba(56, 103, 214, 0.15);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
        }

        .card-tag {
            font-size: 10.5px;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            padding: 4px 10px;
            border-radius: 6px;
            color: rgb(56, 103, 214);
            background: rgba(56, 103, 214, 0.12);
        }

        .card-title {
            margin: 0 0 6px;
            font-size: 17px;
            font-weight: 600;
            color: #F1F5F9;
        }

        .card-desc {
            margin: 0;
            font-size: 13px;
            color: #64748B;
            line-height: 1.5;
        }


        /* Pull the Streamlit button up into the card */
        .stColumn .stButton {
            margin-top: -58px;
            position: relative;
            z-index: 2;
            padding-left: 24px;
            padding-bottom: 16px;
        }
        .stColumn .stButton > div {
            margin: 0 !important;
            padding: 0 !important;
        }

        /* Style the Streamlit buttons as Launch buttons */
        .stButton > button {
            background: rgb(56, 103, 214) !important;
            border: none !important;
            color: #fff !important;
            border-radius: 7px !important;
            font-weight: 600 !important;
            font-size: 13px !important;
            padding: 0 22px !important;
            height: 38px !important;
            min-height: 38px !important;
            max-height: 38px !important;
            line-height: 38px !important;
            cursor: pointer !important;
            transition: all 0.2s !important;
            width: auto !important;
            box-sizing: border-box !important;
        }
        .stButton > button:hover {
            background: rgb(76, 123, 234) !important;
            transform: translateX(2px);
        }
        .stButton > button:active, .stButton > button:focus {
            background: rgb(46, 93, 204) !important;
            color: #fff !important;
        }

        /* New-tab link styled as Launch button — exact same size */
        .new-tab-launch {
            display: inline-block;
            background: rgb(56, 103, 214);
            border: none;
            color: #fff !important;
            border-radius: 7px;
            font-weight: 600;
            font-size: 13px;
            padding: 0 22px;
            height: 38px;
            line-height: 38px;
            cursor: pointer;
            transition: all 0.2s;
            text-decoration: none;
            font-family: 'Inter', sans-serif;
            box-sizing: border-box;
        }
        .new-tab-launch:hover {
            background: rgb(76, 123, 234);
            transform: translateX(2px);
            color: #fff !important;
            text-decoration: none;
        }

        .new-tab-btn-wrap {
            margin-top: -58px;
            position: relative;
            z-index: 2;
            padding-left: 24px;
            padding-bottom: 30px;
        }

        /* Hide default Streamlit elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        header[data-testid="stHeader"] {background: transparent;}
        .block-container { max-width: 900px; }
    </style>
    """, unsafe_allow_html=True)

    # Header
    st.markdown("""
    <div class="header">
        <div>
            <h1> My Apps</h1>
            <p>Select an app to launch</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height: 16px'></div>", unsafe_allow_html=True)

    # Render cards row by row
    for row_start in range(0, len(apps), 2):
        cols = st.columns(2, gap="medium")
        for j in range(2):
            idx = row_start + j
            if idx < len(apps):
                app = apps[idx]
                with cols[j]:
                    st.markdown(f"""
                    <div class="app-card">
                        <div class="card-top">
                            <div class="card-icon">{app['icon']}</div>
                            <span class="card-tag">{app['tag']}</span>
                        </div>
                        <div class="card-title">{app['name']}</div>
                        <div class="card-desc">{app['description']}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    if app.get("new_tab"):
                        # Render an HTML link styled as the launch button
                        st.markdown(f"""
                        <div class="new-tab-btn-wrap">
                            <a href="{app['url']}" target="_blank" rel="noopener noreferrer" class="new-tab-launch">
                                Open in New Tab ↗
                            </a>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        if st.button(f"Launch App →", key=app["key"]):
                            st.session_state.current_app = app["key"]
                            st.rerun()