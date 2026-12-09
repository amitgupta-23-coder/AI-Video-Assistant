

# from utils.audio_processor import process_input
# from core.transcriber import transcribe_all

# source = "https://www.youtube.com/watch?v=Lg-meK5IU8Q"

# chunks = process_input(source)
# print(transcribe_all(chunks))










from dotenv import load_dotenv
load_dotenv()
from utils.audio_processor import process_input
from core.transcriber import transcrib_all
import os

print("KEY LOADED:" , os.getenv("SARVAM_API_KEY"))
print("CWD:", os.getcwd())


source = "https://www.youtube.com/watch?v=YgzO_dS7AtY"
language = "hinglish"

chunks = process_input(source)
transcript = transcrib_all(chunks, language=language)

print("\n == TRANSCRIPT ===\n")
print(transcript)