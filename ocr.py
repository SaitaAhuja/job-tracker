import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def read_image(path):
    image = Image.open(path).convert("RGB")
    image = image.resize((image.width * 2, image.height * 2))
    red, green, blue = image.split()

    dark_text = pytesseract.image_to_string(red)

    white_only = green.point(lambda p: 0 if p > 200 else 255)
    white_text = pytesseract.image_to_string(white_only)

    return white_text + "\n" + dark_text


if __name__ == "__main__":
    print(read_image("test.png"))