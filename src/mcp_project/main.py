# from fastapi import FastAPI
# from mcp_project.database import init_db_pool
# from mcp_project.routers import executor_router

# app = FastAPI(title="MDP Server")
# app.include_router(executor_router.router)

# @app.on_event("startup")
# async def startup():
#     await init_db_pool()


# from fastapi import FastAPI
# from contextlib import asynccontextmanager
# from mcp_project.database import init_db_pool, pool
# from mcp_project.routers import executor_router

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # Startup
#     await init_db_pool()
#     yield
#     # Shutdown
#     if pool is not None:
#         await pool.close()

# app = FastAPI(title="MCP Server", lifespan=lifespan)

# app.include_router(executor_router.router)



from fastapi import FastAPI
from contextlib import asynccontextmanager
from mcp_project.database import init_db_pool, close_pool
from mcp_project.routers import executor_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db_pool()
    yield
    await close_pool()

app = FastAPI(title="MCP Server", lifespan=lifespan)

app.include_router(executor_router.router)
