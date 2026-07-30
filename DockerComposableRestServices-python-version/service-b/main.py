"""
Service B - Secondary REST service that receives and processes encrypted messages.

This FastAPI application provides endpoints for receiving encrypted messages
from Service A and other services, decrypting them using AES-256-GCM encryption.
"""

import sys
import os
from datetime import datetime
from pathlib import Path
from typing import Optional
import uvicorn

# Add the shared module to the Python path
sys.path.append(str(Path(__file__).parent.parent))

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from shared.encryption import EncryptionUtil
from shared.models import (
    EncryptedMessage, 
    MessageResponse, 
    HealthResponse, 
    BroadcastMessage,
    LastMessageResponse
)
from services import MessageProcessingService

# Application configuration
app = FastAPI(
    title="Service B - Message Receiver",
    description="Secondary service for receiving and processing encrypted messages",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Service configuration
SERVICE_NAME = "service-b"
SERVICE_PORT = int(os.getenv("SERVICE_PORT", "8081"))

# Global variables for tracking
start_time = datetime.now()
message_processor = MessageProcessingService()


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


@app.post("/api/v1/receive-message", response_model=MessageResponse)
async def receive_message(encrypted_message: EncryptedMessage):
    """
    Receive and process an encrypted message from Service A.
    
    This endpoint decrypts the received message using AES-256-GCM encryption
    and stores it for processing.
    
    Args:
        encrypted_message (EncryptedMessage): The encrypted message from Service A
        
    Returns:
        MessageResponse: Response indicating success or failure
        
    Raises:
        HTTPException: If decryption or processing fails
    """
    try:
        # Decrypt the message
        decrypted_content = EncryptionUtil.decrypt(encrypted_message.encrypted_content)
        
        # Process the message
        result = await message_processor.process_message(
            content=decrypted_content,
            sender=encrypted_message.sender,
            timestamp=encrypted_message.timestamp,
            message_type=encrypted_message.message_type
        )
        
        if result["success"]:
            return MessageResponse(
                success=True,
                message=f"Message received and processed successfully",
                timestamp=datetime.now(),
                data={
                    "decrypted_content": decrypted_content,
                    "sender": encrypted_message.sender,
                    "processed_at": result["processed_at"]
                }
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to process message: {result['message']}"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing encrypted message: {str(e)}"
        )


@app.post("/api/v1/broadcast", response_model=MessageResponse)
async def receive_broadcast(broadcast_message: BroadcastMessage):
    """
    Receive and process an encrypted broadcast message.
    
    This endpoint decrypts the received broadcast message and processes it
    with special handling for broadcast-type messages.
    
    Args:
        broadcast_message (BroadcastMessage): The encrypted broadcast message
        
    Returns:
        MessageResponse: Response indicating success or failure
        
    Raises:
        HTTPException: If decryption or processing fails
    """
    try:
        # Decrypt the broadcast content
        decrypted_content = EncryptionUtil.decrypt(broadcast_message.encrypted_content)
        
        # Process the broadcast
        result = await message_processor.process_broadcast(
            content=decrypted_content,
            sender=broadcast_message.sender,
            timestamp=broadcast_message.timestamp,
            broadcast_type=broadcast_message.broadcast_type,
            priority=broadcast_message.priority
        )
        
        if result["success"]:
            return MessageResponse(
                success=True,
                message=f"Broadcast received and processed successfully",
                timestamp=datetime.now(),
                data={
                    "decrypted_content": decrypted_content,
                    "sender": broadcast_message.sender,
                    "broadcast_type": broadcast_message.broadcast_type,
                    "priority": broadcast_message.priority,
                    "processed_at": result["processed_at"]
                }
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to process broadcast: {result['message']}"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing encrypted broadcast: {str(e)}"
        )


@app.get("/api/v1/last-message", response_model=LastMessageResponse)
async def get_last_message():
    """
    Get the last processed message.
    
    Returns:
        LastMessageResponse: Information about the last processed message
    """
    try:
        last_message = message_processor.get_last_message()
        
        return LastMessageResponse(
            has_message=last_message is not None,
            message=last_message.get("content") if last_message else None,
            timestamp=last_message.get("timestamp") if last_message else None,
            sender=last_message.get("sender") if last_message else None,
            message_type=last_message.get("message_type") if last_message else None
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving last message: {str(e)}"
        )


@app.get("/api/v1/messages/count")
async def get_message_count():
    """
    Get the total count of processed messages.
    
    Returns:
        dict: Message count statistics
    """
    try:
        stats = message_processor.get_statistics()
        
        return {
            "total_messages": stats["total_messages"],
            "total_broadcasts": stats["total_broadcasts"],
            "last_message_time": stats["last_message_time"],
            "service_start_time": start_time.isoformat()
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving message statistics: {str(e)}"
        )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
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
    print(f"Starting Service B on port {SERVICE_PORT}")
    print(f"Health check: http://localhost:{SERVICE_PORT}/api/v1/health")
    print(f"API docs: http://localhost:{SERVICE_PORT}/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=SERVICE_PORT,
        reload=True,
        log_level="info"
    )
