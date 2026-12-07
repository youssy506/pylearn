"""Fetch YouTube captions for every video in content/playlist_raw.txt.

Usage:  python tools/fetch_transcripts.py
Needs:  pip install youtube-transcript-api
Writes: content/transcripts/NNN_<videoid>.txt  (plain text with [mm:ss] stamps)
        content/transcripts/_status.json        (which videos succeeded/failed)
Existing transcript files are skipped, so the script can be re-run after a failure.
"""
import json, pathlib, sys, time
from youtube_transcript_api import YouTubeTranscriptApi

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "content" / "playlist_raw.txt"
OUT = ROOT / "content" / "transcripts"
OUT.mkdir(parents=True, exist_ok=True)

def main():
    api = YouTubeTranscriptApi()
    status = {}
    status_file = OUT / "_status.json"
    if status_file.exists():
        status = json.loads(status_file.read_text(encoding="utf-8"))
    for line in RAW.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        idx, vid, dur, title = line.split("|", 3)
        n = int(idx)
        path = OUT / f"{n:03d}_{vid}.txt"
        if path.exists():
            status[vid] = "ok"
            continue
        try:
            fetched = api.fetch(vid, languages=["en", "en-US", "en-GB"])
            lines = []
            for s in fetched:
                m, sec = divmod(int(s.start), 60)
                lines.append(f"[{m:02d}:{sec:02d}] {s.text.replace(chr(10), ' ')}")
            path.write_text(f"# {n:03d} {title.strip()} (https://youtu.be/{vid})\n" + "\n".join(lines), encoding="utf-8")
            status[vid] = "ok"
            print(f"{n:03d} ok ({len(lines)} segments)")
        except Exception as e:  # keep going; record the failure honestly
            status[vid] = f"failed: {type(e).__name__}: {str(e)[:200]}"
            print(f"{n:03d} FAILED {type(e).__name__}", file=sys.stderr)
            if "Blocked" in type(e).__name__ or "429" in str(e):
                print("YouTube is rate-limiting this IP; stopping. Re-run later.", file=sys.stderr)
                break
        time.sleep(4.0)
    status_file.write_text(json.dumps(status, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
