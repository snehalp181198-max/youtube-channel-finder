import streamlit as st
import requests
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="YouTube Channel Finder",
    page_icon="▶️",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root variables ── */
:root {
    --red:     #FF0033;
    --dark:    #0A0A0A;
    --card-bg: #111111;
    --border:  #222222;
    --text:    #F0F0F0;
    --muted:   #888888;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

.stApp { background: var(--dark); }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 1rem 2rem;
    position: relative;
}
.hero-logo {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.4rem, 6vw, 4rem);
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1;
    color: #fff;
}
.hero-logo span { color: var(--red); }
.hero-sub {
    color: var(--muted);
    font-size: 1rem;
    margin-top: .5rem;
    font-weight: 300;
    letter-spacing: .5px;
}
.hero-divider {
    width: 48px; height: 3px;
    background: var(--red);
    margin: 1.2rem auto 0;
    border-radius: 2px;
}

/* ── Search bar wrapper ── */
.search-wrap {
    max-width: 640px;
    margin: 2rem auto 0;
}

/* ── Streamlit input override ── */
div[data-testid="stTextInput"] input {
    background: #1A1A1A !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1.1rem !important;
    transition: border-color .2s;
}
div[data-testid="stTextInput"] input:focus {
    border-color: var(--red) !important;
    box-shadow: 0 0 0 3px rgba(255,0,51,.12) !important;
}

/* ── Streamlit button override ── */
div[data-testid="stButton"] button {
    background: var(--red) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: .95rem !important;
    letter-spacing: .5px !important;
    padding: .6rem 1.8rem !important;
    transition: opacity .15s, transform .15s !important;
    cursor: pointer !important;
    width: 100% !important;
}
div[data-testid="stButton"] button:hover {
    opacity: .88 !important;
    transform: translateY(-1px) !important;
}

/* ── Results label ── */
.results-label {
    font-family: 'Syne', sans-serif;
    font-size: .75rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: var(--muted);
    margin: 2.5rem 0 1.2rem;
}

/* ── Channel card ── */
.channel-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    display: flex;
    gap: 1.2rem;
    align-items: flex-start;
    margin-bottom: 1rem;
    transition: border-color .2s, transform .2s;
    text-decoration: none;
}
.channel-card:hover {
    border-color: var(--red);
    transform: translateY(-2px);
}
.channel-thumb {
    width: 72px; height: 72px;
    border-radius: 50%;
    object-fit: cover;
    flex-shrink: 0;
    border: 2px solid var(--border);
}
.channel-thumb-placeholder {
    width: 72px; height: 72px;
    border-radius: 50%;
    background: #1e1e1e;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
    font-size: 1.8rem;
}
.channel-info { flex: 1; min-width: 0; }
.channel-name {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: .3rem;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.channel-desc {
    font-size: .88rem;
    color: var(--muted);
    line-height: 1.55;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    margin-bottom: .6rem;
}
.channel-link {
    display: inline-flex;
    align-items: center;
    gap: .35rem;
    font-size: .8rem;
    font-weight: 500;
    color: var(--red);
    text-decoration: none;
    letter-spacing: .3px;
}
.channel-link:hover { text-decoration: underline; }

/* ── Empty / error states ── */
.state-box {
    text-align: center;
    padding: 3rem 1rem;
    color: var(--muted);
    font-size: .95rem;
}
.state-box .icon { font-size: 2.4rem; margin-bottom: .6rem; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-logo">▶ Channel<span>Finder</span></div>
    <div class="hero-sub">Discover the best YouTube channels for any topic</div>
    <div class="hero-divider"></div>
</div>
""", unsafe_allow_html=True)

# ── API key ───────────────────────────────────────────────────────────────────
API_KEY = os.getenv("YOUTUBE_API_KEY", "")

if not API_KEY:
    st.warning(
        "⚠️ **No API key found.**  \n"
        "Set your YouTube Data API key as an environment variable called `YOUTUBE_API_KEY`, "
        "or paste it below (for local testing only — never share your key publicly)."
    )
    API_KEY = st.text_input(
        "YouTube Data API Key",
        type="password",
        placeholder="AIza...",
    )

# ── Search bar ────────────────────────────────────────────────────────────────
st.markdown('<div class="search-wrap">', unsafe_allow_html=True)
col_input, col_btn = st.columns([4, 1])
with col_input:
    query = st.text_input(
        label="Search topic",
        label_visibility="collapsed",
        placeholder="e.g. Python programming, AI, Finance, Marketing…",
    )
with col_btn:
    search_clicked = st.button("Search")
st.markdown("</div>", unsafe_allow_html=True)

# ── Helper: call YouTube API ──────────────────────────────────────────────────
def search_youtube_channels(query: str, api_key: str, max_results: int = 10):
    """
    Uses the YouTube Data API v3 to search for channels.
    Returns a list of channel dicts or raises an exception.
    """
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "channel",
        "maxResults": max_results,
        "key": api_key,
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    channels = []
    for item in data.get("items", []):
        snippet = item.get("snippet", {})
        channel_id = item.get("id", {}).get("channelId", "")
        channels.append({
            "name": snippet.get("title", "Unknown Channel"),
            "description": snippet.get("description", "No description available."),
            "thumbnail": snippet.get("thumbnails", {}).get("medium", {}).get("url", ""),
            "channel_id": channel_id,
            "url": f"https://www.youtube.com/channel/{channel_id}",
        })
    return channels


# ── Results ───────────────────────────────────────────────────────────────────
if search_clicked or query:
    if not API_KEY:
        st.error("Please enter your YouTube Data API key above to search.")
    elif not query.strip():
        st.error("Please enter a topic to search for.")
    else:
        with st.spinner("Searching YouTube…"):
            try:
                channels = search_youtube_channels(query.strip(), API_KEY)

                if not channels:
                    st.markdown("""
                    <div class="state-box">
                        <div class="icon">🔍</div>
                        <p>No channels found for <strong>{}</strong>. Try a different topic.</p>
                    </div>
                    """.format(query), unsafe_allow_html=True)
                else:
                    st.markdown(
                        f'<div class="results-label">{len(channels)} channels found for "{query}"</div>',
                        unsafe_allow_html=True,
                    )

                    for ch in channels:
                        thumb_html = (
                            f'<img class="channel-thumb" src="{ch["thumbnail"]}" alt="{ch["name"]}">'
                            if ch["thumbnail"]
                            else '<div class="channel-thumb-placeholder">📺</div>'
                        )
                        desc = ch["description"] or "No description available."

                        st.markdown(f"""
                        <a class="channel-card" href="{ch['url']}" target="_blank" rel="noopener">
                            {thumb_html}
                            <div class="channel-info">
                                <div class="channel-name">{ch['name']}</div>
                                <div class="channel-desc">{desc}</div>
                                <span class="channel-link">▶ Visit Channel →</span>
                            </div>
                        </a>
                        """, unsafe_allow_html=True)

            except requests.exceptions.HTTPError as e:
                status = e.response.status_code if e.response else "unknown"
                if status == 403:
                    st.error(
                        "**API Error 403 – Forbidden.**  \n"
                        "Your API key may be invalid, or the YouTube Data API hasn't been enabled "
                        "in your Google Cloud project. Check the setup instructions."
                    )
                elif status == 400:
                    st.error("**API Error 400 – Bad Request.** Double-check your API key.")
                else:
                    st.error(f"**YouTube API error {status}:** {e}")
            except requests.exceptions.ConnectionError:
                st.error("**Connection error.** Check your internet connection and try again.")
            except Exception as e:
                st.error(f"**Unexpected error:** {e}")
