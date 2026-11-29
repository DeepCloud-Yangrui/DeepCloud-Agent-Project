from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import ChatThread


class ChatThreadRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, chat_thread: ChatThread):
        self.session.add(chat_thread)

    async def list_by_user_id(self, user_id: int):
        # 1.根据user_id查询会话
        threads = await self.session.scalars(
            select(ChatThread).where(ChatThread.user_id == user_id)
            .order_by(ChatThread.created_at.desc(),
                      ChatThread.updated_at.desc())
        )
        # 2.返回会话列表
        return threads.all()
