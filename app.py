"""
app.py - Gradio UI for AI Career Counselor
Run: python app.py
"""

import gradio as gr
import os
import threading
from dotenv import load_dotenv
from crew import run_career_counselor
from memory import ConversationMemory

load_dotenv()

# Global memory instance (persists across Gradio interactions in a session)
memory = ConversationMemory(max_turns=5)
memory_lock = threading.Lock()

# ── CSS ────────────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&display=swap');

:root {
    --bg: #0a0a0f;
    --surface: #12121a;
    --border: #1e1e2e;
    --accent: #7c3aed;
    --accent2: #06b6d4;
    --accent3: #f59e0b;
    --text: #e2e8f0;
    --muted: #64748b;
    --success: #10b981;
}

body, .gradio-container {
    background: var(--bg) !important;
    font-family: 'DM Mono', monospace !important;
    color: var(--text) !important;
}

/* Header */
.header-box {
    background: linear-gradient(135deg, #1e1e2e 0%, #12121a 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 32px 40px;
    margin-bottom: 8px;
    position: relative;
    overflow: hidden;
}
.header-box::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(ellipse at 30% 50%, rgba(124,58,237,0.08) 0%, transparent 60%),
                radial-gradient(ellipse at 70% 50%, rgba(6,182,212,0.06) 0%, transparent 60%);
    pointer-events: none;
}
.header-title {
    font-family: 'Syne', sans-serif !important;
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    background: linear-gradient(90deg, #7c3aed, #06b6d4) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    margin: 0 !important;
    line-height: 1.2 !important;
}
.header-sub {
    color: var(--muted) !important;
    font-size: 0.85rem !important;
    margin-top: 8px !important;
    font-family: 'DM Mono', monospace !important;
}

/* Tabs */
.tab-nav {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 4px !important;
}
.tab-nav button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    color: var(--muted) !important;
    border-radius: 8px !important;
    transition: all 0.2s !important;
}
.tab-nav button.selected {
    background: var(--accent) !important;
    color: white !important;
}

/* Input */
textarea, input[type="text"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.9rem !important;
}
textarea:focus, input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(124,58,237,0.2) !important;
}

/* Buttons */
.btn-primary {
    background: linear-gradient(135deg, var(--accent), #5b21b6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    padding: 12px 28px !important;
    cursor: pointer !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 15px rgba(124,58,237,0.3) !important;
}
.btn-primary:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(124,58,237,0.4) !important;
}
.btn-secondary {
    background: var(--surface) !important;
    color: var(--muted) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    padding: 8px 16px !important;
}

/* Output panels */
.output-panel {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 20px !important;
}
.output-label {
    font-family: 'Syne', sans-serif !important;
    font-size: 0.75rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: var(--accent2) !important;
    margin-bottom: 12px !important;
}

/* Status bar */
.status-bar {
    display: flex;
    gap: 8px;
    align-items: center;
    padding: 10px 16px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    font-size: 0.8rem;
    color: var(--muted);
    font-family: 'DM Mono', monospace;
}
.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--success);
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

