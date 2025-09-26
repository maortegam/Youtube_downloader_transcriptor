# import os
# import sys
# import glob
# import yt_dlp
# import tkinter as tk
# from tkinter import messagebox
# import traceback
# import whisper

# try:
#     print("🔄 Initializing application...")

#     # Determine the script's directory robustly
#     script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
#     downloads_dir = os.path.join(script_dir, 'downloads')
#     print(f"📁 Downloads directory: {downloads_dir}")

#     # Create downloads folder if it doesn't exist
#     os.makedirs(downloads_dir, exist_ok=True)
#     print("✅ Downloads folder checked/created.")

#     # yt-dlp options
#     ydl_opts = {
#         'format': 'bestaudio/best',
#         'outtmpl': os.path.join(downloads_dir, '%(title)s.%(ext)s'),
#         'postprocessors': [{
#             'key': 'FFmpegExtractAudio',
#             'preferredcodec': 'mp3',
#             'preferredquality': '192',
#         }],
#         'socket_timeout': 30,
#         'retries': 10,
#         'noprogress': False,
#     }

#     def file_already_downloaded(title):
#         pattern = os.path.join(downloads_dir, f"{title}.*")
#         return bool(glob.glob(pattern))

#     def download_videos(urls):
#         print("📥 Starting download process...")
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             for url in urls:
#                 try:
#                     info_dict = ydl.extract_info(url, download=False)
#                     title = info_dict.get('title', None)
#                     if title and file_already_downloaded(title):
#                         print(f"⏩ Skipping '{title}' (already downloaded)")
#                     else:
#                         print(f"⬇️ Downloading: {title}")
#                         ydl.download([url])
#                 except Exception as e:
#                     print(f"❌ Error downloading {url}: {e}")

#     def on_download():
#         print("🔘 Download button clicked.")
#         links_text = text_box.get("1.0", tk.END).strip()
#         urls = [line.strip() for line in links_text.splitlines() if line.strip()]
        
#         if not urls:
#             print("⚠️ No links provided.")
#             messagebox.showwarning("Warning", "No links provided!")
#             return
        
#         download_videos(urls)
#         messagebox.showinfo("Done", "✅ All downloads completed!")

#     def transcribe_audios():
#         model = whisper.load_model("base")
#         for file in glob.glob(os.path.join(downloads_dir, "*.mp3")):
#             txt_path = file + ".txt"
#             if os.path.exists(txt_path):
#                 print(f"⏩ Skipping already transcribed: {txt_path}")
#                 continue

#             print(f"📄 Transcribing audio file: {file}")
#             result = model.transcribe(file, fp16=False)
#             with open(file +".txt", "w", encoding="utf-8") as f:
#                 f.write(result["text"])
#             print("✅ Transcription saved to " + file + ".txt")


#     print("🪟 Initializing GUI...")
#     root = tk.Tk()
#     root.title("YouTube MP3 Downloader")

#     label = tk.Label(root, text="Paste YouTube links (one per line):")
#     label.pack(pady=10)

#     text_box = tk.Text(root, height=15, width=60)
#     text_box.pack()

#     download_button = tk.Button(root, text="Download MP3s", command=on_download)
#     download_button.pack(pady=20)

#     transcribe_button = tk.Button(root, text="Transcribe MP3s", command=transcribe_audios)
#     transcribe_button.pack(pady=10)


#     print("🚀 Launching GUI loop...")
#     root.mainloop()

# except Exception as e:
#     print("💥 An exception occurred:")
#     traceback.print_exc()

import os
import sys
import glob
import yt_dlp
import tkinter as tk
from tkinter import messagebox
import traceback
import whisper

try:
    print("🔄 Initializing application...")

    # Determine the script's directory robustly
    script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    downloads_dir = os.path.join(script_dir, 'downloads')
    print(f"📁 Downloads directory: {downloads_dir}")

    # Create downloads folder if it doesn't exist
    os.makedirs(downloads_dir, exist_ok=True)
    print("✅ Downloads folder checked/created.")

    # yt-dlp options for audio
    ydl_opts_audio = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(downloads_dir, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'socket_timeout': 30,
        'retries': 10,
        'noprogress': False,
    }

    # yt-dlp options for video
    ydl_opts_video = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(downloads_dir, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',  # Ensure the output is MP4
        'socket_timeout': 30,
        'retries': 10,
        'noprogress': False,
    }

    def file_already_downloaded(title, ext='mp3'):
        pattern = os.path.join(downloads_dir, f"{title}.{ext}")
        return bool(glob.glob(pattern))

    def download_videos(urls, is_video=False):
        print("📥 Starting download process...")
        ydl_opts = ydl_opts_video if is_video else ydl_opts_audio
        file_ext = 'mp4' if is_video else 'mp3'
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            for url in urls:
                try:
                    info_dict = ydl.extract_info(url, download=False)
                    title = info_dict.get('title', None)
                    if title and file_already_downloaded(title, file_ext):
                        print(f"⏩ Skipping '{title}' (already downloaded as {file_ext})")
                    else:
                        print(f"⬇️ Downloading: {title} as {file_ext}")
                        ydl.download([url])
                except Exception as e:
                    print(f"❌ Error downloading {url}: {e}")

    def on_download_audio():
        print("🔘 Download audio button clicked.")
        links_text = text_box.get("1.0", tk.END).strip()
        urls = [line.strip() for line in links_text.splitlines() if line.strip()]
        
        if not urls:
            print("⚠️ No links provided.")
            messagebox.showwarning("Warning", "No links provided!")
            return
        
        download_videos(urls, is_video=False)
        messagebox.showinfo("Done", "✅ All audio downloads completed!")

    def on_download_video():
        print("🔘 Download video button clicked.")
        links_text = text_box.get("1.0", tk.END).strip()
        urls = [line.strip() for line in links_text.splitlines() if line.strip()]
        
        if not urls:
            print("⚠️ No links provided.")
            messagebox.showwarning("Warning", "No links provided!")
            return
        
        download_videos(urls, is_video=True)
        messagebox.showinfo("Done", "✅ All video downloads completed!")

    def transcribe_audios():
        model = whisper.load_model("base")
        for file in glob.glob(os.path.join(downloads_dir, "*.mp3")):
            txt_path = file + ".txt"
            if os.path.exists(txt_path):
                print(f"⏩ Skipping already transcribed: {txt_path}")
                continue

            print(f"📄 Transcribing audio file: {file}")
            result = model.transcribe(file, fp16=False)
            with open(file + ".txt", "w", encoding="utf-8") as f:
                f.write(result["text"])
            print("✅ Transcription saved to " + file + ".txt")

    print("🪟 Initializing GUI...")
    root = tk.Tk()
    root.title("YouTube Downloader")

    label = tk.Label(root, text="Paste YouTube links (one per line):")
    label.pack(pady=10)

    text_box = tk.Text(root, height=15, width=60)
    text_box.pack()

    download_audio_button = tk.Button(root, text="Download MP3s", command=on_download_audio)
    download_audio_button.pack(pady=10)

    download_video_button = tk.Button(root, text="Download Videos (MP4)", command=on_download_video)
    download_video_button.pack(pady=10)

    transcribe_button = tk.Button(root, text="Transcribe MP3s", command=transcribe_audios)
    transcribe_button.pack(pady=10)

    print("🚀 Launching GUI loop...")
    root.mainloop()

except Exception as e:
    print("💥 An exception occurred:")
    traceback.print_exc()