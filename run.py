from dotenv import load_dotenv
load_dotenv()
from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.summarizer import generate_title, summarize
import os

print("KEY LOADED:",os.getenv("SARVAM_API_KEY"))
print("CWD:",os.getcwd())

source = "https://youtu.be/xYUx6bsBXg8"
language = "english"                    # "english" - Whisper, "hinglish" - Sarvam

chunks = process_input(source)

transcript = transcribe_all(chunks, language= language)
print("\n" + "=" * 60)
print("TRANSCRIPT")
print("=" * 60)
print(transcript[:500] + "..." if len(transcript) > 500 else transcript)

title = generate_title(transcript)
summary = summarize(transcript)

print("\n" + "=" * 60)
print(f"Title: {title}")
print("=" * 60)

print("\n Summary ")
print("-" * 60)
print(summary)


