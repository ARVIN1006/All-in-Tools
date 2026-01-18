import flet as ft
import os
import threading
from logic.pdf_processor import PdfProcessor
from components.ui_helpers import UIHelpers
from config.constants import PDF_QUALITY

def pdf_tools_view(page: ft.Page):
    selected_files = []
    
    # Helpers
    update = UIHelpers.get_update_method(page)

    # Shared UI Components
    status_text = ft.Text("Siap", color="grey400", size=12)
    progress_bar = ft.ProgressBar(width=400, visible=False)
    
    async def update_file_list(file_list_control):
        """Update file list with details"""
        file_list_control.controls.clear()
        for i, f in enumerate(selected_files):
            try:
                size_mb = os.path.getsize(f.path) / 1024 / 1024
                size_text = f"{size_mb:.2f} MB"
            except:
                size_text = "?"
            
            file_list_control.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Text(f"{i+1}.", size=11, width=30),
                        ft.Text(f.name, size=11, expand=True),
                        ft.Text(size_text, size=10, color="grey"),
                    ]),
                    bgcolor="#1a1a1a",
                    padding=10,
                    border_radius=8,
                )
            )
        await update()
    
    # === MERGE PDF TAB ===
    merge_file_list = ft.ListView(height=140, spacing=5)
    
    async def pick_merge_files(e):
        picker = ft.FilePicker()
        files = await picker.pick_files(allow_multiple=True, allowed_extensions=["pdf"])
        if files:
            nonlocal selected_files
            selected_files = files
            await update_file_list(merge_file_list)
            status_text.value = f"✓ {len(files)} PDF dipilih"
            await update()
    
    async def merge_click(e):
        if not selected_files or len(selected_files) < 2:
            status_text.value = "⚠ Pilih minimal 2 PDF!"
            await update()
            return
        
        picker = ft.FilePicker()
        out = await picker.save_file(file_name="merged.pdf", allowed_extensions=["pdf"])
        if out:
            progress_bar.visible = True
            await update()
            
            def task():
                paths = [f.path for f in selected_files]
                ok, msg = PdfProcessor.merge_pdfs(paths, out)
                
                if ok:
                    out_size = os.path.getsize(out) / 1024 / 1024
                    status_text.value = f"✓ {msg} | Output: {out_size:.2f} MB"
                else:
                    status_text.value = f"✗ {msg}"
                
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()
    
    merge_content = ft.Column([
        UIHelpers.section_header("📚 Merge PDF", "Gabungkan beberapa PDF menjadi satu file"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih PDF (Multiple)", pick_merge_files),
        ft.Container(height=10),
        ft.Container(content=merge_file_list, bgcolor="#0d0d0d", padding=12, border_radius=10),
        ft.Text("💡 Urutan file = urutan merge", size=11, color="grey600", italic=True),
        ft.Container(height=10),
        UIHelpers.btn("🔗 Merge Sekarang", merge_click, "green"),
    ], spacing=5)
    
    # === SPLIT PDF TAB ===
    split_file_list = ft.ListView(height=100, spacing=5)
    
    async def pick_split_file(e):
        picker = ft.FilePicker()
        files = await picker.pick_files(allowed_extensions=["pdf"])
        if files:
            nonlocal selected_files
            selected_files = files
            await update_file_list(split_file_list)
            status_text.value = f"✓ {files[0].name} dipilih"
            await update()
    
    async def split_click(e):
        if not selected_files:
            status_text.value = "⚠ Pilih 1 PDF!"
            await update()
            return
        
        picker = ft.FilePicker()
        out_dir = await picker.get_directory_path()
        if out_dir:
            progress_bar.visible = True
            await update()
            
            def task():
                ok, msg = PdfProcessor.split_pdf(selected_files[0].path, out_dir, mode="all")
                status_text.value = f"✓ {msg}" if ok else f"✗ {msg}"
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()
    
    split_content = ft.Column([
        UIHelpers.section_header("✂️ Split PDF", "Pisahkan setiap halaman PDF"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih PDF", pick_split_file),
        ft.Container(height=10),
        ft.Container(content=split_file_list, bgcolor="#0d0d0d", padding=12, border_radius=10),
        ft.Container(height=10),
        UIHelpers.btn("✂️ Split Sekarang", split_click, "orange"),
    ], spacing=5)
    
    # === COMPRESS PDF TAB ===
    compress_file_list = ft.ListView(height=100, spacing=5)
    compress_quality = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="high", label=f"🟢 {PDF_QUALITY['high']}"),
            ft.Radio(value="medium", label=f"🟡 {PDF_QUALITY['medium']}"),
            ft.Radio(value="low", label=f"🔴 {PDF_QUALITY['low']}"),
        ]),
        value="medium"
    )
    
    async def pick_compress_file(e):
        picker = ft.FilePicker()
        files = await picker.pick_files(allowed_extensions=["pdf"])
        if files:
            nonlocal selected_files
            selected_files = files
            await update_file_list(compress_file_list)
            status_text.value = f"✓ {files[0].name} dipilih"
            await update()
    
    async def compress_click(e):
        if not selected_files:
            status_text.value = "⚠ Pilih PDF!"
            await update()
            return
        
        picker = ft.FilePicker()
        out = await picker.save_file(file_name="compressed.pdf", allowed_extensions=["pdf"])
        if out:
            progress_bar.visible = True
            await update()
            
            def task():
                ok, msg = PdfProcessor.compress_pdf(selected_files[0].path, out, compress_quality.value)
                status_text.value = f"✓ {msg}" if ok else f"✗ {msg}"
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()
    
    compress_content = ft.Column([
        UIHelpers.section_header("🗜️ Compress PDF", "Kurangi ukuran file PDF"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih PDF", pick_compress_file),
        ft.Container(height=10),
        ft.Container(content=compress_file_list, bgcolor="#0d0d0d", padding=12, border_radius=10),
        ft.Container(height=10),
        compress_quality,
        ft.Container(height=10),
        UIHelpers.btn("🗜️ Compress", compress_click, "green"),
    ], spacing=5)
    
    # === CONVERT PDF TAB ===
    convert_file_list = ft.ListView(height=100, spacing=5)
    convert_format = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="docx", label="📝 Word (DOCX)"),
            ft.Radio(value="jpg", label="🖼️ JPG Images"),
            ft.Radio(value="png", label="🖼️ PNG Images"),
        ]),
        value="docx"
    )
    
    async def pick_convert_file(e):
        picker = ft.FilePicker()
        files = await picker.pick_files(allowed_extensions=["pdf"])
        if files:
            nonlocal selected_files
            selected_files = files
            await update_file_list(convert_file_list)
            status_text.value = f"✓ {files[0].name} dipilih"
            await update()
    
    async def convert_click(e):
        if not selected_files:
            status_text.value = "⚠ Pilih PDF!"
            await update()
            return
        
        fmt = convert_format.value
        
        if fmt == "docx":
            picker = ft.FilePicker()
            out = await picker.save_file(file_name="output.docx")
            if out:
                progress_bar.visible = True
                await update()
                
                def task():
                    ok, msg = PdfProcessor.pdf_to_word(selected_files[0].path, out)
                    status_text.value = f"✓ {msg}" if ok else f"✗ {msg}"
                    progress_bar.visible = False
                    page.update()
                
                threading.Thread(target=task, daemon=True).start()
        else:
            picker = ft.FilePicker()
            out_dir = await picker.get_directory_path()
            if out_dir:
                progress_bar.visible = True
                await update()
                
                def task():
                    ok, msg = PdfProcessor.pdf_to_images(selected_files[0].path, out_dir, format=fmt)
                    status_text.value = f"✓ {msg}" if ok else f"✗ {msg}"
                    progress_bar.visible = False
                    page.update()
                
                threading.Thread(target=task, daemon=True).start()
    
    convert_content = ft.Column([
        UIHelpers.section_header("🔄 Convert PDF", "Ubah PDF ke format lain"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih PDF", pick_convert_file),
        ft.Container(height=10),
        ft.Container(content=convert_file_list, bgcolor="#0d0d0d", padding=12, border_radius=10),
        ft.Container(height=10),
        convert_format,
        ft.Container(height=10),
        UIHelpers.btn("🔄 Convert", convert_click, "purple"),
    ], spacing=5)
    
    # === IMAGES TO PDF TAB ===
    img_file_list = ft.ListView(height=140, spacing=5)
    
    async def pick_images(e):
        picker = ft.FilePicker()
        files = await picker.pick_files(
            allow_multiple=True,
            allowed_extensions=["jpg", "jpeg", "png", "webp", "bmp"]
        )
        if files:
            nonlocal selected_files
            selected_files = files
            await update_file_list(img_file_list)
            status_text.value = f"✓ {len(files)} gambar dipilih"
            await update()
    
    async def img_to_pdf_click(e):
        if not selected_files:
            status_text.value = "⚠ Pilih gambar!"
            await update()
            return
        
        picker = ft.FilePicker()
        out = await picker.save_file(file_name="output.pdf", allowed_extensions=["pdf"])
        if out:
            progress_bar.visible = True
            await update()
            
            def task():
                paths = [f.path for f in selected_files]
                ok, msg = PdfProcessor.images_to_pdf(paths, out)
                
                if ok:
                    out_size = os.path.getsize(out) / 1024 / 1024
                    status_text.value = f"✓ {msg} | Size: {out_size:.2f} MB"
                else:
                    status_text.value = f"✗ {msg}"
                
                progress_bar.visible = False
                page.update()
            
            threading.Thread(target=task, daemon=True).start()
    
    img_to_pdf_content = ft.Column([
        UIHelpers.section_header("🖼️ Images to PDF", "Gabungkan gambar menjadi PDF"),
        ft.Container(height=15),
        UIHelpers.btn("📁 Pilih Gambar", pick_images),
        ft.Container(height=10),
        ft.Container(content=img_file_list, bgcolor="#0d0d0d", padding=12, border_radius=10),
        ft.Text("💡 Urutan gambar = urutan di PDF", size=11, color="grey600", italic=True),
        ft.Container(height=10),
        UIHelpers.btn("📄 Create PDF", img_to_pdf_click, "green"),
    ], spacing=5)
    
    # Main View with button switching
    current_view = ft.Container(content=merge_content, padding=20, bgcolor="#0f0f0f", border_radius=12)
    
    async def switch_view(e):
        view_name = e.control.data
        view_map = {
            "merge": merge_content,
            "split": split_content,
            "compress": compress_content,
            "convert": convert_content,
            "img2pdf": img_to_pdf_content,
        }
        current_view.content = view_map.get(view_name, merge_content)
        nonlocal selected_files
        selected_files = []
        status_text.value = f"Mode: {view_name.upper()}"
        await update()
    
    return ft.Container(
        expand=True,
        padding=25,
        content=ft.Column([
            UIHelpers.section_header("📄 PDF Tools Center", "Semua yang Anda butuhkan untuk PDF"),
            ft.Container(height=20),
            
            # Button Menu
            ft.Row([
                UIHelpers.menu_button("📚", " Merge", "merge", switch_view, "blue"),
                UIHelpers.menu_button("✂️", " Split", "split", switch_view, "orange"),
                UIHelpers.menu_button("🗜️", " Compress", "compress", switch_view, "green"),
                UIHelpers.menu_button("🔄", " Convert", "convert", switch_view, "purple"),
                UIHelpers.menu_button("🖼️", " Img→PDF", "img2pdf", switch_view, "cyan"),
            ], spacing=10, wrap=True),
            
            ft.Container(height=15),
            current_view,
            ft.Container(height=15),
            progress_bar,
            status_text,
        ], scroll=ft.ScrollMode.AUTO)
    )

