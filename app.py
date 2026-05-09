"""
P01 — YouTube Content Creation Agent
app.py — Streamlit UI
Run with: streamlit run app.py
"""

import streamlit as st
import sys
import os
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from agent import run_agent

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="YouTube Content Agent",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0f0f0f; color: #f1f1f1; }
    .main-title {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ff0000, #ff6b6b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .subtitle {
        color: #aaaaaa;
        font-size: 1rem;
        margin-top: 0;
    }
    .step-box {
        background: #1a1a1a;
        border-left: 3px solid #ff0000;
        padding: 10px 14px;
        border-radius: 4px;
        margin-bottom: 8px;
        font-size: 0.85rem;
    }
    .step-tool {
        color: #ff6b6b;
        font-weight: bold;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .script-output {
        background: #141414;
        border: 1px solid #282828;
        border-radius: 8px;
        padding: 20px 24px;
        font-family: 'Georgia', serif;
        font-size: 0.95rem;
        line-height: 1.8;
        white-space: pre-wrap;
    }
    .metric-card {
        background: #1a1a1a;
        border-radius: 8px;
        padding: 16px;
        text-align: center;
        border: 1px solid #282828;
    }
    .tip-box {
        background: #1a1a1a;
        border: 1px solid #333;
        border-radius: 6px;
        padding: 12px 16px;
        font-size: 0.82rem;
        color: #aaa;
    }
</style>
""", unsafe_allow_html=True)


# ─── Session State ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.markdown("---")

    tone = st.selectbox(
        "🎭 Video Tone",
        options=["Educational", "Entertaining", "Storytelling", "Motivational", "Documentary"],
        index=0,
        help="Sets the overall voice and style of the script"
    )

    length = st.selectbox(
        "⏱️ Target Video Length",
        options=["3-5 minutes", "8-10 minutes", "15-20 minutes"],
        index=1,
        help="Affects script depth and number of sections"
    )

    st.markdown("---")
    st.markdown("### 📊 Session Stats")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Scripts Generated", len(st.session_state.history))
    with col2:
        total_words = sum(
            len(r.get("script", "").split())
            for r in st.session_state.history
        )
        st.metric("Total Words", f"{total_words:,}")

    st.markdown("---")

    if st.session_state.history:
        st.markdown("### 🕓 History")
        for i, item in enumerate(reversed(st.session_state.history[-5:])):
            st.markdown(
                f"<div class='tip-box'>#{len(st.session_state.history)-i}. "
                f"<b>{item['topic'][:35]}...</b></div>",
                unsafe_allow_html=True
            )

    st.markdown("---")
    st.markdown(
        "<div class='tip-box'>💡 <b>Tip:</b> Be specific with your topic. "
        "'AI in oil & gas safety systems 2025' works better than 'AI'.</div>",
        unsafe_allow_html=True
    )


# ─── Main Header ──────────────────────────────────────────────────────────────
st.markdown('<h1 class="main-title">🎬 YouTube Content Agent</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Research → Script → Titles — powered by AI agents</p>', unsafe_allow_html=True)
st.markdown("---")


# ─── Input Row ────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1])

with col_input:
    topic = st.text_input(
        "Enter your YouTube topic",
        placeholder="e.g. How AI is transforming EPC project controls in 2025",
        label_visibility="collapsed"
    )

with col_btn:
    generate = st.button("🚀 Generate", use_container_width=True, type="primary")


# ─── Example Topics ───────────────────────────────────────────────────────────
st.markdown("**Quick examples:**")
example_cols = st.columns(4)
examples = [
    "AI in oil & gas project controls",
    "Primavera P6 tips for planners",
    "How to pass PMP exam in 2025",
    "EPC project delays root causes"
]
for i, ex in enumerate(examples):
    with example_cols[i]:
        if st.button(ex, key=f"ex_{i}", use_container_width=True):
            topic = ex
            generate = True

st.markdown("---")


# ─── Agent Execution ──────────────────────────────────────────────────────────
if generate and topic.strip():
    with st.status("🤖 Agent working...", expanded=True) as status:
        st.write("🔍 Searching the web for recent information...")
        st.write("✍️ Writing your script...")
        st.write("💡 Generating title ideas...")

        start_time = time.time()
        result = run_agent(topic=topic.strip(), tone=tone.lower(), length=length)
        elapsed = round(time.time() - start_time, 1)

        if result["error"]:
            status.update(label="❌ Error occurred", state="error")
        else:
            status.update(label=f"✅ Done in {elapsed}s", state="complete")

    if result["error"]:
        st.error(f"Agent error: {result['error']}")
        st.info("Check your API keys in the .env file and try again.")
    else:
        st.session_state.last_result = {**result, "topic": topic, "tone": tone, "length": length}
        st.session_state.history.append(st.session_state.last_result)

elif generate and not topic.strip():
    st.warning("Please enter a topic first.")


# ─── Results Display ──────────────────────────────────────────────────────────
if st.session_state.last_result:
    result = st.session_state.last_result
    script = result.get("script", "")
    steps  = result.get("steps", [])

    # Metrics row
    word_count  = len(script.split())
    read_time   = round(word_count / 130)
    section_count = script.count("##") + script.count("**[")

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("📝 Words", f"{word_count:,}")
    with m2:
        st.metric("⏱️ Est. Read Time", f"{read_time} min")
    with m3:
        st.metric("🔧 Agent Steps", len(steps))
    with m4:
        st.metric("🎭 Tone", result.get("tone", "").capitalize())

    st.markdown("---")

    # Two column layout: script + steps
    col_script, col_steps = st.columns([3, 2])

    with col_script:
        st.markdown("### 📄 Generated Script")
        st.markdown(
            f"<div class='script-output'>{script.replace(chr(10), '<br>')}</div>",
            unsafe_allow_html=True
        )
        st.markdown("")

        # Download + Copy
        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                label="⬇️ Download Script (.txt)",
                data=script,
                file_name=f"yt_script_{result['topic'][:30].replace(' ','_')}.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with dl2:
            st.download_button(
                label="⬇️ Download as Markdown",
                data=f"# YouTube Script: {result['topic']}\n\n{script}",
                file_name=f"yt_script_{result['topic'][:30].replace(' ','_')}.md",
                mime="text/markdown",
                use_container_width=True,
            )

    with col_steps:
        st.markdown("### 🔍 Agent Reasoning Steps")
        if steps:
            for step in steps:
                st.markdown(
                    f"""<div class='step-box'>
                    <div class='step-tool'>Step {step['step']} → {step['tool']}</div>
                    <div style='color:#ccc;margin-top:4px;font-size:0.82rem'>
                        <b>Input:</b> {step['input'][:100]}
                    </div>
                    <div style='color:#888;margin-top:4px;font-size:0.78rem'>
                        <b>Result:</b> {step['result_preview'][:150]}
                    </div>
                    </div>""",
                    unsafe_allow_html=True
                )
        else:
            st.info("Run the agent to see its reasoning steps here.")

        st.markdown("### 🔁 Refine")
        followup = st.text_input("Ask the agent to refine the script", placeholder="Make it funnier / Shorten the intro / Add more statistics")
        if st.button("✨ Refine", use_container_width=True) and followup:
            with st.spinner("Refining..."):
                refined = run_agent(
                    topic=f"{followup}. Original topic: {result['topic']}",
                    tone=result.get("tone", "educational"),
                    length=result.get("length", "8-10 minutes")
                )
                if not refined["error"]:
                    st.session_state.last_result["script"] = refined["script"]
                    st.rerun()
                else:
                    st.error(refined["error"])

else:
    st.info("👆 Enter a topic above and click Generate to create your YouTube script.")
