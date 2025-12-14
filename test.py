import sqlite3
conn = sqlite3.connect("user_history.db")
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM history WHERE feature_used = 'Image Compression'")
print("Compression entries:", cursor.fetchone()[0])
conn.close()
