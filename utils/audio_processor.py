import yt_dlp
from pydub import AudioSegment
import os

DOWNLOAD_DIR = "D:/VideoAgent/downloads"
os.makedirs(DOWNLOAD_DIR,exist_ok=True)


# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")
# os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url :str)->str:
    output_path = os.path.join(DOWNLOAD_DIR , "%(title)s.%(ext)s")
    ydl_opts = {
        "format":"bestaudio/best",
        "outtmpl":output_path,
        "postprocessors":[
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec":"wav",
                "preferredquality":"192",
            }
        ],
        "quiet":True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = os.path.splitext(ydl.prepare_filename(info))[0] + ".wav"

        # if not filename or not os.path.exists(filename):
        #     raise FileNotFoundError(f"Downloaded WAV file not found: {filename}")

    return filename
# data = download_youtube_audio("https://www.youtube.com/watch?v=Lg-meK5IU8Q")


def convert_to_wav(input_path: str) ->str:
    """convert any audio/video file to WAV format using pydub"""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000)
    audio.export(output_path , format="wav")
    return output_path

# print(convert_to_wav(data))
#  data_final = convert_to_wav(data)

def chunk_audio(wav_path:str , chunk_minutes:int =10)->list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60*1000

    chunks = []

    for i , start in enumerate(range(0 , len(audio) , chunk_ms)):
        chunk = audio[start : start + chunk_ms]
        chunk_path = f"{wav_path}_chunk{i}.wav"
        chunk.export(chunk_path, format = "wav")

        chunks.append(chunk_path)

    return chunks

# print(chunk_audio(data_final))



def process_input(source:str)->str:
    if source.startswith("http://") or source.startswith("https://"):
        print("detected youtube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)

    # # chat gpt suggestion
    # if source.startswith("http://") or source.startswith("https://"):
    #     print("Detected YouTube URL. Downloading audio...")
    #     downloaded_path = download_youtube_audio(source)
    #     wav_path = convert_to_wav(downloaded_path)


    else:
        print("detected local file. converting to Wav....")
        wav_path = convert_to_wav(source)

    print("chunking audio....")
    chunks = chunk_audio(wav_path)
    print(f"audio ready -- {len(chunks)} chunk(s) created.")
    return chunks