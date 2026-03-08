from config.database import get_connection
from config.security import hash_password

def register_user(username,email,password):

    conn = get_connection()

    hashed = hash_password(password)

    conn.execute(
        "INSERT INTO users(username,email,password) VALUES (?,?,?)",
        (username,email,hashed)
    )

    conn.commit()

    return {"message":"user created"}