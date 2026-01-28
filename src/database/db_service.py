"""
Database service
INTENTIONAL VIOLATIONS:
- SQL Injection vulnerability
- No input validation
- Unencrypted sensitive data
- No access logging
"""

import sqlite3

class DatabaseService:
    def __init__(self):
        self.conn = sqlite3.connect('bank.db')
    
    def get_user_by_username(self, username):
        """
        Get user by username
        ❌ VIOLATION: SQL Injection vulnerability
        """
        cursor = self.conn.cursor()
        
        # ❌ VIOLATION: Direct string concatenation in SQL
        # Allows SQL injection: username = "admin' OR '1'='1"
        query = f"SELECT * FROM users WHERE username = '{username}'"
        
        cursor.execute(query)
        
        # ❌ VIOLATION: No audit log for data access
        
        return cursor.fetchone()
    
    def get_transactions(self, account_id, start_date, end_date):
        """
        Get transaction history
        ❌ VIOLATION: SQL Injection vulnerability
        ❌ VIOLATION: No access control check
        """
        cursor = self.conn.cursor()
        
        # ❌ VIOLATION: SQL injection via date parameters
        query = f"""
            SELECT * FROM transactions 
            WHERE account_id = {account_id}
            AND date BETWEEN '{start_date}' AND '{end_date}'
        """
        
        cursor.execute(query)
        
        # ❌ VIOLATION: No check if user has permission to view this account
        # ❌ VIOLATION: No audit log for accessing financial data
        
        return cursor.fetchall()
    
    def update_account_balance(self, account_id, new_balance):
        """
        Update account balance
        ❌ VIOLATION: No transaction rollback mechanism
        ❌ VIOLATION: No validation
        """
        cursor = self.conn.cursor()
        
        # ❌ VIOLATION: No validation of new_balance (could be negative)
        # ❌ VIOLATION: Direct SQL, allows injection
        query = f"UPDATE accounts SET balance = {new_balance} WHERE id = {account_id}"
        
        cursor.execute(query)
        self.conn.commit()
        
        # ❌ VIOLATION: No audit log for balance change
        # ❌ VIOLATION: No transaction history recorded
        
        return {"status": "updated"}
    
    def delete_user(self, user_id):
        """
        Delete user account
        ❌ VIOLATION: No soft delete / retention policy
        ❌ VIOLATION: No audit trail
        """
        cursor = self.conn.cursor()
        
        # ❌ VIOLATION: Hard delete without retention
        # RBI requires 7-year data retention
        query = f"DELETE FROM users WHERE id = {user_id}"
        
        cursor.execute(query)
        self.conn.commit()
        
        # ❌ VIOLATION: No audit log for user deletion
        
        return {"status": "deleted"}
