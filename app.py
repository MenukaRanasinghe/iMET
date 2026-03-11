import streamlit as st
import textwrap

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
        "new_tab_only": True,
        "show_inline_link": False,
    },
    {
        "key": "h5p",
        "name": "H5P Generator",
        "description": "Auto-generate interactive H5P learning content",
        "icon": "🧩",
        "url": "https://h5p-autogen.streamlit.app/?embedded=true",
        "tag": "Interactive",
        "new_tab_only": False,
        "show_inline_link": True,
    },
    {
        "key": "study",
        "name": "Study Guide",
        "description": "Generate comprehensive study guides from your materials",
        "icon": "📚",
        "url": "https://study-gen.streamlit.app/?embedded=true",
        "tag": "Education",
        "new_tab_only": False,
        "show_inline_link": True,
    },
    {
        "key": "podcast",
        "name": "Podcast Creator",
        "description": "Easily create and produce podcasts with AI assistance",
        "icon": "🎧",
        "url": "https://easypodcastcreator.streamlit.app/?embedded=true",
        "tag": "Audio",
        "new_tab_only": False,
        "show_inline_link": True,
    },
    {
        "key": "slc_formatter",
        "name": "SLC Easy Formatter",
        "description": "Format SLC content quickly and consistently",
        "icon": "🪄",
        "url": "https://slc-easy-formatter.streamlit.app/?embedded=true",
        "tag": "Formatting",
        "new_tab_only": False,
        "show_inline_link": True,
    },
]

apps_by_key = {app["key"]: app for app in apps}

# Query param navigation
current_app = st.query_params.get("app", None)

# ── APP VIEW ──
if current_app and current_app in apps_by_key:
    app = apps_by_key[current_app]

    st.markdown(textwrap.dedent("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        .stApp {
            background: #0B0F19;
            font-family: 'Inter', sans-serif;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        header[data-testid="stHeader"] {background: transparent;}
        .block-container {
            padding-top: 1rem;
            padding-bottom: 0;
            max-width: 100%;
        }

        .back-link {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            height: 40px;
            padding: 0 14px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            font-size: 14px;
            background: rgba(56, 103, 214, 0.10);
            border: 1px solid rgba(56, 103, 214, 0.30);
            color: rgb(56, 103, 214) !important;
            white-space: nowrap;
        }

        .back-link:hover {
            background: rgba(56, 103, 214, 0.20);
            color: #fff !important;
            text-decoration: none;
        }
    </style>
    """), unsafe_allow_html=True)

    col_back, col_info = st.columns([1, 11])

    with col_back:
        st.markdown(
            '<a href="/" target="_self" class="back-link">← Back</a>',
            unsafe_allow_html=True,
        )

    with col_info:
        st.markdown(textwrap.dedent(f"""
        <div style="display:flex; align-items:center; gap:10px; padding-top:6px;">
            <span style="font-size:20px;">{app['icon']}</span>
            <span style="font-size:16px; font-weight:600; color:#F1F5F9;">{app['name']}</span>
            <span style="
                font-size:10px;
                font-weight:600;
                letter-spacing:0.05em;
                text-transform:uppercase;
                color:rgb(56,103,214);
                background:rgba(56,103,214,0.12);
                padding:3px 8px;
                border-radius:5px;
            ">{app['tag']}</span>
        </div>
        """), unsafe_allow_html=True)

    st.markdown(textwrap.dedent(f"""
    <iframe
        src="{app['url']}"
        style="
            width:100%;
            height:85vh;
            border:1px solid rgba(255,255,255,0.06);
            border-radius:12px;
            background:#0B0F19;
        "
        frameborder="0"
        allowfullscreen>
    </iframe>
    """), unsafe_allow_html=True)

# ── DASHBOARD VIEW ──
else:
    st.markdown(textwrap.dedent("""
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
            padding: 28px 24px 24px 24px;
            height: 260px;
            box-sizing: border-box;
            display: flex;
            flex-direction: column;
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
            flex-shrink: 0;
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
            flex-shrink: 0;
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

        .card-body {
            flex: 1;
        }

        .card-actions {
            margin-top: auto;
            padding-top: 18px;
            display: flex;
            align-items: center;
            gap: 14px;
            flex-wrap: wrap;
        }

        .launch-btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            height: 38px;
            padding: 0 18px;
            border-radius: 7px;
            background: rgb(56, 103, 214);
            color: #fff !important;
            text-decoration: none;
            font-weight: 600;
            font-size: 13px;
            white-space: nowrap;
            transition: all 0.2s ease;
        }

        .launch-btn:hover {
            background: rgb(76, 123, 234);
            color: #fff !important;
            text-decoration: none;
            transform: translateX(2px);
        }

        .inline-link {
            font-size: 13px;
            font-weight: 500;
            color: #93C5FD !important;
            text-decoration: none;
            white-space: nowrap;
        }

        .inline-link:hover {
            color: #BFDBFE !important;
            text-decoration: underline;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display: none;}
        header[data-testid="stHeader"] {background: transparent;}
        .block-container { max-width: 1400px; }
    </style>
    """), unsafe_allow_html=True)

    st.markdown(textwrap.dedent("""
    <div class="header">
        <div>
            <h1>My Apps</h1>
            <p>Select an app to continue</p>
        </div>
    </div>
    """), unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    def render_card(app, col):
        with col:
            if app["new_tab_only"]:
                actions_html = f"""
<div class="card-actions">
    <a href="{app['url']}" target="_blank" rel="noopener noreferrer" class="launch-btn">
        Open in New Tab ↗
    </a>
</div>
"""
            else:
                actions_html = f"""
<div class="card-actions">
    <a href="/?app={app['key']}" target="_self" class="launch-btn">
        Launch App →
    </a>
    <a href="{app['url']}" target="_blank" rel="noopener noreferrer" class="inline-link">
        Open in new tab ↗
    </a>
</div>
"""

            card_html = f"""
<div class="app-card">
    <div class="card-top">
        <div class="card-icon">{app['icon']}</div>
        <span class="card-tag">{app['tag']}</span>
    </div>
    <div class="card-body">
        <div class="card-title">{app['name']}</div>
        <div class="card-desc">{app['description']}</div>
    </div>
    {actions_html}
</div>
"""
            st.markdown(textwrap.dedent(card_html), unsafe_allow_html=True)

    # First row: 3 cards
    row1 = st.columns(3, gap="medium")
    render_card(apps[0], row1[0])
    render_card(apps[1], row1[1])
    render_card(apps[2], row1[2])

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    # Second row: 2 cards aligned left
    row2 = st.columns([1, 1, 1], gap="medium")
    render_card(apps[3], row2[0])
    render_card(apps[4], row2[1])
