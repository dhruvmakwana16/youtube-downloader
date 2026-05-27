# import yt_dlp

# # Ask user for YouTube URL
# video_url = input("Enter YouTube Video URL: ")

# # Download settings
# ydl_opts = {
#     'format': 'bestvideo+bestaudio/best',
#     'outtmpl': '%(title)s.%(ext)s',
#     'merge_output_format': 'mp4',
# }

# try:
#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         print("Downloading...")
#         ydl.download([video_url])
#         print("✅ Download Completed!")

# except Exception as e:
#     print("❌ Error:", e)


import yt_dlp
import os

def download_video(url):

    download_path = os.path.join(
        os.path.expanduser("~"),
        "Downloads"
    )

    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return "✅ Download Completed!"