from typing import Optional
from fastapi import APIRouter, Depends, Body, Query
from database import get_db
from common.response import success, error, Code, ApiResponse
from common.camel_model import CamelModel
from common.enums import EnumStatus
import sqlite3
import uuid
from datetime import datetime

router = APIRouter()


def get_db_conn():
    """
    数据库连接依赖注入生成器

    每次请求创建一个新的 SQLite 连接，请求结束后自动关闭，
    避免连接泄漏。

    :yield: sqlite3.Connection 实例，已配置 row_factory 为 sqlite3.Row
    """
    conn = get_db()
    try:
        yield conn
    finally:
        conn.close()


class SubjectItem(CamelModel):
    """
    学科模型

    :cvar id: 学科ID
    :cvar name: 学科名称
    :cvar status: 状态：0=已删除, 1=正常
    :cvar create_time: 创建时间
    :cvar update_time: 修改时间
    """

    id: str
    name: str
    status: EnumStatus = EnumStatus.NORMAL
    create_time: str = ""
    update_time: str = ""


@router.get("/subject/list", response_model=ApiResponse[list[SubjectItem]])
def list(db=Depends(get_db_conn)):
    """
    获取学科列表

    参数：
        无

    :return: 学科列表数据
    """
    try:
        # 查询所有正常状态的学科
        rows = db.execute(
            "SELECT id, name, status, create_time, update_time FROM subject WHERE status=?",
            (EnumStatus.NORMAL,)
        ).fetchall()

        # 转换时间戳格式并构建响应数据
        items = []
        for row in rows:
            item_dict = dict(row)
            # 将时间戳转换为 "YYYY-MM-DD HH:mm:ss" 格式
            if item_dict.get("create_time"):
                item_dict["create_time"] = datetime.fromtimestamp(
                    item_dict["create_time"]
                ).strftime("%Y-%m-%d %H:%M:%S")
            else:
                item_dict["create_time"] = ""
            if item_dict.get("update_time"):
                item_dict["update_time"] = datetime.fromtimestamp(
                    item_dict["update_time"]
                ).strftime("%Y-%m-%d %H:%M:%S")
            else:
                item_dict["update_time"] = ""
            items.append(SubjectItem(**item_dict))

        return success(data=items)
    except sqlite3.Error as e:
        return error(code=Code.SERVER_ERROR, message=f"查询学科列表失败: {e}")


@router.post("/subject/create")
def create(
    name: Optional[str] = Body(None, embed=True),
    db=Depends(get_db_conn),
):
    """
    新增学科

    参数：
        name: str - 学科名称
    """
    if not name or not name.strip():
        return error(code=Code.PARAM_ERROR, message="学科名称不能为空")
    name = name.strip()
    try:
        # 检查名称是否已存在（仅检查正常状态的记录）
        row = db.execute(
            "SELECT id FROM subject WHERE name = ? AND status = ?", (name, EnumStatus.NORMAL)
        ).fetchone()
        if row:
            return error(code=Code.PARAM_ERROR, message=f"学科名称「{name}」已存在")

        # 生成学科ID和当前时间戳
        subject_id = f"S{uuid.uuid4().hex[:16]}"
        current_timestamp = int(datetime.now().timestamp())

        # 插入新学科记录
        db.execute(
            "INSERT INTO subject (id, name, status, create_time, update_time) VALUES (?, ?, ?, ?, ?)",
            (subject_id, name, EnumStatus.NORMAL, current_timestamp, None),
        )
        db.commit()

        return success()
    except sqlite3.Error as e:
        return error(code=Code.SERVER_ERROR, message=f"新增学科失败: {e}")


@router.put("/subject/update")
def update(
    id: Optional[str] = Body(None, embed=True),
    name: Optional[str] = Body(None, embed=True),
    db=Depends(get_db_conn),
):
    """
    编辑学科

    参数：
        id: str - 学科ID
        name: str - 新的学科名称
    """
    if not id:
        return error(code=Code.PARAM_ERROR, message="学科ID不能为空")
    if not name or not name.strip():
        return error(code=Code.PARAM_ERROR, message="学科名称不能为空")
    name = name.strip()
    try:
        # 查询学科是否存在，并获取当前名称
        row = db.execute(
            "SELECT id, name FROM subject WHERE id = ? AND status = ?", (id, EnumStatus.NORMAL)
        ).fetchone()
        if not row:
            return error(code=Code.NOT_FOUND, message="学科不存在")

        current_name = row["name"]

        # 如果新名称和旧名称相同，直接返回成功（无需更新）
        if name == current_name:
            return success()

        # 检查新名称是否与其他学科重复（仅检查正常状态）
        duplicate = db.execute(
            "SELECT id FROM subject WHERE name = ? AND id != ? AND status = ?", (name, id, EnumStatus.NORMAL)
        ).fetchone()
        if duplicate:
            return error(code=Code.PARAM_ERROR, message=f"学科名称「{name}」已存在")

        # 执行更新操作（更新名称和修改时间）
        db.execute(
            "UPDATE subject SET name=?, update_time=? WHERE id=?",
            (name, int(datetime.now().timestamp()), id),
        )
        db.commit()

        return success()
    except sqlite3.Error as e:
        return error(code=Code.SERVER_ERROR, message=f"编辑学科失败: {e}")


@router.delete("/subject/delete")
def delete(
    id: Optional[str] = Query(None),
    db=Depends(get_db_conn),
):
    """
    删除学科（逻辑删除）

    参数：
        id: str - 学科ID
    """
    if not id:
        return error(code=Code.PARAM_ERROR, message="学科ID不能为空")
    try:
        # 获取当前时间戳
        current_timestamp = int(datetime.now().timestamp())

        # 执行逻辑删除（将status设为0，并记录删除时间）
        # WHERE条件确保只删除正常状态的记录，防止重复删除
        cursor = db.execute(
            "UPDATE subject SET status=?, update_time=? WHERE id=? AND status=?",
            (EnumStatus.DELETED, current_timestamp, id, EnumStatus.NORMAL),
        )
        db.commit()

        # 检查是否有记录被更新（rowcount=0表示学科不存在或已删除）
        if cursor.rowcount == 0:
            return error(code=Code.NOT_FOUND, message="学科不存在")

        return success()
    except sqlite3.Error as e:
        return error(code=Code.SERVER_ERROR, message=f"删除学科失败: {e}")
