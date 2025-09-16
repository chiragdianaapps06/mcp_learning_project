# import asyncpg
# from mcp_project.config import POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PORT

# pool: asyncpg.pool.Pool | None = None  # optional type hint

# async def init_db_pool():
#     global pool
#     pool = await asyncpg.create_pool(
#         user=POSTGRES_USER,
#         password=POSTGRES_PASSWORD,
#         database=POSTGRES_DB,
#         host=POSTGRES_HOST,
#         port=POSTGRES_PORT
#     )


import asyncpg
from mcp_project.config import (
    POSTGRES_USER,
    POSTGRES_PASSWORD,
    POSTGRES_DB,
    POSTGRES_HOST,
    POSTGRES_PORT,
)

_pool: asyncpg.Pool | None = None

async def init_db_pool():
    global _pool
    _pool = await asyncpg.create_pool(
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
        database=POSTGRES_DB,
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
    )

async def get_pool() -> asyncpg.Pool:
    if _pool is None:
        raise RuntimeError("Database pool is not initialized.")
    return _pool

async def close_pool():
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None
