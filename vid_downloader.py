import customtkinter as ctk
import yt_dlp
import threading
import os
from tkinter import filedialog

# --- Configuration ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class VideoDownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Universal Video Downloader")
        self.geometry("600x400")
        self.grid_columnconfigure(0, weight=1)

        # 1. Header
        self.header = ctk.CTkLabel(self, text="Download Video (YT, Insta, FB)", font=("Roboto Medium", 20))
        self.header.grid(row=0, column=0, padx=20, pady=(30, 10))

        # 2. URL Input
        self.url_entry = ctk.CTkEntry(self, placeholder_text="Paste Video URL Here...", width=400, height=40)
        self.url_entry.grid(row=1, column=0, padx=20, pady=10)

        # 3. Download Button
        self.download_btn = ctk.CTkButton(self, text="Download Now", command=self.start_download_thread, height=40, font=("Roboto", 14))
        self.download_btn.grid(row=2, column=0, padx=20, pady=20)

        # 4. Status Label
        self.status_label = ctk.CTkLabel(self, text="Ready", text_color="gray")
        self.status_label.grid(row=3, column=0, padx=20, pady=10)

        # 5. Folder Info
        self.folder_label = ctk.CTkLabel(self, text=f"Save Location: {os.getcwd()}", font=("Arial", 10), text_color="gray")
        self.folder_label.grid(row=4, column=0, pady=20)

    def start_download_thread(self):
        # We run the download in a background thread so the GUI doesn't freeze
        url = self.url_entry.get()
        if not url:
            self.status_label.configure(text="Please enter a URL first!", text_color="red")
            return

        self.download_btn.configure(state="disabled", text="Downloading...")
        self.status_label.configure(text="Fetching video info...", text_color="#3b8ed0") # Blue
        
        # Start the thread
        thread = threading.Thread(target=self.download_video, args=(url,))
        thread.start()

    def download_video(self, url):
        try:
            # Options for yt-dlp
            ydl_opts = {
                'format': 'best',  # Download best quality available as a single file
                'outtmpl': '%(title)s.%(ext)s', # Name file after video title
                'noplaylist': True, # Download single video, not playlist
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            # Update UI on success
            self.status_label.configure(text="Download Complete!", text_color="#4ade80") # Green
            
        except Exception as e:
            self.status_label.configure(text="Error occurred (Check URL)", text_color="red")
            print(e)
            
        finally:
            # Re-enable button
            self.download_btn.configure(state="normal", text="Download Now")

if __name__ == "__main__":
    app = VideoDownloaderApp()
    app.mainloop()