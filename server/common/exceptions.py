from fastapi import Request
from fastapi.responses import JSONResponse
from common.response import error, Code


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    全局异常处理器，捕获未处理异常并返回统一格式响应

    :param request: 当前请求对象
    :param exc: 捕获到的异常
    :return: JSONResponse 包含 ApiResponse 格式的错误信息
    """
    return JSONResponse(
        status_code=200,
        content=error(code=Code.SERVER_ERROR, message=str(exc)).model_dump(),
    )


async def sqlite_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    """
    SQLite 异常处理器，捕获数据库操作异常

    :param request: 当前请求对象
    :param exc: 捕获到的 sqlite3 异常
    :return: JSONResponse 包含 ApiResponse 格式的错误信息
    """
    return JSONResponse(
        status_code=200,
        content=error(code=Code.SERVER_ERROR, message=f"数据库操作失败: {exc}").model_dump(),
    )
