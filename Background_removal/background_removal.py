from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError


def remove_background(input_path, output_path):
    input_path = Path(input_path)
    output_path = Path(output_path)
    allowed_types = (".jpg", ".jpeg", ".png", ".webp", ".bmp")

    if not input_path.is_file():
        raise ValueError("Input image was not found.")

    if input_path.suffix.lower() not in allowed_types:
        raise ValueError("Use a JPG, PNG, WEBP, or BMP image.")

    if output_path.suffix.lower() != ".png":
        raise ValueError("The output file must have a .png extension.")

    try:
        with Image.open(input_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGBA")
    except (UnidentifiedImageError, OSError) as error:
        raise ValueError("The selected file could not be opened as an image.") from error

    try:
        from rembg import new_session, remove
    except ImportError as error:
        raise ImportError("Install the packages first using: pip install -r requirements.txt") from error

    session = new_session("u2net")
    result = remove(image, session=session).convert("RGBA")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(output_path, format="PNG")

    return output_path