/* Agent badges */
.agent-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    font-family: 'Syne', sans-serif;
    margin: 2px;
}
.badge-1 { background: rgba(124,58,237,0.2); color: #a78bfa; border: 1px solid rgba(124,58,237,0.3); }
.badge-2 { background: rgba(6,182,212,0.2); color: #67e8f9; border: 1px solid rgba(6,182,212,0.3); }
.badge-3 { background: rgba(245,158,11,0.2); color: #fcd34d; border: 1px solid rgba(245,158,11,0.3); }
.badge-4 { background: rgba(16,185,129,0.2); color: #6ee7b7; border: 1px solid rgba(16,185,129,0.3); }

/* Markdown output styling */
.prose { line-height: 1.7; }
.prose h1, .prose h2, .prose h3 {
    font-family: 'Syne', sans-serif;
    color: var(--text);
}
"""

# ── Helper: Build the Gradio output markdown ───────────────────────────────────
def format_section(title: str, content: str, color: str = "#7c3aed") -> str:
    return f"""
<div style="background:#12121a;border:1px solid #1e1e2e;border-radius:12px;padding:20px;margin-bottom:16px;">
<p style="font-family:'Syne',sans-serif;font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:{color};margin-bottom:12px;">{title}</p>
<div style="font-family:'DM Mono',monospace;font-size:0.88rem;line-height:1.75;color:#e2e8f0;white-space:pre-wrap;">{content}</div>
</div>
"""

# ── Main inference function ────────────────────────────────────────────────────
def counsel(user_input: str):
    if not user_input.strip():
        yield (
            gr.update(value="⚠️ Please describe your background and career goals."),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
        )
        return

    key = os.getenv("GROQ_API_KEY", "")
    if not key:
        yield (
            gr.update(value="❌ GROQ_API_KEY not found. Add it to your .env file and restart."),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
        )
        return

    # Show "thinking" state
    yield (
        gr.update(value="🤔 **Profile Analyzer** is reading your background..."),
        gr.update(value="⏳ waiting for Profile Analysis to complete..."),
        gr.update(value="⏳ waiting for Skill Gap Analysis..."),
        gr.update(value="⏳ waiting for Career Plan..."),
        gr.update(value=f"🧠 Memory: {memory.turn_count()} previous turn(s) loaded"),
    )

    try:
        with memory_lock:
            outputs = run_career_counselor(user_input, memory)

        yield (
            gr.update(value=outputs["profile"]),
            gr.update(value=outputs["skill_gaps"]),
            gr.update(value=outputs["courses"]),
            gr.update(value=outputs["career_plan"]),
            gr.update(value=f"✅ Done! Memory: {memory.turn_count()} turn(s) stored. Ask a follow-up to refine!"),
        )

    except Exception as e:
        err = f"❌ Error: {str(e)}\n\nCheck your GROQ_API_KEY and internet connection."
        yield (
            gr.update(value=err),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
            gr.update(value=""),
        )


def clear_memory():
    with memory_lock:
        memory.clear()
    return gr.update(value="🗑️ Memory cleared. Starting a fresh conversation!")


# ── Gradio App ─────────────────────────────────────────────────────────────────
with gr.Blocks(css=CUSTOM_CSS, title="AI Career Counselor", theme=gr.themes.Base()) as demo:

    # Header
    gr.HTML("""
    <div class="header-box">
        <h1 class="header-title">🎯 AI Career Counselor</h1>
        <p class="header-sub">
            Powered by CrewAI · Groq LLaMA 3 · 4 Specialized Agents · Conversation Memory
        </p>
        <div style="margin-top:16px;display:flex;gap:8px;flex-wrap:wrap;">
            <span class="agent-badge badge-1">👤 Profile Analyzer</span>
            <span class="agent-badge badge-2">🔍 Skill Gap Analyzer</span>
            <span class="agent-badge badge-3">📚 Course Recommender</span>
            <span class="agent-badge badge-4">🚀 Career Advisor</span>
        </div>
    </div>
    """)

    gr.HTML('<p style="font-family:\'Syne\',sans-serif;font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#7c3aed;margin:16px 0 8px;">DESCRIBE YOUR BACKGROUND & GOALS</p>')
    user_input = gr.Textbox(
        placeholder=(
            "e.g., I'm a final-year CS student at RVCE with skills in Python, "
            "basic ML (numpy, pandas, sklearn), and some web dev. I want to get into "
            "AI/ML engineering at product companies. I have 6 months before placement season."
        ),
        lines=5,
        show_label=False,
    )

    with gr.Row():
        submit_btn = gr.Button("🔍 Analyze My Career", elem_classes=["btn-primary"])
        clear_btn = gr.Button("🗑️ Clear Memory", elem_classes=["btn-secondary"])

    status_out = gr.Markdown(
        value="Ready. Enter your profile above and click Analyze.",
        elem_classes=["status-bar"]
    )

    gr.HTML("<hr style='border-color:#1e1e2e;margin:24px 0;'>")

    # Output tabs
    with gr.Tabs():
        with gr.Tab("👤 Profile Analysis"):
            profile_out = gr.Markdown(
                label="",
                value="*Your career profile will appear here...*"
            )

        with gr.Tab("🔍 Skill Gaps"):
            skills_out = gr.Markdown(
                label="",
                value="*Skill gap analysis will appear here...*"
            )

        with gr.Tab("📚 Learning Path"):
            courses_out = gr.Markdown(
                label="",
                value="*Course recommendations will appear here...*"
            )

        with gr.Tab("🚀 Career Strategy"):
            plan_out = gr.Markdown(
                label="",
                value="*Your personalized career roadmap will appear here...*"
            )

    # Example prompts
    gr.HTML("<hr style='border-color:#1e1e2e;margin:24px 0;'>")
    gr.HTML('<p style="font-family:\'Syne\',sans-serif;font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#64748b;margin-bottom:12px;">EXAMPLE PROMPTS (click to try)</p>')

    gr.Examples(
        examples=[
            ["I'm a final-year CS student at RVCE with Python, basic ML (sklearn, pandas), and some Flask experience. I want to get into ML engineering at a product startup. Placement season is in 6 months."],
            ["I'm a 3rd-year IT student who loves web development. I know HTML, CSS, JavaScript, and a bit of React. I want to become a full-stack developer. Budget is tight — prefer free resources."],
            ["I graduated 2 years ago in CS, currently working in software testing. I want to transition into data science. I know SQL and basic Python. How do I make this switch?"],
            ["I'm a non-CS student (Electronics Engineering) who wants to break into AI/ML. I know C and some Python. What's the most realistic path for me?"],
        ],
        inputs=user_input,
    )

    # Wire up buttons
    submit_btn.click(
        fn=counsel,
        inputs=[user_input],
        outputs=[profile_out, skills_out, courses_out, plan_out, status_out],
    )

    clear_btn.click(
        fn=clear_memory,
        outputs=[status_out]
    )

    gr.HTML("""
    <div style="text-align:center;padding:24px;color:#374151;font-size:0.75rem;font-family:'DM Mono',monospace;">
        Built with CrewAI · Groq LLaMA 3 70B · Gradio 5 &nbsp;|&nbsp; 
        <span style="color:#7c3aed;">💡 Tip: Ask follow-up questions — memory is preserved across turns!</span>
    </div>
    """)


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False,
        show_error=True,
    )
