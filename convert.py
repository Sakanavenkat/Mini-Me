from PIL import Image
# Fix compatibility: newer Pillow removed ANTIALIAS, moviepy 1.0.3 still expects it
if not hasattr(Image, "ANTIALIAS"):
    Image.ANTIALIAS = Image.LANCZOS

from moviepy.editor import VideoFileClip

clip = VideoFileClip(r"C:\Users\DELL\Downloads\Digen_video_1783347316239.mp4")
clip = clip.resize(width=320)
clip.write_gif("character.gif", fps=15)