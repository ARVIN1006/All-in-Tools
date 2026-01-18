import os

class PdfProcessor:
    """Comprehensive PDF Processing Tools"""
    
    @staticmethod
    def merge_pdfs(pdf_paths, output_path):
        """Merge multiple PDFs into one"""
        try:
            from pypdf import PdfWriter, PdfReader
            writer = PdfWriter()
            
            for pdf_path in pdf_paths:
                reader = PdfReader(pdf_path)
                for page in reader.pages:
                    writer.add_page(page)
            
            with open(output_path, "wb") as f:
                writer.write(f)
            
            return True, f"Merged {len(pdf_paths)} PDFs successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def split_pdf(input_path, output_dir, mode="all", page_ranges=None):
        """
        Split PDF into separate files
        mode: 'all' (each page), 'range' (specific ranges), 'chunks' (n pages per file)
        """
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            total_pages = len(reader.pages)
            
            if mode == "all":
                # Split every page
                for i, page in enumerate(reader.pages):
                    writer = PdfWriter()
                    writer.add_page(page)
                    output_filename = os.path.join(output_dir, f"page_{i+1}.pdf")
                    with open(output_filename, "wb") as f:
                        writer.write(f)
                return True, f"Split into {total_pages} files"
            
            elif mode == "range" and page_ranges:
                # Split by custom ranges: [(1,3), (4,6), ...]
                for idx, (start, end) in enumerate(page_ranges):
                    writer = PdfWriter()
                    for i in range(start-1, min(end, total_pages)):
                        writer.add_page(reader.pages[i])
                    output_filename = os.path.join(output_dir, f"pages_{start}-{end}.pdf")
                    with open(output_filename, "wb") as f:
                        writer.write(f)
                return True, f"Split into {len(page_ranges)} files"
            
            return False, "Invalid split mode"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def compress_pdf(input_path, output_path, quality="medium"):
        """Compress PDF file"""
        try:
            import fitz
            doc = fitz.open(input_path)
            
            # Compression settings
            if quality == "high":
                deflate_level = 1
                image_quality = 95
            elif quality == "medium":
                deflate_level = 6
                image_quality = 75
            else:  # low
                deflate_level = 9
                image_quality = 50
            
            # Save with compression
            doc.save(output_path, 
                    garbage=4, 
                    deflate=True, 
                    deflate_images=True,
                    deflate_fonts=True)
            doc.close()
            
            # Get file sizes
            original_size = os.path.getsize(input_path) / 1024 / 1024  # MB
            compressed_size = os.path.getsize(output_path) / 1024 / 1024
            reduction = ((original_size - compressed_size) / original_size) * 100
            
            return True, f"Compressed: {original_size:.2f}MB → {compressed_size:.2f}MB ({reduction:.1f}% reduction)"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def pdf_to_word(input_path, output_path):
        """Convert PDF to Word (DOCX)"""
        try:
            from pdf2docx import Converter
            cv = Converter(input_path)
            cv.convert(output_path)
            cv.close()
            return True, "Converted to DOCX successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def pdf_to_images(input_path, output_dir, format="jpg", dpi=150):
        """Convert PDF pages to images"""
        try:
            import fitz
            doc = fitz.open(input_path)
            
            for i, page in enumerate(doc):
                # Render page to image
                mat = fitz.Matrix(dpi/72, dpi/72)  # DPI scaling
                pix = page.get_pixmap(matrix=mat)
                
                output_filename = os.path.join(output_dir, f"page_{i+1}.{format}")
                pix.save(output_filename)
            
            doc.close()
            return True, f"Converted {len(doc)} pages to {format.upper()}"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def images_to_pdf(image_paths, output_path):
        """Convert images to PDF"""
        try:
            from PIL import Image
            images = []
            for path in image_paths:
                img = Image.open(path).convert("RGB")
                images.append(img)
            
            if images:
                images[0].save(output_path, save_all=True, append_images=images[1:])
                return True, f"Created PDF from {len(images)} images"
            return False, "No images selected"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def rotate_pdf(input_path, output_path, rotation=90, pages="all"):
        """Rotate PDF pages"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for i, page in enumerate(reader.pages):
                if pages == "all" or i+1 in pages:
                    page.rotate(rotation)
                writer.add_page(page)
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, f"Rotated {rotation}° successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def protect_pdf(input_path, output_path, password):
        """Add password protection to PDF"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.encrypt(password)
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, "PDF protected with password"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def unlock_pdf(input_path, output_path, password):
        """Remove password from PDF"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            
            if reader.is_encrypted:
                reader.decrypt(password)
            
            writer = PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, "PDF unlocked successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def add_watermark(input_path, output_path, watermark_text, opacity=0.3):
        """Add text watermark to PDF"""
        try:
            import fitz
            doc = fitz.open(input_path)
            
            for page in doc:
                # Add watermark text
                text_rect = page.rect
                page.insert_text(
                    (text_rect.width/2, text_rect.height/2),
                    watermark_text,
                    fontsize=50,
                    rotate=45,
                    color=(0.5, 0.5, 0.5),
                    opacity=opacity
                )
            
            doc.save(output_path)
            doc.close()
            return True, "Watermark added successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def add_page_numbers(input_path, output_path, position="bottom-right"):
        """Add page numbers to PDF"""
        try:
            import fitz
            doc = fitz.open(input_path)
            
            for page_num, page in enumerate(doc, 1):
                rect = page.rect
                
                # Determine position
                if position == "bottom-right":
                    point = (rect.width - 50, rect.height - 30)
                elif position == "bottom-center":
                    point = (rect.width/2, rect.height - 30)
                elif position == "bottom-left":
                    point = (50, rect.height - 30)
                else:
                    point = (rect.width - 50, rect.height - 30)
                
                page.insert_text(point, str(page_num), fontsize=12)
            
            doc.save(output_path)
            doc.close()
            return True, "Page numbers added"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def ocr_pdf(input_path, output_path):
        """Perform OCR on scanned PDF"""
        try:
            # Requires tesseract and pytesseract
            import pytesseract
            from PIL import Image
            import fitz
            from pypdf import PdfWriter
            
            doc = fitz.open(input_path)
            writer = PdfWriter()
            
            # This is a simplified version
            # Full OCR would require more complex implementation
            return False, "OCR requires tesseract installation"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def organize_pdf(input_path, output_path, page_order):
        """Reorder PDF pages"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page_num in page_order:
                if 0 < page_num <= len(reader.pages):
                    writer.add_page(reader.pages[page_num-1])
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, "Pages reordered successfully"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def delete_pages(input_path, output_path, pages_to_delete):
        """Delete specific pages from PDF"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for i, page in enumerate(reader.pages):
                if i+1 not in pages_to_delete:
                    writer.add_page(page)
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, f"Deleted {len(pages_to_delete)} pages"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def extract_pages(input_path, output_path, pages_to_extract):
        """Extract specific pages to new PDF"""
        try:
            from pypdf import PdfReader, PdfWriter
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page_num in pages_to_extract:
                if 0 < page_num <= len(reader.pages):
                    writer.add_page(reader.pages[page_num-1])
            
            with open(output_path, "wb") as f:
                writer.write(f)
            return True, f"Extracted {len(pages_to_extract)} pages"
        except Exception as e:
            return False, str(e)
