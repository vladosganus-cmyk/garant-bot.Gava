import aiosqlite

DB_NAME = "bot.db"


async def init_db():
    db = await aiosqlite.connect(DB_NAME)

    await db.execute("""
    CREATE TABLE IF NOT EXISTS users(
        telegram_id INTEGER PRIMARY KEY,
        username TEXT,
        rub REAL DEFAULT 0,
        uah REAL DEFAULT 0,
        ton REAL DEFAULT 0,
        stars INTEGER DEFAULT 0
    )
    """)

    await db.execute("""
    CREATE TABLE IF NOT EXISTS deals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        seller_id INTEGER,
        buyer_id INTEGER,
        title TEXT,
        amount REAL,
        currency TEXT,
        status TEXT
    )
    """)

    await db.commit()
    return db