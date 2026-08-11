from typing import Any, Generic, TypeVar, Optional
from pydantic import BaseModel
from enum import IntEnum

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """
    统一响应模型，与前端的 ApiResponse<T> 结构一致

    :cvar code: 状态码
    :cvar message: 响应消息
    :cvar data: 响应数据
    """

    code: int = 200
    message: str = "成功"
    data: Optional[T] = None


class Code(IntEnum):
    """
    API 状态码枚举

    :cvar SUCCESS: 请求成功
    :cvar PARAM_ERROR: 参数错误
    :cvar NOT_FOUND: 资源不存在
    :cvar SERVER_ERROR: 服务器内部错误
    """

    SUCCESS = 200
    PARAM_ERROR = 400
    NOT_FOUND = 404
    SERVER_ERROR = 500


def success(
    data: Any = None,
    message: str = "成功",
    code: Code = Code.SUCCESS,
) -> ApiResponse:
    """
    构建成功响应

    :param data: 响应数据，默认 None
    :param message: 响应消息，默认 "成功"
    :param code: 状态码，默认 200
    :return: ApiResponse 实例，由 FastAPI response_model 完成序列化
    """
    return ApiResponse(code=code, message=message, data=data)


def error(
    code: Code = Code.SERVER_ERROR,
    message: str = "服务器内部错误",
    data: Any = None,
) -> ApiResponse:
    """
    构建错误响应

    :param code: 错误状态码
    :param message: 错误消息
    :param data: 附加数据，默认 None
    :return: ApiResponse 实例，由 FastAPI response_model 完成序列化
    """
    return ApiResponse(code=code, message=message, data=data)
