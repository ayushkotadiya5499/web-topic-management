import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, g, send_from_directory
from werkzeug.utils import secure_filename
import os
import fitz  # PyMuPDF
import re    # For YouTube ID extraction
import requests

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'ca9607829fcd4969c7087bcd9e79accd721cb3377df48524') # Use environment variable for secret key

# --- PRODUCTION CONFIGURATION ---
# Use Render's persistent disk directory if available, otherwise use the current directory
DATA_DIR = os.environ.get('RENDER_DATA_DIR', os.path.abspath(os.path.dirname(__file__)))

DATABASE = os.path.join(DATA_DIR, 'topics.db')
UPLOAD_FOLDER = os.path.join(DATA_DIR, 'uploads')
THUMBNAIL_FOLDER = os.path.join(UPLOAD_FOLDER, 'thumbnails')
# --- END PRODUCTION CONFIGURATION ---

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['THUMBNAIL_FOLDER'] = THUMBNAIL_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf', 'py', 'js', 'html', 'css', 'txt', 'mp4', 'mov', 'avi', 'mkv', 'mp3', 'wav', 'ogg'}

# We no longer need to create folders here, Render's disk is persistent
# for folder in [UPLOAD_FOLDER, THUMBNAIL_FOLDER]:
#     if not os.path.exists(folder):
#         os.makedirs(folder)

# ... The rest of your app.py file remains exactly the same ...