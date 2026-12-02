
import os
import requests
import yt_dlp

folder = r"D:\CollegeShits\Programming\Downloaded_Videos"
temp_folder = os.path.join(folder, "Temp")

os.makedirs(folder, exist_ok=True)
os.makedirs(temp_folder, exist_ok=True)

url = "https://xtreamwatch.top/xh11cb2ezzxn"
filename = "first2"

options = {
    "format": "bv*[height<=1080]+ba/b[height<=1080]",
    "merge_output_format": "mp4",
    "paths": {
        "home": folder,
        "temp": temp_folder
    },
    "outtmpl": filename + ".%(ext)s",
    "noplaylist": True,
    "js_runtimes": {"deno": {}}
}

def download_direct():
    with requests.get(url, stream=True, timeout=30) as response:
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        if not content_type.startswith("video/"):
            raise Exception("No direct video file detected.")

        extension = content_type.split(";")[0].split("/")[-1]
        filepath = os.path.join(folder, filename + "." + extension)

        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024 * 1024):
                if chunk:
                    file.write(chunk)

if not url.startswith(("https://", "http://")):
    print("Invalid URL.")

else:
    try:
        with yt_dlp.YoutubeDL(options) as downloader:
            downloader.download([url])

        print("Download successful!")

    except Exception:
        print("Trying alternative download method...")

        try:
            download_direct()
            print("Download successful!")

        except Exception as error:
            print("Download failed:", error)

    print("Download folder:", folder)