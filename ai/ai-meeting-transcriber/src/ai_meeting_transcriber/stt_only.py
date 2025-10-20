from google.cloud import speech
import os
import time
from datetime import timedelta

def transcribe_audio_gcs(gcs_uri: str, language="ko-KR"):
    print(f"🎙️ Google STT 변환 시작 (GCS): {gcs_uri}")
    start_time = time.time()  # ⏱️ 시작 시간 기록

    client = speech.SpeechClient()

    audio = speech.RecognitionAudio(uri=gcs_uri)
    config = speech.RecognitionConfig(
        # encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        encoding=speech.RecognitionConfig.AudioEncoding.OGG_OPUS,
        sample_rate_hertz=None,
        language_code=language,
        enable_automatic_punctuation=True,
        use_enhanced=True,
        model="latest_long",
        audio_channel_count=1,
        enable_word_time_offsets=True,
    )

    print("🕒 long_running_recognize 실행 중 (GCS)...")
    operation = client.long_running_recognize(config=config, audio=audio)

    # 진행 로그 출력 (폴링 대기)
    while not operation.done():
        print("⏳ 인식 중... 잠시만 기다려주세요...")
        time.sleep(10)  # 10초 간격으로 대기 상태 출력

    response = operation.result(timeout=3600)

    end_time = time.time()  # ⏱️ 종료 시간 기록
    elapsed = timedelta(seconds=(end_time - start_time))

    # 결과 합치기
    transcript = " ".join([r.alternatives[0].transcript for r in response.results])

    print("\n📝 인식된 텍스트:\n", transcript.strip())
    print(f"\n⏱️ 총 처리 시간: {elapsed} (약 {elapsed.seconds // 60}분 {elapsed.seconds % 60}초)\n")
    return transcript


if __name__ == "__main__":
    GOOGLE_KEY = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not GOOGLE_KEY:
        raise EnvironmentError("❌ GOOGLE_APPLICATION_CREDENTIALS 환경 변수가 설정되지 않았습니다!")

    gcs_uri = "gs://my-meeting-stt-bucket/output.webm"
    transcribe_audio_gcs(gcs_uri)
