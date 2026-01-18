import flet as ft
from config.constants import COLORS
from components.ui_helpers import UIHelpers

def dashboard_view(page: ft.Page):
    # Get system info (optional - requires psutil)
    cpu_percent = 0
    memory_percent = 0
    disk_percent = 0
    
    try:
        import psutil
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        disk = psutil.disk_usage('/')
        disk_percent = disk.percent
    except:
        pass  # psutil not installed, use default values
    
    return ft.Container(
        expand=True,
        padding=30,
        content=ft.Column([
            # Header
            ft.Row([
                ft.Column([
                    ft.Text("👋 Welcome Back!", size=28, weight="bold"),
                    ft.Text("All your tools in one place", size=14, color="grey400"),
                ], spacing=5),
            ]),
            
            ft.Container(height=30),
            
            # System Stats
            ft.Text("📊 System Status", size=18, weight="bold"),
            ft.Container(height=15),
            ft.Row([
                UIHelpers.stat_card("💻", "CPU Usage", f"{cpu_percent}%", COLORS["primary_blue"], "Processing power"),
                UIHelpers.stat_card("🧠", "Memory", f"{memory_percent}%", COLORS["success_green"], "RAM usage"),
                UIHelpers.stat_card("💾", "Disk", f"{disk_percent}%", COLORS["warning_orange"], "Storage"),
                UIHelpers.stat_card("✅", "Status", "Online", COLORS["success_green"], "All systems go"),
            ], spacing=15, wrap=True),
            
            ft.Container(height=40),
            
            # Features Overview
            ft.Text("🎯 Available Tools", size=18, weight="bold"),
            ft.Container(height=15),
            ft.Row([
                UIHelpers.feature_card("🖼️", "Image Center", "Convert, resize, remove BG", COLORS["primary_blue"], "30+ formats"),
                UIHelpers.feature_card("📄", "PDF Tools", "Merge, split, compress", COLORS["purple"], "9 tools"),
                UIHelpers.feature_card("🎬", "Media Center", "Video & audio conversion", COLORS["error_red"], "FFmpeg"),
                UIHelpers.feature_card("⚙️", "Utilities", "Converters & encoders", COLORS["success_green"], "4 tools"),
            ], spacing=15, wrap=True),
            
            ft.Container(height=40),
            
            # Quick Tips
            ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Text("💡", size=24),
                        ft.Text("Quick Tips", size=16, weight="bold"),
                    ], spacing=10),
                    ft.Container(height=10),
                    ft.Row([
                        ft.Text("✅", size=16),
                        ft.Text("100% offline - your data stays private", size=12, color="grey400"),
                    ], spacing=10),
                    ft.Row([
                        ft.Text("✅", size=16),
                        ft.Text("Parallel processing for faster batch operations", size=12, color="grey400"),
                    ], spacing=10),
                    ft.Row([
                        ft.Text("✅", size=16),
                        ft.Text("Cancel button available during processing", size=12, color="grey400"),
                    ], spacing=10),
                    ft.Row([
                        ft.Text("✅", size=16),
                        ft.Text("All outputs saved to your chosen location", size=12, color="grey400"),
                    ], spacing=10),
                ], spacing=8),
                bgcolor=COLORS["card_bg"],
                padding=25,
                border_radius=15,
                shadow=ft.BoxShadow(
                    spread_radius=1,
                    blur_radius=10,
                    color="#00000040",
                ),
            ),
        ], scroll=ft.ScrollMode.AUTO)
    )

