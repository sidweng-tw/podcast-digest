"""一次性：把單一集英文 podcast 轉成帶時間碼的逐字稿（不寄信、不動 seen.json）。"""
import sys
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, info = model.transcribe(src, language="en", vad_filter=True,
                              condition_on_previous_text=False)
with open(out, "w", encoding="utf-8") as f:
    f.write(f"# duration {info.duration:.1f}s\n")
    for s in segs:
        m, sec = divmod(int(s.start), 60)
        f.write(f"[{m:02d}:{sec:02d}] {s.text.strip()}\n")
