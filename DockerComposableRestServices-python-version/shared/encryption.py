"""
AES-256-GCM encryption utilities for secure inter-service communication.

This module provides the same encryption functionality as the Java EncryptionUtil class,
using AES-256-GCM encryption with unique initialization vectors for each message.
"""

import base64
import os
from typing import Tuple

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class EncryptionUtil:
    """
    Utility class for AES-256-GCM encryption and decryption.
    
    This class provides static methods for encrypting and decrypting messages
    using AES-256-GCM encryption with a shared secret key.
    """
    
    # 32-byte (256-bit) shared secret key - same as Java version
    # In production, this should be loaded from environment variables or a secure key store
    SHARED_SECRET = "MySecretKey12345MySecretKey12345"  # 32 bytes
    
    @staticmethod
    def encrypt(plain_text: str) -> str:
        """
        Encrypts a plain text message using AES-256-GCM encryption.
        
        Args:
            plain_text (str): The message to encrypt
            
        Returns:
            str: Base64-encoded encrypted message with IV prepended
            
        Raises:
            Exception: If encryption fails
        """
        try:
            # Generate a random 12-byte IV (same as Java GCMParameterSpec)
            iv = os.urandom(12)
            
            # Create AESGCM cipher with the shared secret
            aesgcm = AESGCM(EncryptionUtil.SHARED_SECRET.encode('utf-8'))
            
            # Encrypt the message
            encrypted_data = aesgcm.encrypt(iv, plain_text.encode('utf-8'), None)
            
            # Combine IV + encrypted data (same format as Java version)
            combined = iv + encrypted_data
            
            # Encode to Base64 for safe transmission
            return base64.b64encode(combined).decode('utf-8')
            
        except Exception as e:
            raise Exception(f"Encryption failed: {str(e)}")
    
    @staticmethod
    def decrypt(encrypted_text: str) -> str:
        """
        Decrypts a Base64-encoded encrypted message using AES-256-GCM.
        
        Args:
            encrypted_text (str): Base64-encoded encrypted message with IV
            
        Returns:
            str: The decrypted plain text message
            
        Raises:
            Exception: If decryption fails
        """
        try:
            # Decode from Base64
            combined = base64.b64decode(encrypted_text.encode('utf-8'))
            
            # Extract IV (first 12 bytes) and encrypted data
            iv = combined[:12]
            encrypted_data = combined[12:]
            
            # Create AESGCM cipher with the shared secret
            aesgcm = AESGCM(EncryptionUtil.SHARED_SECRET.encode('utf-8'))
            
            # Decrypt the message
            decrypted_data = aesgcm.decrypt(iv, encrypted_data, None)
            
            return decrypted_data.decode('utf-8')
            
        except Exception as e:
            raise Exception(f"Decryption failed: {str(e)}")
    
    @staticmethod
    def generate_key() -> str:
        """
        Generates a new random 32-byte key for AES-256 encryption.
        
        Returns:
            str: Base64-encoded 32-byte key
        """
        key = os.urandom(32)
        return base64.b64encode(key).decode('utf-8')


# Helper functions for backward compatibility
def encrypt_message(message: str) -> str:
    """
    Convenience function to encrypt a message.
    
    Args:
        message (str): The message to encrypt
        
    Returns:
        str: Base64-encoded encrypted message
    """
    return EncryptionUtil.encrypt(message)


def decrypt_message(encrypted_message: str) -> str:
    """
    Convenience function to decrypt a message.
    
    Args:
        encrypted_message (str): Base64-encoded encrypted message
        
    Returns:
        str: The decrypted message
    """
    return EncryptionUtil.decrypt(encrypted_message)
