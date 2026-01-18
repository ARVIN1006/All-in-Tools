import subprocess
import os

class MediaProcessor:
    @staticmethod
    def _run_ffmpeg(args):
        try:
            cmd = ["ffmpeg"] + args
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                return True, "Operation successful."
            else:
                return False, f"FFmpeg Error: {result.stderr}"
        except FileNotFoundError:
            return False, "FFmpeg not found. Please install FFmpeg."
        except Exception as e:
            return False, str(e)

    @staticmethod
    def convert_video(input_path, output_path):
        return MediaProcessor._run_ffmpeg(["-i", input_path, "-y", output_path])

    @staticmethod
    def extract_audio(input_path, output_path):
        return MediaProcessor._run_ffmpeg(["-i", input_path, "-vn", "-ab", "192k", "-y", output_path])

    @staticmethod
    def create_gif(input_path, output_path):
        return MediaProcessor._run_ffmpeg(["-i", input_path, "-t", "5", "-vf", "fps=10,scale=320:-1:flags=lanczos", "-y", output_path])

    @staticmethod
    def compress_video(input_path, output_path, crf=28):
        return MediaProcessor._run_ffmpeg(["-i", input_path, "-vcodec", "libx264", "-crf", str(crf), "-y", output_path])
