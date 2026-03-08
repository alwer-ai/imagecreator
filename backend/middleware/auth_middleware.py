from flask import request

def check_auth():

    token = request.headers.get("Authorization")

    if not token:
        return False

    return True 