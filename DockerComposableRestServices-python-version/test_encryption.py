#!/usr/bin/env python3
"""
Simple test script to verify the encryption/decryption functionality.
Run this to test the shared encryption module without starting the full services.
"""

import sys
from pathlib import Path

# Add the shared module to the Python path
sys.path.append(str(Path(__file__).parent / "shared"))

try:
    from shared.encryption import EncryptionUtil
    
    def test_encryption():
        """Test basic encryption and decryption."""
        print("🔐 Testing AES-256-GCM Encryption...")
        print("=" * 40)
        
        # Test messages
        test_messages = [
            "Hello World",
            "Special chars: @#$%^&*()",
            "Unicode: 🔐🐍🚀",
            "Multi-line\nMessage\nWith\nBreaks",
            "Long message " * 50
        ]
        
        for i, message in enumerate(test_messages, 1):
            print(f"\nTest {i}: {message[:50]}{'...' if len(message) > 50 else ''}")
            
            try:
                # Encrypt the message
                encrypted = EncryptionUtil.encrypt(message)
                print(f"✅ Encrypted: {encrypted[:60]}...")
                
                # Decrypt the message
                decrypted = EncryptionUtil.decrypt(encrypted)
                print(f"✅ Decrypted: {decrypted[:60]}{'...' if len(decrypted) > 60 else ''}")
                
                # Verify they match
                if message == decrypted:
                    print("✅ PASS: Original and decrypted messages match")
                else:
                    print("❌ FAIL: Messages don't match!")
                    return False
                    
            except Exception as e:
                print(f"❌ ERROR: {str(e)}")
                return False
        
        print("\n🎉 All encryption tests passed!")
        return True
    
    def test_key_generation():
        """Test key generation."""
        print("\n🔑 Testing Key Generation...")
        print("=" * 30)
        
        try:
            key = EncryptionUtil.generate_key()
            print(f"✅ Generated key: {key}")
            print(f"✅ Key length: {len(key)} characters")
            return True
        except Exception as e:
            print(f"❌ ERROR generating key: {str(e)}")
            return False
    
    if __name__ == "__main__":
        print("Python Docker Composable REST Services")
        print("Encryption Module Test")
        print("=" * 50)
        
        # Run tests
        encryption_ok = test_encryption()
        key_gen_ok = test_key_generation()
        
        if encryption_ok and key_gen_ok:
            print("\n🎉 All tests passed! The encryption module is working correctly.")
            print("\nYou can now run:")
            print("  ./build.sh              # Build Docker images")
            print("  docker-compose up -d    # Start services")
            print("  ./test-api.sh           # Test the APIs")
            sys.exit(0)
        else:
            print("\n❌ Some tests failed. Please check the error messages above.")
            sys.exit(1)
            
except ImportError as e:
    print(f"❌ Import error: {str(e)}")
    print("\nPlease install the required dependencies:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
