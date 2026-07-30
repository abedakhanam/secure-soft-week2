"""
Service layer for Service A - handles business logic for message sending.

This module contains the MessageService class that handles the communication
with Service B, including HTTP requests and error handling.
"""

import asyncio
import json
from typing import Dict, Any

import httpx


class MessageService:
    """
    Service class for handling message sending operations to Service B.
    
    This class encapsulates the HTTP communication logic and provides
    methods for sending encrypted messages and broadcasts to Service B.
    """
    
    def __init__(self, service_b_url: str):
        """
        Initialize the MessageService with Service B URL.
        
        Args:
            service_b_url (str): Base URL of Service B
        """
        self.service_b_url = service_b_url.rstrip('/')
        self.timeout = 30.0  # 30 second timeout
        
    async def send_to_service_b(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send HTTP POST request to Service B endpoint.
        
        Args:
            endpoint (str): The API endpoint path (e.g., '/api/v1/receive-message')
            data (Dict[str, Any]): The data to send in the request body
            
        Returns:
            Dict[str, Any]: Response data from Service B
            
        Raises:
            Exception: If the HTTP request fails
        """
        url = f"{self.service_b_url}{endpoint}"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    url,
                    json=data,
                    headers={
                        "Content-Type": "application/json",
                        "User-Agent": "Service-A/1.0.0"
                    }
                )
                
                # Check if the request was successful
                if response.status_code == 200:
                    return response.json()
                else:
                    return {
                        "success": False,
                        "message": f"Service B returned status {response.status_code}: {response.text}",
                        "status_code": response.status_code
                    }
                    
        except httpx.TimeoutException:
            return {
                "success": False,
                "message": f"Timeout while connecting to Service B at {url}",
                "error_type": "timeout"
            }
        except httpx.ConnectError:
            return {
                "success": False,
                "message": f"Failed to connect to Service B at {url}. Is Service B running?",
                "error_type": "connection"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Unexpected error communicating with Service B: {str(e)}",
                "error_type": "unknown"
            }
    
    async def check_service_b_health(self) -> Dict[str, Any]:
        """
        Check if Service B is healthy and responding.
        
        Returns:
            Dict[str, Any]: Health check response from Service B
        """
        url = f"{self.service_b_url}/api/v1/health"
        
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(url)
                
                if response.status_code == 200:
                    return {
                        "success": True,
                        "message": "Service B is healthy",
                        "data": response.json()
                    }
                else:
                    return {
                        "success": False,
                        "message": f"Service B health check failed with status {response.status_code}"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "message": f"Service B health check failed: {str(e)}"
            }
    
    async def send_message(self, message: str) -> Dict[str, Any]:
        """
        Send a regular encrypted message to Service B.
        
        Args:
            message (str): The encrypted message content
            
        Returns:
            Dict[str, Any]: Response from Service B
        """
        data = {
            "encrypted_content": message,
            "timestamp": "auto",
            "sender": "service-a",
            "message_type": "MESSAGE"
        }
        
        return await self.send_to_service_b("/api/v1/receive-message", data)
    
    async def send_broadcast(self, message: str) -> Dict[str, Any]:
        """
        Send a broadcast message to Service B.
        
        Args:
            message (str): The encrypted broadcast content
            
        Returns:
            Dict[str, Any]: Response from Service B
        """
        data = {
            "encrypted_content": message,
            "timestamp": "auto",
            "sender": "service-a",
            "broadcast_type": "GENERAL",
            "priority": "NORMAL"
        }
        
        return await self.send_to_service_b("/api/v1/broadcast", data)
