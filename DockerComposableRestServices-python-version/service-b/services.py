"""
Service layer for Service B - handles message processing and storage.

This module contains the MessageProcessingService class that handles
the business logic for processing received encrypted messages.
"""

import asyncio
from datetime import datetime
from typing import Dict, Any, Optional, List


class MessageProcessingService:
    """
    Service class for processing and storing received messages.
    
    This class handles the business logic for processing messages and broadcasts
    received from Service A and other services.
    """
    
    def __init__(self):
        """Initialize the message processing service."""
        self.messages: List[Dict[str, Any]] = []
        self.broadcasts: List[Dict[str, Any]] = []
        self.last_message: Optional[Dict[str, Any]] = None
        
    async def process_message(
        self, 
        content: str, 
        sender: str, 
        timestamp: datetime, 
        message_type: str
    ) -> Dict[str, Any]:
        """
        Process a regular message.
        
        Args:
            content (str): The decrypted message content
            sender (str): The sender identifier
            timestamp (datetime): Message timestamp
            message_type (str): Type of message
            
        Returns:
            Dict[str, Any]: Processing result
        """
        try:
            # Create message record
            message_record = {
                "content": content,
                "sender": sender,
                "timestamp": timestamp,
                "message_type": message_type,
                "processed_at": datetime.now(),
                "id": len(self.messages) + 1
            }
            
            # Store the message
            self.messages.append(message_record)
            self.last_message = message_record
            
            # Log the processing
            print(f"[SERVICE-B] Processed message #{message_record['id']} from {sender}: {content}")
            
            return {
                "success": True,
                "message": "Message processed successfully",
                "processed_at": message_record["processed_at"].isoformat(),
                "message_id": message_record["id"]
            }
            
        except Exception as e:
            print(f"[SERVICE-B] Error processing message: {str(e)}")
            return {
                "success": False,
                "message": f"Failed to process message: {str(e)}"
            }
    
    async def process_broadcast(
        self,
        content: str,
        sender: str,
        timestamp: datetime,
        broadcast_type: str,
        priority: str
    ) -> Dict[str, Any]:
        """
        Process a broadcast message.
        
        Args:
            content (str): The decrypted broadcast content
            sender (str): The sender identifier
            timestamp (datetime): Broadcast timestamp
            broadcast_type (str): Type of broadcast
            priority (str): Priority level
            
        Returns:
            Dict[str, Any]: Processing result
        """
        try:
            # Create broadcast record
            broadcast_record = {
                "content": content,
                "sender": sender,
                "timestamp": timestamp,
                "broadcast_type": broadcast_type,
                "priority": priority,
                "processed_at": datetime.now(),
                "id": len(self.broadcasts) + 1
            }
            
            # Store the broadcast
            self.broadcasts.append(broadcast_record)
            self.last_message = {
                "content": content,
                "sender": sender,
                "timestamp": timestamp,
                "message_type": f"BROADCAST_{broadcast_type}",
                "processed_at": broadcast_record["processed_at"]
            }
            
            # Log the processing
            print(f"[SERVICE-B] Processed broadcast #{broadcast_record['id']} from {sender} "
                  f"[{priority}]: {content}")
            
            return {
                "success": True,
                "message": "Broadcast processed successfully",
                "processed_at": broadcast_record["processed_at"].isoformat(),
                "broadcast_id": broadcast_record["id"]
            }
            
        except Exception as e:
            print(f"[SERVICE-B] Error processing broadcast: {str(e)}")
            return {
                "success": False,
                "message": f"Failed to process broadcast: {str(e)}"
            }
    
    def get_last_message(self) -> Optional[Dict[str, Any]]:
        """
        Get the last processed message.
        
        Returns:
            Optional[Dict[str, Any]]: Last message data or None
        """
        return self.last_message
    
    def get_all_messages(self) -> List[Dict[str, Any]]:
        """
        Get all processed messages.
        
        Returns:
            List[Dict[str, Any]]: List of all messages
        """
        return self.messages.copy()
    
    def get_all_broadcasts(self) -> List[Dict[str, Any]]:
        """
        Get all processed broadcasts.
        
        Returns:
            List[Dict[str, Any]]: List of all broadcasts
        """
        return self.broadcasts.copy()
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get processing statistics.
        
        Returns:
            Dict[str, Any]: Statistics about processed messages
        """
        last_message_time = None
        if self.last_message and "processed_at" in self.last_message:
            last_message_time = self.last_message["processed_at"].isoformat()
        
        return {
            "total_messages": len(self.messages),
            "total_broadcasts": len(self.broadcasts),
            "last_message_time": last_message_time,
            "has_messages": len(self.messages) > 0 or len(self.broadcasts) > 0
        }
    
    def clear_all_messages(self) -> Dict[str, Any]:
        """
        Clear all stored messages and broadcasts.
        
        Returns:
            Dict[str, Any]: Clearing result
        """
        messages_count = len(self.messages)
        broadcasts_count = len(self.broadcasts)
        
        self.messages.clear()
        self.broadcasts.clear()
        self.last_message = None
        
        return {
            "success": True,
            "message": f"Cleared {messages_count} messages and {broadcasts_count} broadcasts",
            "cleared_at": datetime.now().isoformat()
        }
