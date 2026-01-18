import os


class ImageProcessor:
    @staticmethod
    def remove_background(input_path, output_path):
        try:
            from rembg import remove
            with open(input_path, 'rb') as i:
                input_image = i.read()
                output_image = remove(input_image)
                with open(output_path, 'wb') as o:
                    o.write(output_image)
            return True, "Background removed successfully."
        except Exception as e:
            return False, str(e)

    @staticmethod
    def convert_image(input_path, output_path, target_format):
        try:
            from PIL import Image
            
            # Try HEIF support (optional, don't fail if not available)
            try:
                import pillow_heif
                pillow_heif.register_heif_opener()
            except:
                pass
            
            # Handle SVG input (convert to PNG first)
            if input_path.lower().endswith('.svg'):
                try:
                    import cairosvg
                    import tempfile
                    # Convert SVG to PNG temporarily
                    temp_png = tempfile.NamedTemporaryFile(suffix='.png', delete=False)
                    cairosvg.svg2png(url=input_path, write_to=temp_png.name)
                    input_path = temp_png.name
                except ImportError:
                    return False, "SVG support requires 'cairosvg'. Install: pip install cairosvg"
                except Exception as e:
                    return False, f"SVG conversion error: {str(e)}"
            
            # Open image with lazy loading
            with Image.open(input_path) as img:
                # Format-specific handling
                fmt = target_format.upper()
                
                # Formats that don't support transparency
                no_alpha_formats = ["JPG", "JPEG", "BMP", "PCX", "PPM", "EPS", "PDF"]
                
                # Convert mode if needed
                if fmt in no_alpha_formats:
                    if img.mode in ("RGBA", "LA", "P"):
                        # Optimize: Create background only if needed
                        if img.mode == "P":
                            img = img.convert("RGBA")
                        
                        # Create white background
                        background = Image.new("RGB", img.size, (255, 255, 255))
                        if img.mode in ("RGBA", "LA"):
                            background.paste(img, mask=img.split()[-1])
                        img = background
                    elif img.mode != "RGB":
                        img = img.convert("RGB")
                
                # Optimized save parameters
                if fmt in ["JPG", "JPEG"]:
                    img.save(output_path, "JPEG", quality=95, optimize=True)
                elif fmt == "WEBP":
                    img.save(output_path, "WEBP", quality=90, method=6)
                elif fmt == "PNG":
                    img.save(output_path, "PNG", optimize=True, compress_level=6)
                elif fmt == "TIFF":
                    img.save(output_path, "TIFF", compression="tiff_lzw")
                elif fmt == "GIF":
                    if img.mode not in ("P", "L"):
                        img = img.convert("P", palette=Image.ADAPTIVE, colors=256)
                    img.save(output_path, "GIF", optimize=True)
                elif fmt == "ICO":
                    # Resize for icon
                    img.thumbnail((256, 256), Image.LANCZOS)
                    img.save(output_path, "ICO")
                elif fmt == "PDF":
                    if img.mode == "RGBA":
                        img = img.convert("RGB")
                    img.save(output_path, "PDF", resolution=100.0)
                elif fmt == "EPS":
                    if img.mode == "RGBA":
                        img = img.convert("RGB")
                    img.save(output_path, "EPS")
                elif fmt in ["EXR", "HDR"]:
                    if img.mode != "RGB":
                        img = img.convert("RGB")
                    img.save(output_path, fmt)
                elif fmt == "AVIF":
                    img.save(output_path, "AVIF", quality=85)
                elif fmt in ["HEIC", "HEIF"]:
                    # Requires pillow-heif
                    img.save(output_path, "HEIF", quality=90)
                elif fmt == "BMP":
                    if img.mode == "RGBA":
                        img = img.convert("RGB")
                    img.save(output_path, "BMP")
                elif fmt == "TGA":
                    img.save(output_path, "TGA")
                elif fmt == "DDS":
                    img.save(output_path, "DDS")
                elif fmt == "PSD":
                    # PSD support limited in Pillow
                    img.save(output_path, "PSD")
                elif fmt == "SVG":
                    # SVG is vector - cannot convert raster to vector directly
                    # But we can provide a workaround suggestion
                    return False, "Cannot convert raster to SVG (vector). Suggestion: Use PNG/WebP for web, or use Inkscape/Adobe Illustrator for true vector conversion."
                elif fmt in ["DNG", "CR2", "CR3", "NEF", "ARW", "ORF"]:
                    # RAW formats - read-only in Pillow
                    return False, f"{fmt} is a RAW camera format. Cannot save to RAW (read-only). Convert to TIFF/PNG instead."
                elif fmt in ["PBM", "PGM", "PPM"]:
                    # Portable formats
                    if img.mode != "RGB":
                        img = img.convert("RGB")
                    img.save(output_path, fmt)
                else:
                    # Generic save - try anyway
                    img.save(output_path, fmt)
            
            return True, f"Converted to {target_format}."
            
        except ImportError as e: 
            return False, f"Library error: {str(e)}. Install required plugin (e.g., pillow-heif for HEIC)."
        except Exception as e:
            return False, f"Error: {str(e)}"

    @staticmethod
    def images_to_pdf(image_paths, output_pdf_path):
        try:
            from PIL import Image
            images = []
            for path in image_paths:
                img = Image.open(path).convert("RGB")
                images.append(img)
            if images:
                images[0].save(output_pdf_path, save_all=True, append_images=images[1:])
                return True, "PDF created successfully."
            return False, "No images selected."
        except ImportError: return False, "Library 'Pillow' belum terinstall."
        except Exception as e:
            return False, str(e)

    @staticmethod
    def resize_image(input_path, output_path, width=None, height=None):
        try:
            from PIL import Image
            img = Image.open(input_path)
            if not width and not height:
                return False, "Width or Height must be provided."
            
            w, h = img.size
            if width and not height:
                height = int((width / w) * h)
            elif height and not width:
                width = int((height / h) * w)
                
            img = img.resize((width, height), Image.LANCZOS)
            img.save(output_path)
            return True, "Resized successfully."
        except ImportError: return False, "Library 'Pillow' belum terinstall."
        except Exception as e:
            return False, str(e)
