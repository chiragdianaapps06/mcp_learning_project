# from mcp_project.database import pool
# import asyncpg


# async def get_pool():
#     if pool is None:
#         raise RuntimeError("Database pool is not initialized.")
#     return pool

# async def get_schema() -> dict:
#     query = """
#     SELECT table_name, column_name, data_type
#     FROM information_schema.columns
#     WHERE table_schema = 'public';
#     """
#     async with pool.acquire() as conn:
#         rows = await conn.fetch(query)
#     schema = {}
#     for r in rows:
#         schema.setdefault(r["table_name"], []).append((r["column_name"], r["data_type"]))
#     return schema

# async def execute_sql(sql: str) -> list:
#     # Safety: Only allow SELECT
#     if not sql.lower().startswith("select"):
#         raise ValueError("Only SELECT queries are allowed.")
#     async with pool.acquire() as conn:
#         rows = await conn.fetch(sql)
#         return [dict(r) for r in rows]



from mcp_project.database import get_pool

async def get_schema() -> dict:
    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public';
    """
    db = await get_pool()
    async with db.acquire() as conn:
        rows = await conn.fetch(query)
    schema = {}
    for r in rows:
        schema.setdefault(r["table_name"], []).append((r["column_name"], r["data_type"]))
    return schema

# async def execute_sql(sql: str) -> list:
#     if not sql.lower().startswith("select"):
#         raise ValueError("Only SELECT queries are allowed.")
#     db = await get_pool()
#     async with db.acquire() as conn:
#         rows = await conn.fetch(sql)
#         return [dict(r) for r in rows]

# import sqlparse

# async def execute_sql(sql: str) -> list:
#     """Run only safe single SELECT queries."""
#     # Normalize SQL
#     sql = sql.strip().rstrip(";")

#     # Reject multiple statements
#     statements = sqlparse.split(sql)
#     if len(statements) != 1:
#         raise ValueError("Only one SELECT statement is allowed.")

#     # Validate SELECT
#     if not statements[0].strip().lower().startswith("select"):
#         raise ValueError("Only SELECT queries are allowed.")

#     db = await get_pool()
#     async with db.acquire() as conn:
#         rows = await conn.fetch(statements[0])
#         return [dict(r) for r in rows]


import sqlparse

# async def execute_sql(sql: str) -> list:
#     """Run only safe SELECT queries."""
#     sql = sql.strip().rstrip(";")

#     # Parse SQL and ensure first statement is SELECT
#     statements = sqlparse.split(sql)
#     if len(statements) != 1:
#         raise ValueError("Only one query is allowed.")

#     parsed = sqlparse.parse(statements[0])[0]
#     if parsed.get_type().lower() != "select":
#         raise ValueError("Only SELECT queries are allowed.")

#     db = await get_pool()
#     async with db.acquire() as conn:
#         rows = await conn.fetch(sql)
#         return [dict(r) for r in rows]

import re
import sqlparse

def clean_sql(sql: str) -> str:
    # Remove markdown fences
    sql = re.sub(r"```.*?```", "", sql, flags=re.DOTALL).strip()
    
    # Remove SQL comments
    sql = re.sub(r"--.*?$", "", sql, flags=re.MULTILINE).strip()
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL).strip()
    
    # Remove trailing semicolon
    sql = sql.rstrip(";").strip()
    return sql


async def execute_sql(sql: str) -> list:
    """Run only safe SELECT queries."""
    sql = clean_sql(sql)

    statements = sqlparse.split(sql)
    if len(statements) != 1:
        raise ValueError("Only one query is allowed.")

    parsed = sqlparse.parse(statements[0])[0]
    if parsed.get_type().lower() != "select":
        raise ValueError("Only SELECT queries are allowed.")

    db = await get_pool()
    async with db.acquire() as conn:
        rows = await conn.fetch(sql)
        return [dict(r) for r in rows]
