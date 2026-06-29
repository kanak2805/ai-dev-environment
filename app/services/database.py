import sqlite3

DB_NAME = "chat_history.db"


# =====================================================
# CONNECTION
# =====================================================

def get_connection():

    conn = sqlite3.connect(
        DB_NAME
    )

    conn.row_factory = sqlite3.Row

    return conn


# =====================================================
# DATABASE INIT
# =====================================================

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    # Chats Table

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS chats (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP

        )
        """
    )

    # Messages Table

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            chat_id INTEGER NOT NULL,

            role TEXT NOT NULL,

            content TEXT NOT NULL,

            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(chat_id)
            REFERENCES chats(id)

        )
        """
    )

    conn.commit()

    conn.close()