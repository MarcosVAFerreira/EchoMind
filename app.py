
    import streamlit as st
except ModuleNotFoundError:
    raise ModuleNotFoundError(
        "Streamlit is not installed. Run: pip install -r requirements.txt"
    )

# ✅ NOW IMPORTS WILL WORK
from utils.speech_to_text import transcribe_audio
from utils.chatgpt import get_chat_response
from utils.text_to_speech import text_to_speech

st.set_page_config(page_title="EchoMind", layout="centered")

st.title("🎙️ EchoMind")
st.markdown("Voice AI Interface")

uploaded_file = st.file_uploader("Upload your audio", type=["wav", "mp3"])

if uploaded_file:
    st.audio(uploaded_file)
    
    file_path = os.path.join(ROOT_DIR, "temp_audio.wav")

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.info("Transcribing...")

    try:
        text = transcribe_audio(file_path)
    except Exception as e:
        st.error(f"Error during transcription: {e}")
        st.stop()

    st.success("Transcription:")
    st.write(text)

    st.info("Thinking...")

    try:
        response = get_chat_response(text)
    except Exception as e:
        st.error(f"Error calling ChatGPT: {e}")
        st.stop()

    st.success("AI Response:")
    st.write(response)

    try:
        audio_file = text_to_speech(response)
        st.audio(audio_file)
    except Exception as e:
        st.error(f"Error generating audio: {e}")