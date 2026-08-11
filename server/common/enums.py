from enum import IntEnum


class EnumStatus(IntEnum):
    """
    全局状态枚举

    对应前端 src/types/index.ts 中的 EnumStatus，
    用于标记业务对象的生命周期状态。

    :cvar DELETED: 已删除（逻辑删除标记）
    :cvar NORMAL: 正常状态
    """

    DELETED = 0
    NORMAL = 1
