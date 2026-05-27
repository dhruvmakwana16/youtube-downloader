from flask import Flask, request, jsonify
from flask_cors import CORS
from downloader import download_video

app = Flask(__name__)
CORS(app)

@app.route('/download', methods=['POST'])
def download():

    data = request.json
    url = data.get("url")

    if not url:
        return jsonify({
            "success": False,
            "message": "❌ URL is required"
        })

    try:
        message = download_video(url)

        return jsonify({
            "success": True,
            "message": message
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)