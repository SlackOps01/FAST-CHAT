from fastapi import APIRouter, WebSocket, WebSocketDisconnect, WebSocketException
from typing import Dict
from ..oauth2 import verify_access_token
from ..schemas import TokenData
from fastapi import HTTPException, status


router = APIRouter(
    prefix='/ws',
    tags=['ws']
)

active_connections: Dict[str, WebSocket] = {}

credential_exception =  HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid cred",
                headers={
                    "WWW-Authenticate":"Bearer"
                }
            )

@router.websocket("/chat")
async def send_dm(ws: WebSocket):
    await ws.accept()
    token = ws.query_params.get("token")

    try:
        token_data = verify_access_token(
            token,
            credential_exception=credential_exception
        )

    except HTTPException:
        await ws.close(code=1008)
        return


    username = token_data.username
    active_connections[username] = ws
    print(f"{username} connected!")

    try:
        while True:
            data: dict = await ws.receive_json()
            message = data.get('message')
            recipient = data.get("recipient")

            if recipient in active_connections:
                await active_connections[recipient].send_json({
                    "sender": username,
                    "message": message
                })
            else:
                await ws.send_json({
                    "message": "user not connected!"
                })
    
    except WebSocketDisconnect:
        del active_connections[username]
        print(f"{username} disconnected!")
