import flet as ft
from config.constants import COLORS

class UIHelpers:
    """Reusable UI Components"""

    @staticmethod
    def get_update_method(control):
        """Safe update method helper"""
        async def update():
            if control.page:
                if hasattr(control, "update_async"):
                    await control.update_async()
                else:
                    control.update()
        return update

    @staticmethod
    def btn(text, on_click, color="blue", primary=False, icon=None, width=None):
        """Standard Button Component"""
        content_list = []
        if icon:
            content_list.append(ft.Icon(icon, size=18, color="white"))
        content_list.append(ft.Text(text, size=14, weight="w600"))
        
        return ft.ElevatedButton(
            content=ft.Row(content_list, alignment=ft.MainAxisAlignment.CENTER, spacing=5),
            bgcolor=COLORS.get(f"{color}", color) if color in COLORS else color,
            color="white",
            on_click=on_click,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                padding=ft.Padding(left=20, right=20, top=12, bottom=12)
            ),
            width=width
        )

    @staticmethod
    def menu_button(icon, text, data_val, on_click_func, color="blue"):
        """Menu/Tab Button Component"""
        # Map simple colors to hex with opacity using constants if possible or hardcoded defaults
        color_map = {
            "blue": "#1A2196F3",   
            "green": "#1A4CAF50",  
            "purple": "#1A9C27B0", 
            "orange": "#1AFF9800", 
            "red": "#1AF44336",
            "cyan": "#1A00BCD4"
        }
        bg_color = color_map.get(color, "#1AFFFFFF")
        border_color = COLORS.get(color, "grey") if color in COLORS else color
        
        return ft.Container(
            content=ft.Row([
                ft.Text(icon), 
                ft.Text(text, weight="w600")
            ], alignment=ft.MainAxisAlignment.CENTER),
            bgcolor=bg_color,
            border=ft.border.all(1, border_color),
            border_radius=8,
            padding=10,
            on_click=on_click_func,
            data=data_val,
            ink=True,
            width=140,
            height=45,
        )

    @staticmethod
    def section_header(title, subtitle=""):
        """Standard Section Header"""
        controls = [
            ft.Text(title, size=28, weight="bold"),
        ]
        if subtitle:
            controls.append(ft.Text(subtitle, size=13, color="grey400"))
        
        return ft.Column(controls, spacing=2)

    @staticmethod
    def stat_card(icon, title, value, color, subtitle=""):
        """Dashboard Stat Card"""
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Container(
                        content=ft.Text(icon, size=32),
                        bgcolor=color + "20",
                        padding=12,
                        border_radius=10,
                    ),
                ]),
                ft.Container(height=10),
                ft.Text(title, size=12, color="grey400", weight="w500"),
                ft.Text(value, size=28, weight="bold", color=color),
                ft.Text(subtitle, size=10, color="grey600") if subtitle else ft.Container(),
            ], spacing=5),
            bgcolor=COLORS["card_bg"],
            padding=20,
            border_radius=15,
            width=200,
            height=160,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=10,
                color="#00000040",
            ),
        )

    @staticmethod
    def feature_card(icon, title, description, color, count=""):
        """Dashboard Feature Card"""
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(icon, size=40),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Text(count, size=12, weight="bold", color=color),
                        bgcolor=color + "20",
                        padding=ft.Padding(left=10, right=10, top=5, bottom=5),
                        border_radius=20,
                    ) if count else ft.Container(),
                ]),
                ft.Container(height=10),
                ft.Text(title, size=16, weight="bold"),
                ft.Text(description, size=11, color="grey400"),
            ], spacing=5),
            bgcolor=COLORS["card_bg"],
            padding=20,
            border_radius=15,
            width=240,
            height=160,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=10,
                color="#00000040",
            ),
        )
