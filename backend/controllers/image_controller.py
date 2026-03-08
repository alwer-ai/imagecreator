from ai_model.generate_image import generate_image
from config.settings import STORAGE_PATH
from config.database import get_connection

def generate(prompt,user_id):

    filename = generate_image(prompt, STORAGE_PATH)

    conn = get_connection()

    conn.execute(
        "INSERT INTO images(user_id,prompt,image_path) VALUES (?,?,?)",
        (user_id,prompt,filename)
    )

    conn.commit()

    return filename