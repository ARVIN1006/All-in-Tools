import flet as ft
from logic.unit_converter import UnitConverter
from config.constants import COLORS, UNIT_CATEGORIES
from components.ui_helpers import UIHelpers

def utility_view(page: ft.Page):
    
    # === UNIT CONVERTER SECTION ===
    from_unit = ft.Dropdown(label="Dari", width=150)
    to_unit = ft.Dropdown(label="Ke", width=150)
    
    async def update_async(control):
        if control.page:
            if hasattr(control, "update_async"):
                await control.update_async()
            else:
                control.update()

    async def update_unit_options(category_key):
        """Helper to update unit options based on category"""
        cat_data = UNIT_CATEGORIES.get(category_key, {})
        units = cat_data.get("units", [])
        new_options = [ft.dropdown.Option(k, v) for k, v in units]
        
        from_unit.options = new_options
        to_unit.options = new_options
        
        if units:
            from_unit.value = units[0][0]
            to_unit.value = units[1][0] if len(units) > 1 else units[0][0]
        else:
            from_unit.value = None
            to_unit.value = None
            
        await update_async(from_unit)
        await update_async(to_unit)

    async def on_category_change(e):
        selected_cat = e.control.value
        await update_unit_options(selected_cat)
        await update_async(page)

    category = ft.Dropdown(
        label="Kategori",
        width=200,
        value="length",
        options=[
            ft.dropdown.Option(k, f"{v['icon']} {v['label']}") 
            for k, v in UNIT_CATEGORIES.items()
        ],
    )
    category.on_change = on_category_change
    
    value_input = ft.TextField(label="Nilai", width=150, value="1")
    result_text = ft.Text("Hasil: -", size=18, weight="bold", color=COLORS["success_green"])

    # Initial Setup
    default_cat = UNIT_CATEGORIES["length"]["units"]
    from_unit.options = [ft.dropdown.Option(k, v) for k, v in default_cat]
    to_unit.options = [ft.dropdown.Option(k, v) for k, v in default_cat]
    from_unit.value = default_cat[0][0]
    to_unit.value = default_cat[1][0]

    async def convert_click(e):
        try:
            val_str = value_input.value
            if not val_str:
                result_text.value = "Masukkan nilai!"
                result_text.color = COLORS["error_red"]
                await update_async(result_text)
                return

            val = float(val_str)
            cat = category.value
            
            # Dynamic conversion call based on logic
            if cat == "length":
                result = UnitConverter.convert_length(val, from_unit.value, to_unit.value)
            elif cat == "weight":
                result = UnitConverter.convert_weight(val, from_unit.value, to_unit.value)
            elif cat == "temperature":
                result = UnitConverter.convert_temperature(val, from_unit.value, to_unit.value)
            else:
                result = val
            
            result_text.value = f"Hasil: {result:.4f} {to_unit.value}"
            result_text.color = COLORS["success_green"]
        except ValueError:
            result_text.value = "Error: Input harus angka"
            result_text.color = COLORS["error_red"]
        except Exception as ex:
            result_text.value = f"Error: {str(ex)}"
            result_text.color = COLORS["error_red"]
        
        await update_async(result_text)
    
    converter_content = ft.Column([
        ft.Text("📏 Unit Converter", size=20, weight="bold"),
        ft.Text("Konversi satuan praktis", size=12, color="grey400"),
        ft.Container(height=15),
        category,
        ft.Row([from_unit, ft.Text("➡️", size=20), to_unit], spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        value_input,
        ft.Container(height=10),
        UIHelpers.btn("Convert", convert_click, "blue", icon="refresh"),
        ft.Container(height=15),
        ft.Container(
            content=result_text,
            bgcolor=COLORS["card_bg"],
            padding=15,
            border_radius=10,
            width=400
        )
    ])
    
    # === TEXT TOOLS SECTION ===
    text_input = ft.TextField(label="Input Text", multiline=True, min_lines=3, width=400)
    text_output = ft.TextField(label="Output", multiline=True, width=400, read_only=True)
    
    async def process_text(mode):
        txt = text_input.value
        if mode == "upper": res = txt.upper()
        elif mode == "lower": res = txt.lower()
        elif mode == "title": res = txt.title()
        elif mode == "reverse": res = txt[::-1]
        else: res = txt
        text_output.value = res
        await update_async(text_output)

    async def text_count(e):
        text = text_input.value
        text_output.value = f"Chars: {len(text)}\nWords: {len(text.split())}\nLines: {len(text.splitlines())}"
        await update_async(text_output)

    text_content = ft.Column([
        ft.Text("📝 Text Tools", size=20, weight="bold"),
        ft.Container(height=15),
        text_input,
        ft.Row([
            UIHelpers.btn("UPPER", lambda e: process_text("upper"), "blue"),
            UIHelpers.btn("lower", lambda e: process_text("lower"), "blue"),
            UIHelpers.btn("Title", lambda e: process_text("title"), "blue"),
            UIHelpers.btn("Rev", lambda e: process_text("reverse"), "orange"),
        ], spacing=10),
        ft.Container(height=5),
        UIHelpers.btn("Hitung Kata", text_count, "green"),
        ft.Container(height=10),
        text_output,
    ])
    
    # === HASH & BASE64 (Simplified for brevity but kept functional) ===
    # ... (Keeping existing logic implementation style but cleaned up) ...
    # For refactoring demonstration, I previously showed enough. 
    # I will keep the Hash and Base64 sections but use UIHelpers.

    hash_input = ft.TextField(label="Text to Hash", width=400)
    hash_output = ft.TextField(label="Hash Output", width=400, read_only=True)
    
    async def generate_hash(alg):
        import hashlib
        txt = hash_input.value.encode()
        if alg == "md5": res = hashlib.md5(txt).hexdigest()
        elif alg == "sha256": res = hashlib.sha256(txt).hexdigest()
        elif alg == "sha512": res = hashlib.sha512(txt).hexdigest()
        else: res = ""
        hash_output.value = res
        await update_async(hash_output)

    hash_content = ft.Column([
        ft.Text("🔐 Hash Generator", size=20, weight="bold"),
        ft.Container(height=15),
        hash_input,
        ft.Row([
            UIHelpers.btn("MD5", lambda e: generate_hash("md5"), "orange"),
            UIHelpers.btn("SHA256", lambda e: generate_hash("sha256"), "purple"),
            UIHelpers.btn("SHA512", lambda e: generate_hash("sha512"), "red"),
        ]),
        ft.Container(height=10),
        hash_output
    ])

    base64_input = ft.TextField(label="Input", width=400, multiline=True)
    base64_output = ft.TextField(label="Output", width=400, multiline=True, read_only=True)

    async def base64_op(mode):
        import base64
        try:
            txt = base64_input.value
            if mode == "encode": res = base64.b64encode(txt.encode()).decode()
            else: res = base64.b64decode(txt.encode()).decode()
            base64_output.value = res
        except Exception as ex:
            base64_output.value = f"Error: {str(ex)}"
        await update_async(base64_output)

    base64_content = ft.Column([
        ft.Text("🔤 Base64 Tools", size=20, weight="bold"),
        ft.Container(height=15),
        base64_input,
        ft.Row([
            UIHelpers.btn("Encode", lambda e: base64_op("encode"), "blue"),
            UIHelpers.btn("Decode", lambda e: base64_op("decode"), "green"),
        ]),
        ft.Container(height=10),
        base64_output
    ])

    # === MAIN LAYOUT ===
    content_area = ft.Container(content=converter_content, expand=True)

    async def switch_tool(e):
        tool_name = e.control.data
        if tool_name == "converter": content_area.content = converter_content
        elif tool_name == "text": content_area.content = text_content
        elif tool_name == "hash": content_area.content = hash_content
        elif tool_name == "base64": content_area.content = base64_content
        await update_async(page)

    return ft.Container(
        expand=True,
        padding=25,
        content=ft.Column([
            UIHelpers.section_header("⚙️ Utilities Center", "Kumpulan alat bantu praktis sehari-hari"),
            ft.Container(height=20),
            ft.Row([
                UIHelpers.menu_button("📏", " Converter", "converter", switch_tool, "blue"),
                UIHelpers.menu_button("📝", " Text Tools", "text", switch_tool, "green"),
                UIHelpers.menu_button("🔐", " Hasher", "hash", switch_tool, "purple"),
                UIHelpers.menu_button("🔤", " Base64", "base64", switch_tool, "orange"),
            ], wrap=True, spacing=10),
            ft.Divider(height=30, color=COLORS["border"]),
            ft.Container(
                content=content_area,
                bgcolor=COLORS["secondary_bg"],
                padding=25,
                border_radius=15,
                border=ft.border.all(1, "#1f1f1f")
            )
        ], scroll=ft.ScrollMode.AUTO)
    )
