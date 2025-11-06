from app import db
from sqlalchemy import text

# Add conversation_id to chat table if missing
try:
    db.session.execute(text("ALTER TABLE chat ADD COLUMN conversation_id INTEGER DEFAULT 1;"))
    db.session.commit()
    print("✅ conversation_id column added successfully!")
except Exception as e:
    print("⚠️ Might already exist or issue:", e)
