"""
Application configuration
INTENTIONAL VIOLATIONS:
- Hardcoded credentials
- API keys in code
- Sensitive data not encrypted
"""

# ❌ VIOLATION: Hardcoded database credentials
DATABASE_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "username": "admin",
    "password": "admin123",  # ❌ Hardcoded password in code
    "database": "banking_prod"
}

# ❌ VIOLATION: API keys in source code
PAYMENT_GATEWAY_CONFIG = {
    "stripe_api_key": "sk_live_51HqK2jKl4m5n6o7p8q9r0s1t2u3v4w5x6y7z",  # ❌ Secret key in code
    "stripe_secret": "whsec_abcdefghijklmnopqrstuvwxyz123456",  # ❌ Webhook secret exposed
    "razorpay_key": "rzp_live_1234567890abcdef",
    "razorpay_secret": "secretkey123456789"
}

# ❌ VIOLATION: JWT secret hardcoded
JWT_SECRET = "my_super_secret_key_123"  # ❌ Should be in environment variable

# ❌ VIOLATION: Encryption key in code
ENCRYPTION_KEY = "0123456789abcdef0123456789abcdef"  # ❌ 32-byte key hardcoded

# ❌ VIOLATION: Third-party service credentials
EMAIL_CONFIG = {
    "smtp_host": "smtp.gmail.com",
    "smtp_port": 587,
    "username": "bank@example.com",
    "password": "email_password_123"  # ❌ Email password in code
}

# ❌ VIOLATION: Admin credentials
ADMIN_USER = {
    "username": "admin",
    "password": "admin@123"  # ❌ Default admin credentials
}

# ❌ VIOLATION: Debug mode enabled in production
DEBUG = True  # ❌ Should be False in production

# ❌ VIOLATION: Sensitive URLs exposed
INTERNAL_SERVICES = {
    "fraud_detection": "http://internal-fraud-api.bank.local/api",
    "kyc_service": "http://kyc-internal.bank.local/verify",
    "audit_service": "http://audit-db.bank.local:8080"
}

# Session configuration
SESSION_CONFIG = {
    "timeout": 0,  # ❌ VIOLATION: No session timeout (0 = never expire)
    "secure": False,  # ❌ Should be True (HTTPS only)
    "httponly": False,  # ❌ Should be True (prevent XSS)
    "samesite": "None"  # ❌ Should be "Strict" or "Lax"
}
