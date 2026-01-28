"""
Authentication service
INTENTIONAL VIOLATIONS:
- RBI-8.5.2: Weak password policy
- RBI-8.5.3: No session timeout
- RBI-8.5.1: No multi-factor authentication
- RBI-8.4.3: No audit logging for auth events
"""

import hashlib
from datetime import datetime

class AuthenticationService:
    
    def create_user(self, username, password, email):
        """
        Create new user account
        ❌ VIOLATION: Weak password validation
        """
        # ❌ VIOLATION: Password only needs to be 4 characters
        # RBI requires: minimum 8 chars, complexity (upper, lower, number, special)
        if len(password) < 4:
            return {"error": "Password too short"}
        
        # ❌ VIOLATION: Using MD5 for password hashing (weak)
        # Should use bcrypt, argon2, or PBKDF2
        password_hash = hashlib.md5(password.encode()).hexdigest()
        
        user = {
            "username": username,
            "password_hash": password_hash,
            "email": email,
            "created_at": datetime.now()
        }
        
        db.users.insert(user)
        
        # ❌ VIOLATION: No audit log for user creation
        
        return {"status": "created", "user_id": user["id"]}
    
    def login(self, username, password):
        """
        User login
        ❌ VIOLATION: No MFA
        ❌ VIOLATION: No rate limiting
        ❌ VIOLATION: No audit logging
        """
        user = db.users.find_one({"username": username})
        
        if not user:
            return {"error": "Invalid credentials"}
        
        # Hash the provided password
        password_hash = hashlib.md5(password.encode()).hexdigest()
        
        if user["password_hash"] == password_hash:
            # ❌ VIOLATION: No multi-factor authentication
            # RBI requires MFA for sensitive operations
            
            # Create session
            session = self.create_session(user["id"])
            
            # ❌ VIOLATION: No audit log for successful login
            
            return {
                "status": "success",
                "session_token": session["token"],
                "user_id": user["id"]
            }
        else:
            # ❌ VIOLATION: No audit log for failed login attempt
            # ❌ VIOLATION: No account lockout after multiple failures
            
            return {"error": "Invalid credentials"}
    
    def create_session(self, user_id):
        """
        Create user session
        ❌ VIOLATION: No session timeout
        ❌ VIOLATION: No session expiry
        """
        import secrets
        
        session = {
            "user_id": user_id,
            "token": secrets.token_hex(32),
            "created_at": datetime.now(),
            # ❌ VIOLATION: No expiry time set
            # RBI requires session timeout (typically 15-30 minutes of inactivity)
            # No max session duration set
        }
        
        db.sessions.insert(session)
        
        return session
