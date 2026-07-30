"""
Service A - Primary REST service that encrypts and sends messages to Service B.

This FastAPI application provides endpoints for sending encrypted messages
and broadcasting to Service B using AES-256-GCM encryption.
"""

import sys
import os
from datetime import datetime
from pathlib import Path
import asyncio
import uvicorn

# Add the shared module to the Python path
sys.path.append(str(Path(__file__).parent.parent))

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
import httpx

from shared.encryption import EncryptionUtil
from shared.models import (
    EncryptedMessage, 
    MessageResponse, 
    HealthResponse, 
    BroadcastMessage
)
from services import MessageService

# Application configuration
app = FastAPI(
    title="Service A - Message Sender",
    description="Primary service for encrypting and sending messages to Service B",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Service configuration
SERVICE_B_URL = os.getenv("SERVICE_B_URL", "http://service-b:8081")
SERVICE_NAME = "service-a"
SERVICE_PORT = int(os.getenv("SERVICE_PORT", "8080"))

# Global variables for tracking
start_time = datetime.now()
message_service = MessageService(SERVICE_B_URL)


@app.get("/api/v1/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint to verify service status.
    
    Returns:
        HealthResponse: Service health information
    """
    uptime = str(datetime.now() - start_time)
    
    return HealthResponse(
        status="UP",
        service=SERVICE_NAME,
        timestamp=datetime.now(),
        version="1.0.0",
        uptime=uptime
    )


@app.post("/api/v1/send-message", response_model=MessageResponse)
async def send_message(message: str = Query(..., description="The message to send")):
    """
    Send an encrypted message to Service B.
    
    This endpoint encrypts the provided message using AES-256-GCM encryption
    and sends it to Service B's receive-message endpoint.
    
    Args:
        message (str): The plain text message to encrypt and send
        
    Returns:
        MessageResponse: Response indicating success or failure
        
    Raises:
        HTTPException: If encryption or sending fails
    """
    try:
        # Encrypt the message
        encrypted_content = EncryptionUtil.encrypt(message)
        
        # Create encrypted message object
        encrypted_message = EncryptedMessage(
            encrypted_content=encrypted_content,
            timestamp=datetime.now(),
            sender=SERVICE_NAME,
            message_type="MESSAGE"
        )
        
        # Send to Service B
        response = await message_service.send_to_service_b(
            "/api/v1/receive-message",
            encrypted_message.model_dump(mode='json')
        )
        
        if response.get("success", False):
            return MessageResponse(
                success=True,
                message=f"Message '{message}' encrypted and sent successfully",
                timestamp=datetime.now(),
                data={"original_message": message, "encrypted": True}
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to send message to Service B: {response.get('message', 'Unknown error')}"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing message: {str(e)}"
        )


@app.post("/api/v1/broadcast", response_model=MessageResponse)
async def broadcast_message(message: str = Query(..., description="The broadcast message to send")):
    """
    Send an encrypted broadcast message to Service B.
    
    This endpoint encrypts the provided message and sends it as a broadcast
    to Service B's broadcast endpoint.
    
    Args:
        message (str): The plain text broadcast message
        
    Returns:
        MessageResponse: Response indicating success or failure
        
    Raises:
        HTTPException: If encryption or broadcasting fails
    """
    try:
        # Encrypt the broadcast message
        encrypted_content = EncryptionUtil.encrypt(message)
        
        # Create broadcast message object
        broadcast_message = BroadcastMessage(
            encrypted_content=encrypted_content,
            timestamp=datetime.now(),
            sender=SERVICE_NAME,
            broadcast_type="GENERAL",
            priority="NORMAL"
        )
        
        # Send broadcast to Service B
        response = await message_service.send_to_service_b(
            "/api/v1/broadcast",
            broadcast_message.model_dump(mode='json')
        )
        
        if response.get("success", False):
            return MessageResponse(
                success=True,
                message=f"Broadcast '{message}' encrypted and sent successfully",
                timestamp=datetime.now(),
                data={"original_message": message, "broadcast": True}
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to send broadcast to Service B: {response.get('message', 'Unknown error')}"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing broadcast: {str(e)}"
        )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Global exception handler for unhandled exceptions.
    """
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": f"Internal server error: {str(exc)}",
            "timestamp": datetime.now().isoformat()
        }
    )


if __name__ == "__main__":
    print(f"Starting Service A on port {SERVICE_PORT}")
    print(f"Service B URL: {SERVICE_B_URL}")
    print(f"Health check: http://localhost:{SERVICE_PORT}/api/v1/health")
    print(f"API docs: http://localhost:{SERVICE_PORT}/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=SERVICE_PORT,
        reload=True,
        log_level="info"
    )
