import flet as ft
import os
import subprocess
import threading
from components.ui_helpers import UIHelpers
from config.constants import FFMPEG_PRESETS, COLORS

def video_audio_view(page: ft.Page):
    input_file = None
    is_processing = False
    
    # Helpers
    update = UIHelpers.get_update_method(page)

    # UI Components
    status_text = ft.Text("Siap", color="grey400", size=12)
    progress_bar = ft.ProgressBar(width=400, visible=False)
    file_info = ft.Text("Belum ada file dipilih", size=12, italic=True)
    
    # Preset selection
    preset_dropdown = ft.Dropdown(
        label="Pilih Preset",
        width=300,
        options=[
            ft.dropdown.Option(k, v["name"]) 
            for k, v in FFMPEG_PRESETS.items()
        ],
        value="mp4_hd"
    )

    async def pick_file(e):
        picker = ft.FilePicker()
        files = await picker.pick_files()
        if files:
            nonlocal input_file
            input_file = files[0]
            size_mb = os.path.getsize(input_file.path) / 1024 / 1024
            file_info.value = f"📁 {input_file.name} ({size_mb:.2f} MB)"
            status_text.value = "✓ File dipilih"
        await update()

    async def convert_click(e):
        if not input_file:
            status_text.value = "⚠ Pilih file dulu!"
            await update()
            return
        
        picker = ft.FilePicker()
        preset = FFMPEG_PRESETS.get(preset_dropdown.value)
        ext = preset["ext"]
        
        out = await picker.save_file(file_name=f"output.{ext}", allowed_extensions=[ext])
        
        if out:
            nonlocal is_processing
            is_processing = True
            progress_bar.visible = True
            await update()
            
            def task():
                try:
                    cmd = ["ffmpeg", "-i", input_file.path] + preset["params"] + ["-y", out]
                    # Run FFmpeg
                    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)
                    
                    if result.returncode == 0:
                        status_text.value = "✓ Konversi berhasil!"
                    else:
                        status_text.value = "✗ Error saat konversi (cek codec)"
                
                except Exception as ex:
                    status_text.value = f"✗ Error: {str(ex)}"
                
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()

    quick_convert_content = ft.Column([
        UIHelpers.section_header("⚡ Quick Convert", "Konversi media dengan preset siap pakai"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih File Media", pick_file),
        ft.Container(height=10),
        ft.Container(content=file_info, bgcolor=COLORS["card_bg"], padding=10, border_radius=8),
        ft.Container(height=10),
        preset_dropdown,
        ft.Container(height=15),
        UIHelpers.btn("🔄 Convert Sekarang", convert_click, "green"),
        ft.Container(height=20),
        ft.Container(
            content=ft.Column([
                ft.Text("📋 Info Preset:", size=12, weight="bold"),
                ft.Text("• MP4 HD - Best quality (1080p)", size=11, color="grey"),
                ft.Text("• MP4 SD - Mobile friendly (480p)", size=11, color="grey"),
                ft.Text("• WebM - Optimized for Web", size=11, color="grey"),
                ft.Text("• GIF - Create animations", size=11, color="grey"),
                ft.Text("• MP3/WAV - Extract audio", size=11, color="grey"),
            ]),
            bgcolor=COLORS["card_bg"],
            padding=15,
            border_radius=10,
        ),
    ], spacing=5)

    # Custom settings
    custom_width = ft.TextField(label="Width", width=100, value="1920")
    custom_height = ft.TextField(label="Height", width=100, value="1080")
    custom_bitrate = ft.TextField(label="Bitrate", width=120, value="2M")
    
    async def custom_convert(e):
        if not input_file:
            status_text.value = "⚠ Pilih file dulu!"
            await update()
            return
        
        picker = ft.FilePicker()
        out = await picker.save_file(file_name="output.mp4", allowed_extensions=["mp4"])
        
        if out:
            progress_bar.visible = True
            await update()
            
            def task():
                try:
                    cmd = [
                        "ffmpeg", "-i", input_file.path,
                        "-vf", f"scale={custom_width.value}:{custom_height.value}",
                        "-b:v", custom_bitrate.value,
                        "-y", out
                    ]
                    
                    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)
                    
                    if result.returncode == 0:
                        status_text.value = "✓ Custom conversion berhasil!"
                    else:
                        status_text.value = "✗ Error saat convert"
                
                except Exception as ex:
                    status_text.value = f"✗ Error: {str(ex)}"
                
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()

    custom_convert_content = ft.Column([
        UIHelpers.section_header("🛠️ Custom Settings", "Atur resolusi dan bitrate sendiri"),
        ft.Container(height=15),
        ft.Row([custom_width, custom_height, custom_bitrate], spacing=10),
        ft.Container(height=10),
        UIHelpers.btn("🛠️ Convert Custom", custom_convert, "orange"),
    ], spacing=5)

    # Main Area
    return ft.Container(
        expand=True,
        padding=25,
        content=ft.Column([
            UIHelpers.section_header("🎬 Media Center", "Video & Audio Tools (FFmpeg)"),
            ft.Container(height=20),
            
            ft.Tabs(
                selected_index=0,
                animation_duration=300,
                tabs=[
                    ft.Tab(
                        text="Quick Convert",
                        icon="flash_on",
                        content=ft.Container(
                            content=quick_convert_content,
                            padding=20
                        )
                    ),
                    ft.Tab(
                        text="Custom",
                        icon="settings",
                        content=ft.Container(
                            content=custom_convert_content,
                            padding=20
                        )
                    ),
                ],
                expand=True,
            ),
            
            ft.Container(height=10),
            progress_bar,
            status_text,
            
            ft.Container(height=20),
            ft.Container(
                content=ft.Column([
                    ft.Text("⚠️ Requirements:", size=12, weight="bold", color="orange"),
                    ft.Text("FFmpeg must be installed and in PATH", size=11, color="grey"),
                    ft.Text("Download: https://ffmpeg.org/download.html", size=11, color=COLORS["primary_blue"]),
                ]),
                bgcolor=COLORS["card_bg"],
                padding=15,
                border_radius=10,
            ),
        ])
    )
