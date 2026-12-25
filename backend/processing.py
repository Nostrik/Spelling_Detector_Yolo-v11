from streamlit.runtime.uploaded_file_manager import UploadedFile
import io
from PIL import Image
from loguru import logger


def convert_image_for_yolo(uploaded_file: UploadedFile) -> Image.Image | None:
    """
    Get file bytes, create ram buffer, read pil image from ram buffer and return pil image.
    :param uploaded_file:
    :return: pil image
    """
    try:
        bytes_uploaded_file = uploaded_file.getvalue()
        byte_stream = io.BytesIO(bytes_uploaded_file)
        pil_image = Image.open(byte_stream)
        logger.info(f"Image convert successful")
        return pil_image

    except Exception:
        logger.exception("FAILED convert image")
        return None


def convert_image_to_png(downloaded_file) -> bytes | None:
    """
    Convert Numpy-arr to Pil Image, create ram buffer, save picture as png, get file bytes
    :param downloaded_file:
    :return: bytes
    """
    try:
        pil_image = Image.fromarray(downloaded_file, mode="RGB")
        imgByteArr_temp = io.BytesIO()
        pil_image.save(imgByteArr_temp, format="png")
        imgByteArr = imgByteArr_temp.getvalue()
        return imgByteArr

    except Exception:
        logger.exception("FAILED convert image")
        return None
