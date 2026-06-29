import sqlite3

DB_NAME = "chat_history.db"


# =====================================================
# CREATE CHAT
# =====================================================

def create_chat(title):

    conn = sqlite3.connect(
        DB_NAME
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(title)
        VALUES(?)
        """,
        (title,)
    )

    chat_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return chat_id


# =====================================================
# SAVE MESSAGE
# =====================================================

def save_message(
    chat_id,
    role,
    content
):

    conn = sqlite3.connect(
        DB_NAME
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO messages
        (
            chat_id,
            role,
            content
        )
        VALUES(?,?,?)
        """,
        (
            chat_id,
            role,
            content
        )
    )

    conn.commit()

    conn.close()


# =====================================================
# GET ALL CHATS
# =====================================================

def get_all_chats():

    conn = sqlite3.connect(
        DB_NAME
    )

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
    id,
    title,
    created_at
FROM chats
ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return [
        dict(row)
        for row in rows
    ]


# =====================================================
# GET CHAT MESSAGES
# =====================================================

def get_chat_messages(
    chat_id
):

    conn = sqlite3.connect(
        DB_NAME
    )

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM messages
        WHERE chat_id = ?
        ORDER BY id ASC
        """,
        (chat_id,)
    )

    rows = cursor.fetchall()

    conn.close()

    return [
        dict(row)
        for row in rows
    ]

# =====================================================
# Delete CHAT MESSAGES
# =====================================================


def delete_chat(chat_id):

    conn = sqlite3.connect(
        DB_NAME
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM messages
        WHERE chat_id = ?
        """,
        (chat_id,)
    )

    cursor.execute(
        """
        DELETE FROM chats
        WHERE id = ?
        """,
        (chat_id,)
    )

    conn.commit()

    conn.close()