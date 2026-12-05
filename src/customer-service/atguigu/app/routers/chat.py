from typing import Annotated

from fastapi import APIRouter, Header

from atguigu.app.dependencies import ConversationServiceDep, get_auth_service
from atguigu.app.schemas.conversation import CurrentConversationResponse, ConversationDetailResponse

router = APIRouter(prefix="/api/v1", tags=["聊天会话路由"])


@router.post("/conversations/current", response_model=CurrentConversationResponse)
async def get_current_conversation(
        conversation_service: ConversationServiceDep,
        authorization: Annotated[str | None, Header()] = None
):
    authorized_user = get_auth_service().get_authorized_user(authorization, "customer")
    return await conversation_service.get_current_conversation(authorized_user.user_id)


@router.get("/conversations/{conversation_id}", response_model=ConversationDetailResponse)
async def get_conversation_detail(
        conversation_id: str,
        conversation_service: ConversationServiceDep,
        authorization: Annotated[str | None, Header()] = None
):
    authorized_user = get_auth_service().get_authorized_user(authorization, "agent", "admin")
    return await conversation_service.get_conversation_detail(conversation_id)
