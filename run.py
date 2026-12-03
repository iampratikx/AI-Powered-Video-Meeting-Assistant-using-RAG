from utils.audio_processor import process_input
from core.transcriber import transcriber_all

source = "https://youtu.be/aFssZKYEB2Q"

chunks = process_input(source)

print(transcriber_all(chunks))