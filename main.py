import flet as ft
from views.dashboard import dashboard_view
from views.image_center import image_center_view
from views.pdf_tools import pdf_tools_view
from views.video_audio import video_audio_view
from views.utility import utility_view
from config.constants import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT, COLORS, APP_ICON
from components.ui_helpers import UIHelpers

async def main(page: ft.Page):
    # App Configuration
    page.title = f"{APP_NAME} {APP_VERSION}"
    page.window_width = WINDOW_WIDTH
    page.window_height = WINDOW_HEIGHT
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.bgcolor = COLORS["primary_bg"]
    
    # Configure custom font
    page.fonts = {
        "Roboto": "https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap"
    }
    page.theme = ft.Theme(font_family="Roboto")

    # Helpers
    update = UIHelpers.get_update_method(page)

    # State
    current_view = "dashboard"
    
    # View Container
    main_content = ft.Container(
        expand=True,
        padding=0,
        bgcolor=COLORS["primary_bg"]
    )

    # Sidebar Buttons
    nav_buttons = []

    async def change_view(view_name):
        nonlocal current_view
        current_view = view_name
        
        # Update Content
        if view_name == "dashboard":
            main_content.content = dashboard_view(page)
        elif view_name == "image":
            main_content.content = image_center_view(page)
        elif view_name == "pdf":
            main_content.content = pdf_tools_view(page)
        elif view_name == "video":
            main_content.content = video_audio_view(page)
        elif view_name == "utility":
            main_content.content = utility_view(page)
        
        # Update Active State
        for btn in nav_buttons:
            btn.bgcolor = COLORS["active_nav"] if btn.data == view_name else "transparent"
            if btn.page:
                if hasattr(btn, "update_async"): await btn.update_async()
                else: btn.update()
        
        await update()

    def nav_button(icon_name, label, view_name):
        btn = ft.Container(
            content=ft.Row([
                ft.Icon(icon_name, size=22, color="white"),
                ft.Text(label, size=15, weight="w500", color="white"),
            ], spacing=15),
            padding=ft.padding.symmetric(horizontal=15, vertical=12),
            border_radius=10,
            ink=True,
            on_click=lambda _: change_view(view_name),
            data=view_name,
            bgcolor="transparent",
        )
        
        def handle_hover(e):
            if e.control.data == current_view:
                return
            e.control.bgcolor = "white10" if e.data == "true" else "transparent"
            if e.control.page:
                e.control.update()
        
        btn.on_hover = handle_hover
        nav_buttons.append(btn)
        return btn

    # Sidebar Content
    sidebar = ft.Container(
        width=280,
        bgcolor=COLORS["sidebar_bg"],
        padding=20,
        content=ft.Column([
            # App Logo/Title
            ft.Row([
                ft.Text(APP_ICON, size=30),
                ft.Column([
                    ft.Text(APP_NAME, size=18, weight="bold"),
                    ft.Text("Ultimate Suite", size=10, color="grey"),
                ], spacing=0),
            ], alignment=ft.MainAxisAlignment.CENTER),
            
            ft.Divider(color="grey900", height=40),
            
            # Navigation Items
            ft.Column([
                ft.Text("MENU UTAMA", size=11, color="grey600", weight="bold"),
                ft.Container(height=10),
                nav_button("dashboard_rounded", "Dashboard", "dashboard"),
                nav_button("image_rounded", "Image Center", "image"),
                nav_button("picture_as_pdf_rounded", "PDF Tools", "pdf"),
                nav_button("video_file_rounded", "Media Center", "video"),
                nav_button("home_repair_service_rounded", "Utilities", "utility"),

            ], spacing=5),
            
            ft.Container(expand=True),
            
            # Footer
            ft.Container(
                content=ft.Column([
                    ft.Divider(color="grey900"),
                    ft.Row([
                        ft.Icon("info_outline", size=14, color="grey600"),
                        ft.Text(f"Ver {APP_VERSION}", size=11, color="grey600"),
                    ], alignment=ft.MainAxisAlignment.CENTER),
                ]),
                padding=10
            )
        ])
    )

    # Initial Layout (Add to page first)
    page.add(
        ft.Row([
            sidebar,
            ft.VerticalDivider(width=1, color=COLORS["border"]),
            main_content,
        ], expand=True, spacing=0)
    )

    # Initial Load (Trigger after add)
    await change_view("dashboard")


if __name__ == "__main__":
    ft.app(target=main)

