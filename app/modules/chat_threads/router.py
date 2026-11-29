from ...infra.database import get_session

from typing import Annotated

from fastapi import APIRouter, Depends, Header
from .schemas import *
from .service import *

router = APIRouter(prefix="/api/v1/chat-threads", tags=["会话管理接口"])


def get_service(session: AsyncSession = Depends(get_session)):
    return ChatThreadService(session)


@router.post("", response_model=ChatThreadResponse)
async def create_chat_thread(
        request: ChatThreadCreate,
        user_id: Annotated[int, Header(alias="x-user-id")],  # 这里x-user-id是请求头中的字段,不区分大小写
        service: ChatThreadService = Depends(get_service),

):
    # .返回结果
    return await service.add(user_id, request.title)

@router.get("",response_model=list[ChatThreadResponse])
async def list_by_user(
        user_id: Annotated[int, Header(alias="x-user-id")],  # 这里x-user-id是请求头中的字段,不区分大小写
        service: ChatThreadService = Depends(get_service),
):
    return await service.list_by_user_id(user_id)