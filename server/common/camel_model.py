from pydantic import BaseModel
from pydantic.alias_generators import to_camel


class CamelModel(BaseModel):
    """蛇形 ↔ 驼峰自动转换基类

    请求入参自动将 camelCase 映射为 snake_case 字段，
    响应输出自动将 snake_case 字段转为 camelCase 格式。
    """

    model_config = {
        "alias_generator": to_camel,
        "populate_by_name": True,
    }
