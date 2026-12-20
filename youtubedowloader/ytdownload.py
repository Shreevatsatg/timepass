import yt_dlp

ydl_opts = {
    'format': 'bestvideo+bestaudio/best',
    'merge_output_format': 'mp4',
    'outtmpl': '%(title)s.%(ext)s',
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download(['https://youtube.com/shorts/ZJLIAJU61p8?si=NwJQ4tjxqwzqdOkY'])

print("Download complete.")
