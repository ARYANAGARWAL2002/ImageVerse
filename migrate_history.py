import sqlite3


conn = sqlite3.connect("user_history.db")
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS history_v2 (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        feature_used TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        caption TEXT,
        ocr_text TEXT,
        original_size INTEGER,
        compressed_size INTEGER
    )
""")

existing_columns = [row[1] for row in cursor.execute("PRAGMA table_info(history)").fetchall()]
columns_to_copy = [col for col in existing_columns if col in ['username', 'feature_used', 'timestamp', 'caption']]
columns_str = ", ".join(columns_to_copy)

cursor.execute(f"""
    INSERT INTO history_v2 ({columns_str})
    SELECT {columns_str} FROM history
""")


cursor.execute("DROP TABLE history")


cursor.execute("ALTER TABLE history_v2 RENAME TO history")

conn.commit()
conn.close()

print("✅ Migration complete! `history` table updated.")
