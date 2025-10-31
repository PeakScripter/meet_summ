from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import asyncio
import json
from meeting_summarizer import MeetingSummarizer
from config import Config

app = FastAPI(title="Meeting Summarizer API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global meeting summarizer instance
meeting_summarizer = MeetingSummarizer()
active_connections: List[WebSocket] = []

class MeetingStartRequest(BaseModel):
    meeting_id: Optional[str] = None

class MeetingExportRequest(BaseModel):
    format: str = "json"

class ActionItem(BaseModel):
    task: str
    owner: Optional[str] = None
    due_date: Optional[str] = None
    priority: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "Meeting Summarizer API", "version": "1.0.0"}

@app.post("/meeting/start")
async def start_meeting(request: MeetingStartRequest):
    """
    Start a new meeting session
    """
    try:
        result = await meeting_summarizer.start_meeting(request.meeting_id)
        await broadcast_update({"type": "meeting_started", "data": result})
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/meeting/stop")
async def stop_meeting():
    """
    Stop the current meeting and generate final summary
    """
    try:
        result = await meeting_summarizer.stop_meeting()
        await broadcast_update({"type": "meeting_stopped", "data": result})
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/meeting/status")
async def get_meeting_status():
    """
    Get current meeting status
    """
    try:
        return await meeting_summarizer.get_meeting_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/meeting/data")
async def get_meeting_data():
    """
    Get current meeting data
    """
    try:
        return meeting_summarizer.meeting_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/meeting/export")
async def export_meeting_data(request: MeetingExportRequest):
    """
    Export meeting data in specified format
    """
    try:
        data = await meeting_summarizer.export_meeting_data(request.format)
        return {"data": data, "format": request.format}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/meeting/action-items")
async def add_action_item(action_item: ActionItem):
    """
    Manually add an action item
    """
    try:
        meeting_summarizer.meeting_data['action_items'].append(action_item.dict())
        await broadcast_update({
            "type": "action_item_added", 
            "data": action_item.dict()
        })
        return {"message": "Action item added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time updates
    """
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        while True:
            # Keep connection alive and send periodic updates
            await asyncio.sleep(30)
            if meeting_summarizer.is_recording:
                status = await meeting_summarizer.get_meeting_status()
                await websocket.send_json({
                    "type": "status_update",
                    "data": status
                })
    except WebSocketDisconnect:
        active_connections.remove(websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        if websocket in active_connections:
            active_connections.remove(websocket)

async def broadcast_update(message: Dict[str, Any]):
    """
    Broadcast update to all connected WebSocket clients
    """
    if not active_connections:
        return
    
    message_json = json.dumps(message)
    disconnected = []
    
    for connection in active_connections:
        try:
            await connection.send_text(message_json)
        except:
            disconnected.append(connection)
    
    # Remove disconnected connections
    for connection in disconnected:
        if connection in active_connections:
            active_connections.remove(connection)

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "timestamp": asyncio.get_event_loop().time()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)
