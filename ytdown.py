
import subprocess
import os

os.makedirs("Downloads", exist_ok=True)

print("=== YouTube Video Downloader ===")
url = input("Enter YouTube video URL: ").strip()

if not url:
    print("No URL entered!")
    exit()

command = [
    "yt-dlp",
    "--no-playlist",
    "-f", "bv*+ba/b",
    "--merge-output-format", "mp4",
    "-o", "Downloads/%(title).150B.%(ext)s",
    url
]

print("\nDownloading video with audio...\n")

try:
    subprocess.run(command, check=True)
    print("\nDownload completed! Check the Downloads folder.")
except subprocess.CalledProcessError:
    print("\nDownload failed. Check the URL or try again.")
