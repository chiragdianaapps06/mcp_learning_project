from fastapi import APIRouter, HTTPException
from mcp_project.schemas import QueryRequest
from mcp_project.services import sql_generators, query_executors

router = APIRouter()

# @router.post("/query")
# async def query_db(req: QueryRequest):
#     try:
#         schema = await query_executors.get_schema()
#         sql = await sql_generators.generate_sql(req.question, schema)
#         results = await query_executors.execute_sql(sql)
#         return {"sql": sql, "results": results}
#     except ValueError as e:
#         raise HTTPException(status_code=400, detail=str(e))
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Server Error: {str(e)}")


import logging

# @router.post("/query")
# async def query_db(req: QueryRequest):
#     try:
#         schema = await query_executors.get_schema()
#         print(f"Schema: {schema}")
#         sql = await sql_generators.generate_sql(req.question, schema)
#         print(f"Generated SQL: {sql}")
#         results = await query_executors.execute_sql(sql)
#         print(f"Results: {results}")
#         return {"sql": sql, "results": results}
#     except ValueError as e:
#         logging.error(f"ValueError: {e}")
#         raise HTTPException(status_code=400, detail=str(e))
#     except Exception as e:
#         logging.exception("Server Error")
#         raise HTTPException(status_code=500, detail=f"Server Error: {str(e)}")




from fastapi import APIRouter, HTTPException
from mcp_project.schemas import QueryRequest
from mcp_project.services import query_executors
from mcp_project.services.sql_generators import generate_sql

router = APIRouter()




@router.post("/query")
async def query_db(request: QueryRequest):
    try:
        # 1. Fetch DB schema
        schema = await query_executors.get_schema()


        print(f"Schema: {schema}")
        # 2. Convert English → SQL
        sql = await generate_sql(request.question, schema)
        print(f"Generated SQL: {sql}")
    

        # 3. Run query
        rows = await query_executors.execute_sql(sql)
        print(f"Results: {rows}")
        return {
            "sql": sql,
            "row_count": len(rows),
            "data": rows,
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))




