import gradio as gr
from core.rag_engine import RAGEngine
import os

# Initialize Engine
engine = RAGEngine()
print("Starting ElderCare AI Initialization...")
engine.initialize_system()

# --- Design Tokens from Ronas IT Design Spec ---
COLORS = {
    "bg_primary": "#181516",      # Void Black
    "bg_surface": "#3F353A",      # Charcoal Rose
    "bg_input": "#5C3E45",        # Dark Mauve
    "text_primary": "#DEDAE3",    # Ghost White
    "text_muted": "#A08090",      # Muted Purple
    "text_onAccent": "#FFFFFF",
    "accent_primary": "#891E3C",  # Crimson Pink
    "accent_secondary": "#6F1695", # Deep Violet
    "accent_tertiary": "#A44C93",  # Mauve Purple
    "emergency_red": "#E63946"
}

GRADIENT = f"linear-gradient(135deg, {COLORS['accent_primary']} 0%, {COLORS['accent_secondary']} 100%)"

# --- Custom CSS based on Design Document ---
custom_css = f"""
:root {{
    --bg-primary: {COLORS['bg_primary']};
    --bg-surface: {COLORS['bg_surface']};
    --bg-input: {COLORS['bg_input']};
    --text-primary: {COLORS['text_primary']};
    --text-muted: {COLORS['text_muted']};
    --text-onAccent: {COLORS['text_onAccent']};
    --accent-primary: {COLORS['accent_primary']};
    --accent-secondary: {COLORS['accent_secondary']};
    --gradient-primary: {GRADIENT};
}}

* {{
    box-sizing: border-box;
}}

body, .gradio-container {{
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif !important;
}}

/* Headings - WCAG AAA (18+ for elderly) */
h1, h2, h3 {{
    color: var(--text-primary) !important;
    font-weight: 700 !important;
}}

h1 {{ font-size: 32px !important; }}
h2 {{ font-size: 24px !important; }}
h3 {{ font-size: 18px !important; }}

/* Body text - minimum 18px for accessibility */
p, span, label {{
    color: var(--text-primary) !important;
    font-size: 18px !important;
    line-height: 1.5 !important;
}}

/* Chat bubble styling */
.message.bot {{
    background-color: var(--bg-surface) !important;
    color: var(--text-primary) !important;
    border-radius: 4px 20px 20px 20px !important;
    font-size: 18px !important;
    padding: 16px 20px !important;
    border: none !important;
    line-height: 1.5 !important;
}}

.message.user {{
    background: var(--gradient-primary) !important;
    color: var(--text-onAccent) !important;
    border-radius: 20px 4px 20px 20px !important;
    font-size: 18px !important;
    padding: 16px 20px !important;
    border: none !important;
    line-height: 1.5 !important;
}}

/* Input fields - pill-shaped, dark background */
input[type="text"], input[type="password"], textarea {{
    background-color: var(--bg-input) !important;
    color: var(--text-primary) !important;
    border: 2px solid transparent !important;
    border-radius: 28px !important;
    padding: 14px 20px !important;
    font-size: 18px !important;
    transition: border 0.3s ease !important;
}}

input[type="text"]:focus, input[type="password"]:focus, textarea:focus {{
    border: 2px solid var(--accent-tertiary) !important;
    outline: none !important;
}}

input[type="text"]::placeholder, textarea::placeholder {{
    color: var(--text-muted) !important;
    opacity: 0.8 !important;
}}

/* Primary Gradient Button */
button, .btn {{
    font-size: 18px !important;
    font-weight: 600 !important;
    border-radius: 12px !important;
    border: none !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    min-height: 48px !important;
}}

button.primary, button:not(.secondary):not(.emergency-btn) {{
    background: var(--gradient-primary) !important;
    color: var(--text-onAccent) !important;
}}

button.primary:hover {{
    filter: brightness(1.1) !important;
}}

/* Emergency Button - High Contrast */
button.emergency-btn {{
    background-color: #E63946 !important;
    color: white !important;
    font-weight: 800 !important;
    font-size: 20px !important;
    box-shadow: 0 4px 12px rgba(230, 57, 70, 0.4) !important;
    padding: 16px 32px !important;
}}

button.emergency-btn:hover {{
    filter: brightness(1.15) !important;
    box-shadow: 0 6px 20px rgba({COLORS['emergency_red']}, 0.6) !important;
}}

button.emergency-btn:active {{
    transform: translateY(2px) !important;
}}

/* Secondary Button */
button.secondary {{
    background-color: var(--bg-surface) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--accent-tertiary) !important;
}}

button.secondary:hover {{
    background-color: var(--text-muted) !important;
}}

/* Panels and containers */
.panel, .gradio-box {{
    background-color: var(--bg-primary) !important;
    border: none !important;
}}

/* Tabs */
.tabs {{
    border: none !important;
}}

.tabitem {{
    background: transparent !important;
    border: none !important;
}}

button[id*="tab"] {{
    background: transparent !important;
    color: var(--text-primary) !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    font-weight: 600 !important;
    font-size: 16px !important;
    padding: 12px 16px !important;
}}

button[id*="tab"]:hover {{
    border-bottom-color: var(--accent-primary) !important;
}}

button[id*="tab"].selected {{
    border-bottom: 3px solid var(--accent-primary) !important;
    color: var(--text-primary) !important;
}}

/* Chatbot container */
#chatbot {{
    height: 500px !important;
    border: none !important;
    background-color: var(--bg-primary) !important;
}}

/* Close button styling */
.button-row {{
    margin-top: 20px !important;
}}

/* Audio player */
audio {{
    width: 100% !important;
}}

/* Improve overall spacing and readability */
.gr-group {{
    margin: 20px 0 !important;
}}

.gr-form {{
    gap: 16px !important;
}}
"""

