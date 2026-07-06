import os
import sys
import tkinter as tk
from PIL import Image, ImageTk


class HydrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hydration Assistant")
        self.root.attributes("-topmost", True)

        # Load and validate the GIF, with a clear error if it's bad
        self.frames = self.load_gif_frames("character.gif")

        self.label = tk.Label(root, image=self.frames[0])
        self.label.pack()

        self.msg = tk.Label(root, text="Time to drink water!", font=("Arial", 14))
        self.msg.pack()

        # Buttons
        self.btn_yes = tk.Button(root, text="Yes, I drank!", command=self.reset_timer)
        self.btn_yes.pack()
        self.btn_snooze = tk.Button(root, text="Snooze (5m)", command=self.snooze)
        self.btn_snooze.pack()

        self.interval = 30 * 60 * 1000  # 30 minutes in milliseconds
        self.root.after(self.interval, self.show_popup)

        # Start the animation loop
        self.current_frame = 0
        self.animate()

    def load_gif_frames(self, path):
        if not os.path.exists(path):
            print(f"ERROR: '{path}' not found in {os.getcwd()}")
            sys.exit(1)

        try:
            pil_image = Image.open(path)
        except Exception as e:
            print(f"ERROR: '{path}' is not a valid image file ({e}).")
            print("Fix: re-convert your source video with ffmpeg, e.g.:")
            print('  ffmpeg -i Digen_video_1783347316239.mp4 -vf "fps=15,scale=320:-1:flags=lanczos" -y character.gif')
            sys.exit(1)

        frames = []
        try:
            while True:
                frames.append(ImageTk.PhotoImage(pil_image.copy().convert("RGBA")))
                pil_image.seek(pil_image.tell() + 1)
        except EOFError:
            pass

        if not frames:
            print(f"ERROR: '{path}' has no readable frames.")
            sys.exit(1)

        print(f"Loaded {len(frames)} frame(s) from '{path}'.")
        return frames

    def animate(self):
        self.label.configure(image=self.frames[self.current_frame])
        self.current_frame = (self.current_frame + 1) % len(self.frames)
        self.root.after(100, self.animate)  # 100ms per frame; adjust to match your GIF's fps

    def show_popup(self):
        self.root.deiconify()

    def reset_timer(self):
        self.root.withdraw()
        self.root.after(self.interval, self.show_popup)

    def snooze(self):
        self.root.withdraw()
        self.root.after(5 * 60 * 1000, self.show_popup)


if __name__ == "__main__":
    root = tk.Tk()
    app = HydrationApp(root)
    root.mainloop()