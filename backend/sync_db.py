import os, sys
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app
from extensions import db
import sqlalchemy as sa

app = create_app()
with app.app_context():
    print("Connecting to database...")
    engine = db.engine
    
    with engine.connect() as conn:
        print("Checking/Adding missing columns to 'users' table...")
        # List of columns to add
        new_columns = [
            ("full_name", "VARCHAR(100)"),
            ("phone", "VARCHAR(20)"),
            ("bio", "TEXT"),
            ("avatar_url", "VARCHAR(300)")
        ]
        
        for col_name, col_type in new_columns:
            try:
                # Using a nested try to avoid failure if column already exists
                conn.execute(sa.text(f"ALTER TABLE users ADD COLUMN {col_name} {col_type}"))
                conn.commit()
                print(f"✅ Added column: {col_name}")
            except Exception as e:
                print(f"ℹ️ Skipping {col_name} (likely already exists)")
    
    # Also ensure any other missing tables are created
    db.create_all()
    print("\n🎉 Database sync complete!")
