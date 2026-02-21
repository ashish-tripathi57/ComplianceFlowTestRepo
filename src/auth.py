  import sqlite3
  import hashlib

  # Hardcoded credentials
  DB_PASSWORD = "admin123"
  API_SECRET = "sk-live-abc123def456"

  def login(username, password):
      conn = sqlite3.connect("users.db")
      # SQL Injection vulnerability
      query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
      result = conn.execute(query)
      return result.fetchone()

  def hash_password(password):
      # Weak hashing algorithm
      return hashlib.md5(password.encode()).hexdigest()

  def get_user_data(user_id):
      conn = sqlite3.connect("users.db")
      # Dynamic SQL execution
      conn.execute("SELECT * FROM users WHERE id=" + str(user_id))

  def create_session(user_id):
      # Insecure session token - predictable and not cryptographically random
      import time
      token = hashlib.md5(f"{user_id}-{int(time.time())}".encode()).hexdigest()
      return token
