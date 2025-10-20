from openai import OpenAI
import time
from datetime import timedelta

def transcribe_with_whisper(file_path: str, model="gpt-4o-mini-transcribe"):
    client = OpenAI()
    print(f"🎙️ Whisper 음성 인식 시작: {file_path}")
    start = time.time()

    with open(file_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=model,
            file=audio_file,
            language="ko"  # 한국어 명시
        )

    end = time.time()
    elapsed = timedelta(seconds=end - start)

    print("\n📝 인식된 텍스트:\n")
    print(transcription.text.strip())
    print(f"\n⏱️ 처리 시간: {elapsed} (약 {elapsed.seconds // 60}분 {elapsed.seconds % 60}초)\n")

    return transcription.text.strip()


if __name__ == "__main__":
    file_path = "output.webm"  # 또는 output.wav
    transcribe_with_whisper(file_path)
