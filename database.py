import sqlite3
import os

# --- PRODUCTION CONFIGURATION ---
# Use Render's persistent disk directory if available, otherwise use the current directory
DATA_DIR = os.environ.get('RENDER_DATA_DIR', os.path.abspath(os.path.dirname(__file__)))

DATABASE = os.path.join(DATA_DIR, 'topics.db')
UPLOAD_FOLDER = os.path.join(DATA_DIR, 'uploads')
THUMBNAIL_FOLDER = os.path.join(UPLOAD_FOLDER, 'thumbnails')
# --- END PRODUCTION CONFIGURATION ---

def init_db():
    print(f"Initializing database at: {DATABASE}")
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(THUMBNAIL_FOLDER, exist_ok=True)

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Create major_topics table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS major_topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Create topics table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            major_topic_id INTEGER,
            created_at DATETIME NOT NULL,
            updated_at DATETIME NOT NULL,
            FOREIGN KEY (major_topic_id) REFERENCES major_topics(id)
        )
    """)

    # Create resources table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            path_or_url TEXT NOT NULL,
            description TEXT,
            thumbnail_path TEXT,
            youtube_video_id TEXT,
            preview_image_url TEXT,
            created_at DATETIME NOT NULL,
            FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE
        )
    """)
    conn.commit()
    conn.close()
    print("Database initialization complete.")

if __name__ == '__main__':
    init_db()