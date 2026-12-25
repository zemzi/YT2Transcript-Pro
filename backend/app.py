
import re
from flask import Flask, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi

app = Flask(__name__)

def extract_video_id(url):
    url = url.strip()

    pattern = (
        r'(?:youtube\.com/watch\?v=|youtu\.be/|'
        r'youtube\.com/embed/|youtube\.com/shorts/)'
        r'([a-zA-Z0-9_-]{11})'
    )

    match = re.search(pattern, url)

    if match:
        return match.group(1)

    if re.fullmatch(r'[a-zA-Z0-9_-]{11}', url):
        return url

    return None


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "app": "YT2Transcript-Pro",
        "status": "online",
        "message": "Backend is running"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "backend": "ready"
    })


@app.route("/transcript", methods=["POST"])
def get_transcript():

    data = request.get_json(silent=True) or {}

    video_url = data.get("url", "")

    if not video_url:
        video_url = data.get("video_url", "")

    video_id = extract_video_id(video_url)

    if not video_id:
        return jsonify({
            "success": False,
            "error": "Invalid YouTube video URL"
        }), 400

    try:
        youtube = YouTubeTranscriptApi()

        transcript = youtube.fetch(
            video_id,
            languages=["hi", "en"]
        )

        segments = transcript.to_raw_data()

        full_text = "\n".join(
            item["text"] for item in segments
        )

        return jsonify({
            "success": True,
            "video_id": video_id,
            "language": transcript.language,
            "language_code": transcript.language_code,
            "transcript": full_text,
            "segments": segments,
            "total_segments": len(segments)
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 502


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=7860
    )
