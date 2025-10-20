poetry run python src/ai_meeting_transcriber/stt_only.py

gsutil cp output.webm gs://my-meeting-stt-bucket/
