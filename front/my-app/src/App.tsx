import { useState, useRef } from "react";
import axios from "axios";

const App = () => {
  const [recording, setRecording] = useState(false);
  const [audioUrl, setAudioUrl] = useState("");
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const chunks = useRef<Blob[]>([]);

  const startRecording = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const mediaRecorder = new MediaRecorder(stream);
    mediaRecorderRef.current = mediaRecorder;

    mediaRecorder.ondataavailable = (e) => chunks.current.push(e.data);
    mediaRecorder.onstop = async () => {
      const blob = new Blob(chunks.current, { type: "audio/webm" });
      const file = new File([blob], "meeting.webm", { type: "audio/webm" });
      chunks.current = [];

      setAudioUrl(URL.createObjectURL(blob));

      // 업로드
      const formData = new FormData();
      formData.append("file", file);

      const res = await axios.post("http://localhost:8000/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      console.log("서버 응답:", res.data);
    };

    mediaRecorder.start();
    setRecording(true);
  };

  const stopRecording = () => {
    mediaRecorderRef.current?.stop();
    setRecording(false);
  };

  return (
    <div className="p-4">
      <h2>🎙 AI 회의록 프로토타입</h2>
      <button onClick={recording ? stopRecording : startRecording}>
        {recording ? "⏹ 녹음 중지" : "🎤 녹음 시작"}
      </button>

      {audioUrl && <audio controls src={audioUrl}></audio>}
    </div>
  );
};

export default App;
