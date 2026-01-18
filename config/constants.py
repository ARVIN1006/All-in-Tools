"""
Application Constants and Configuration
"""

# App Info
APP_NAME = "All-in Tools"
APP_VERSION = "v3.0"
APP_ICON = "🚀"

# Window Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Colors
COLORS = {
    "primary_bg": "#0a0a0a",
    "secondary_bg": "#0f0f0f",
    "card_bg": "#1a1a1a",
    "sidebar_bg": "#141414",
    "border": "#2a2a2a",
    "active_nav": "#1e3a5f",
    "primary_blue": "#4a9eff",
    "success_green": "#00c853",
    "warning_orange": "#ff9800",
    "error_red": "#f44336",
    "purple": "#9c27b0",
    "cyan": "#00bcd4",
}

# Image Formats
IMAGE_FORMATS = {
    "raster": [
        ("PNG", "PNG - Lossless compression"),
        ("JPG", "JPG/JPEG - Web standard"),
        ("WEBP", "WebP - Modern web"),
        ("AVIF", "AVIF - Next-gen"),
        ("GIF", "GIF - Animation"),
        ("HEIC", "HEIC/HEIF - Apple"),
        ("TIFF", "TIFF - High quality"),
        ("BMP", "BMP - Bitmap"),
        ("ICO", "ICO - Icon"),
        ("PSD", "PSD - Photoshop"),
        ("TGA", "TGA - Targa"),
        ("DDS", "DDS - DirectDraw"),
    ],
    "vector": [
        ("SVG", "SVG - Vector"),
        ("PDF", "PDF - Document"),
        ("EPS", "EPS - PostScript"),
    ],
    "raw": [
        ("DNG", "DNG - Adobe RAW"),
        ("CR2", "CR2 - Canon RAW"),
        ("NEF", "NEF - Nikon RAW"),
        ("ARW", "ARW - Sony RAW"),
        ("ORF", "ORF - Olympus RAW"),
    ],
    "professional": [
        ("EXR", "EXR - OpenEXR HDR"),
        ("HDR", "HDR - Radiance"),
        ("PBM", "PBM - Portable Bitmap"),
        ("PGM", "PGM - Portable Graymap"),
        ("PPM", "PPM - Portable Pixmap"),
    ]
}

# Unit Converter
UNIT_CATEGORIES = {
    "length": {
        "icon": "📏",
        "label": "Panjang",
        "units": [
            ("m", "Meter"),
            ("cm", "Centimeter"),
            ("km", "Kilometer"),
            ("ft", "Feet"),
            ("in", "Inch")
        ]
    },
    "weight": {
        "icon": "⚖️",
        "label": "Berat",
        "units": [
            ("kg", "Kilogram"),
            ("g", "Gram"),
            ("lb", "Pound"),
            ("oz", "Ounce")
        ]
    },
    "temperature": {
        "icon": "🌡️",
        "label": "Suhu",
        "units": [
            ("c", "Celsius"),
            ("f", "Fahrenheit"),
            ("k", "Kelvin")
        ]
    }
}

# FFmpeg Presets
FFMPEG_PRESETS = {
    "mp4_hd": {
        "name": "MP4 HD (1080p)",
        "ext": "mp4",
        "params": ["-c:v", "libx264", "-preset", "medium", "-crf", "23", "-vf", "scale=-2:1080"]
    },
    "mp4_sd": {
        "name": "MP4 SD (480p)",
        "ext": "mp4",
        "params": ["-c:v", "libx264", "-preset", "fast", "-crf", "28", "-vf", "scale=-2:480"]
    },
    "webm": {
        "name": "WebM (Web)",
        "ext": "webm",
        "params": ["-c:v", "libvpx-vp9", "-crf", "30", "-b:v", "0"]
    },
    "gif": {
        "name": "GIF Animation",
        "ext": "gif",
        "params": ["-vf", "fps=10,scale=480:-1:flags=lanczos"]
    },
    "mp3": {
        "name": "MP3 Audio",
        "ext": "mp3",
        "params": ["-vn", "-ar", "44100", "-ac", "2", "-b:a", "192k"]
    },
    "wav": {
        "name": "WAV Audio",
        "ext": "wav",
        "params": ["-vn", "-ar", "44100", "-ac", "2"]
    },
}

# PDF Quality Settings
PDF_QUALITY = {
    "high": "High Quality",
    "medium": "Medium (recommended)",
    "low": "Low Quality (max compression)"
}

# Processing Settings
MAX_WORKERS = 4  # Default max workers for parallel processing