def chat_interface(user_text, audio_in, history):
    """
    Main chat interface handling both text and voice input.
    Processes query through RAG pipeline and returns answer with sources and TTS audio.
    """
    # Determine the input source
    query_text = ""
    
    if user_text:
        query_text = user_text.strip()
    elif audio_in:
        # Process STT
        query_text = engine.voice_handler.stt(audio_in)
    
    if not query_text:
        return history, None, ""
    
    # Append user query to history
    history = history or []
    history.append((query_text, None))
    yield history, None, ""
    
    # Process through RAG pipeline
    answer, sources, context_docs, is_emergency = engine.process_query(query_text)
    
    # Format answer with sources if available
    if sources and not is_emergency:
        # Add source citation as a smaller footnote
        answer = f"{answer}\n\n__{sources}__"
    
    # Update history with answer
    history[-1] = (query_text, answer)
    
    # Generate TTS for audible response
    # For emergency responses, use slightly faster speed
    tts_audio_path = engine.voice_handler.tts(answer, slow=not is_emergency)
    
    yield history, tts_audio_path, ""


def trigger_emergency(history):
    """
    Triggered by the emergency button. Immediately shows emergency response.
    """
    history = history or []
    query_text = "🚨 EMERGENCY"
    history.append((query_text, None))
    yield history, None
    
    # Call with a clear emergency keyword
    answer, sources, _, _ = engine.process_query("emergency help")
    history[-1] = (query_text, answer)
    
    # Generate TTS - fast delivery for emergencies
    tts_audio_path = engine.voice_handler.tts(answer, slow=False)
    
    # Add a visual indicator that this is emergency
    yield history, tts_audio_path

def clear_conversation():
    engine.reset_session()
    return [], None, ""

