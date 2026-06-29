from io import BytesIO
from pathlib import Path


WEB_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
CONVERTIBLE_IMAGE_EXTENSIONS = {".heic", ".heif", ".tif", ".tiff", ".bmp"}


def image_extension(filename):
    return Path(filename or "").suffix.lower()


def is_web_displayable(filename):
    return image_extension(filename) in WEB_IMAGE_EXTENSIONS


def preview_filename(filename):
    return f"{Path(filename).stem}_preview.jpg"


def build_jpeg_preview(file_bytes, filename):
    extension = image_extension(filename)
    if extension not in CONVERTIBLE_IMAGE_EXTENSIONS:
        return None

    try:
        if extension in {".heic", ".heif"}:
            from pillow_heif import register_heif_opener

            register_heif_opener()
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise RuntimeError(
            "This photo format needs preview conversion support. Run "
            "`pip install -r requirements.txt` so HEIC/HEIF photos can appear in newsletters."
        ) from exc

    with Image.open(BytesIO(file_bytes)) as image:
        image = ImageOps.exif_transpose(image)
        if image.mode not in ("RGB", "L"):
            image = image.convert("RGB")
        output = BytesIO()
        image.save(output, format="JPEG", quality=88, optimize=True)
        return output.getvalue()
