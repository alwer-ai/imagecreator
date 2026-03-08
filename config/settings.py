import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

APP_NAME = "AI Image Generator"

PORT = 5000

STORAGE_PATH = os.path.join(BASE_DIR, "storage", "generated")

THUMBNAIL_PATH = os.path.join(BASE_DIR, "storage", "thumbnails")

MODEL_PATH = os.path.join(BASE_DIR, "ai_model")

SECRET_KEY = "super_secret_key_123"