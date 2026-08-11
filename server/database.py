import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "dataBase", "dataBase.db")

CREATE_TABLES_SQL = """
-- 科目表
CREATE TABLE IF NOT EXISTS subject (
    id VARCHAR(32) NOT NULL PRIMARY KEY UNIQUE,  -- 主键ID
    name VARCHAR(32) NOT NULL,  -- 科目名称
    status INTEGER NOT NULL DEFAULT 1,  -- 状态：0=已删除, 1=正常
    create_time INTEGER NOT NULL,  -- 创建时间（Unix时间戳）
    update_time INTEGER  -- 修改时间（Unix时间戳，允许为空）
);
"""


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_db()
    conn.executescript(CREATE_TABLES_SQL)
    conn.commit()
    conn.close()
