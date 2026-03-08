import uuid
from PIL import Image
import os

def generate_image(prompt, output_folder):

    filename = f"{uuid.uuid4()}.png"

    path = os.path.join(output_folder, filename)

    img = Image.new("RGB", (512,512), color=(73,109,137))
    img.save(path)

    return filename