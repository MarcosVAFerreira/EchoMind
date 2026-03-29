
import os

def test_env_file_exists():
    assert os.path.exists('.env') or os.path.exists('.env.example')


def test_utils_imports():
    from utils.speech_to_text import transcribe_audio
    from utils.chatgpt import get_chat_response
    from utils.text_to_speech import text_to_speech


def test_text_to_speech():
    from utils.text_to_speech import text_to_speech
    file = text_to_speech("test")
    assert file.endswith(".mp3")