# --- Build Gradio UI with Accessible Design ---
with gr.Blocks(css=custom_css, title="ElderCare AI - Voice Assistant for Seniors") as demo:
    # Header Section
    gr.HTML(
        "<div style='text-align: center; padding: 32px 0; border-bottom: 1px solid #5C3E45;'>"
        "<h1 style='margin: 0; font-size: 40px;'>🌿 ElderCare AI</h1>"
        "<p style='font-size: 20px; color: #A08090; margin: 8px 0;'>Voice-Controlled Assistant for the Elderly</p>"
        "<p style='font-size: 16px; color: #A08090;'>Get information about government schemes & health, naturally.</p>"
        "</div>"
    )
    
    with gr.Row(scale=1):
        emergency_btn = gr.Button(
            "🚨 EMERGENCY HELP NOW 🚨",
            elem_classes=["emergency-btn"],
            scale=1,
            size="lg"
        )
    
    # Main Chat Interface
    gr.HTML("<p style='font-size: 16px; color: #A08090; margin-top: 20px;'>💬 <strong>Ask Your Question</strong></p>")
    
    chatbot = gr.Chatbot(
        elem_id="chatbot",
        bubble_full_width=False,
        avatar_images=(None, "https://api.dicebear.com/7.x/bottts/svg?seed=eldercare&radius=50&backgroundColor=3F353A"),
        height=500,
        show_label=False
    )
    
    # Audio output (autoplay)
    audio_player = gr.Audio(
        visible=True,
        autoplay=True,
        label="Voice Response",
        show_label=False,
        scale=1
    )
    
    # Input Tabs
    with gr.Tabs():
        with gr.Tab("💬 Keyboard Input", id="keyboard_tab"):
            gr.HTML("<p style='font-size: 16px; margin-bottom: 16px;'>Type your question below:</p>")
            with gr.Row():
                txt_input = gr.Textbox(
                    show_label=False,
                    placeholder="E.g., 'What is the PMVVY pension scheme?' or 'Tell me about thyroid medications'",
                    container=False,
                    scale=8,
                    lines=2
                )
                send_btn = gr.Button("📤 Send", elem_classes=["primary"], scale=2, size="lg")
        
        with gr.Tab("🎙️ Voice Input", id="voice_tab"):
            gr.HTML(
                "<div style='padding: 16px; background-color: #3F353A; border-radius: 12px; text-align: center;'>"
                "<p style='font-size: 18px; margin: 0;'>🎤 <strong>Voice Mode</strong></p>"
                "<p style='font-size: 16px; color: #A08090; margin: 8px 0;'>Tap the microphone below and speak naturally.</p>"
                "<p style='font-size: 14px; color: #A08090;'>The system will transcribe and answer your question.</p>"
                "</div>"
            )
            audio_input = gr.Audio(
                sources=["microphone"],
                type="filepath",
                label="Microphone Input",
                show_download_button=False,
                scale=1
            )
            voice_send_btn = gr.Button("🎤 Ask Using Voice", elem_classes=["primary"], size="lg", scale=1)
    
    # Action Buttons
    with gr.Row():
        clear_btn = gr.Button("🔄 Clear Conversation", elem_classes=["secondary"], scale=1, size="lg")
    
    # Footer
    gr.HTML(
        "<div style='margin-top: 32px; padding-top: 16px; border-top: 1px solid #5C3E45; text-align: center;'>"
        "<p style='font-size: 14px; color: #A08090;'><strong>⚕️ Medical Disclaimer:</strong> "
        "ElderCare AI provides informational support only. For medical emergencies, always call 108 (Ambulance) immediately.</p>"
        "<p style='font-size: 12px; color: #A08090;'>Information is current as of March 2026. "
        "Government schemes and requirements may change.</p>"
        "</div>"
    )
    
    # --- Event Handlers ---
    # Text input submission
    txt_input.submit(
        chat_interface,
        inputs=[txt_input, audio_input, chatbot],
        outputs=[chatbot, audio_player, txt_input]
    )
    send_btn.click(
        chat_interface,
        inputs=[txt_input, audio_input, chatbot],
        outputs=[chatbot, audio_player, txt_input]
    )
    
    # Voice input submission
    voice_send_btn.click(
        chat_interface,
        inputs=[txt_input, audio_input, chatbot],
        outputs=[chatbot, audio_player, txt_input]
    )
    
    # Emergency button
    emergency_btn.click(
        trigger_emergency,
        inputs=[chatbot],
        outputs=[chatbot, audio_player]
    )
    
    # Clear conversation
    clear_btn.click(
        clear_conversation,
        inputs=[],
        outputs=[chatbot, audio_player, txt_input]
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)
