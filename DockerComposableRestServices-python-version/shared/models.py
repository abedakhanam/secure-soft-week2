"""
Shared data models for inter-service communication.

This module contains Pydantic models that define the structure of messages
exchanged between the microservices.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class EncryptedMessage(BaseModel):
    """
    Model representing an encrypted message sent between services.
    
    This corresponds to the EncryptedMessage class in the Java version.
    """
    encrypted_content: str = Field(..., description="Base64-encoded encrypted message content")
    timestamp: datetime = Field(default_factory=datetime.now, description="Message timestamp")
    sender: str = Field(..., description="Identifier of the sending service")
    message_type: str = Field(default="MESSAGE", description="Type of message (MESSAGE, BROADCAST, etc.)")
    
    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class MessageRequest(BaseModel):
    """
    Model for message requests from external clients.
    """
    message: str = Field(..., min_length=1, description="The message content to send")
    sender: Optional[str] = Field(default="service-a", description="Identifier of the sender")


class MessageResponse(BaseModel):
    """
    Model for message responses.
    """
    success: bool = Field(..., description="Whether the operation was successful")
    message: str = Field(..., description="Response message or error description")
    timestamp: datetime = Field(default_factory=datetime.now, description="Response timestamp")
    data: Optional[dict] = Field(default=None, description="Additional response data")
    
    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class HealthResponse(BaseModel):
    """
    Model for health check responses.
    """
    status: str = Field(..., description="Health status (UP, DOWN)")
    service: str = Field(..., description="Service identifier")
    timestamp: datetime = Field(default_factory=datetime.now, description="Health check timestamp")
    version: str = Field(default="1.0.0", description="Service version")
    uptime: Optional[str] = Field(default=None, description="Service uptime")
    
    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class BroadcastMessage(BaseModel):
    """
    Model for broadcast messages.
    """
    encrypted_content: str = Field(..., description="Base64-encoded encrypted broadcast content")
    timestamp: datetime = Field(default_factory=datetime.now, description="Broadcast timestamp")
    sender: str = Field(..., description="Identifier of the broadcasting service")
    broadcast_type: str = Field(default="GENERAL", description="Type of broadcast")
    priority: str = Field(default="NORMAL", description="Message priority (LOW, NORMAL, HIGH)")
    
    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class LastMessageResponse(BaseModel):
    """
    Model for the last message response from service-b.
    """
    has_message: bool = Field(..., description="Whether a message exists")
    message: Optional[str] = Field(default=None, description="The last processed message content")
    timestamp: Optional[datetime] = Field(default=None, description="When the message was processed")
    sender: Optional[str] = Field(default=None, description="Who sent the message")
    message_type: Optional[str] = Field(default=None, description="Type of the message")
    
    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
