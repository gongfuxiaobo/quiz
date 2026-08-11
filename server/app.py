from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from database import init_db
from routers import subject
from common.exceptions import http_exception_handler, sqlite_exception_handler
from fastapi.exceptions import RequestValidationError
from common.response import error, Code
import sqlite3

init_db()

app = FastAPI()

app.add_exception_handler(Exception, http_exception_handler)
app.add_exception_handler(sqlite3.Error, sqlite_exception_handler)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """请求参数校验失败时返回统一格式，作为未自行处理参数校验的接口的兜底"""
    errors = exc.errors()
    messages = []
    for err in errors:
        field = err.get("loc", ())[-1] if err.get("loc") else "未知参数"
        err_type = err.get("type", "")
        if err_type == "missing":
            messages.append(f"{field}不能为空")
        else:
            messages.append(f"{field}{err.get('msg', '参数错误')}")
    return JSONResponse(
        status_code=200,
        content=error(code=Code.PARAM_ERROR, message=";".join(messages)).model_dump(),
    )


app.include_router(subject.router)
