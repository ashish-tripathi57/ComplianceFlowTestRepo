"""
Payment processing service
INTENTIONAL VIOLATIONS:
- RBI-8.4.3: No audit logging for transactions
- RBI-8.5.7: No dual authorization for large payments
- PCI-DSS-3.2: Credit card data in logs
- PCI-DSS-3.4: Storing CVV (forbidden)
"""

import logging
from datetime import datetime

class PaymentService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def process_payment(self, from_account, to_account, amount, card_number, cvv):
        """
        Process payment between accounts
        ❌ VIOLATION: No audit trail
        ❌ VIOLATION: No dual authorization for large amounts
        """
        # ❌ VIOLATION: Logging sensitive card data
        self.logger.info(f"Processing payment of ₹{amount} using card {card_number}, CVV: {cvv}")
        
        # Check balance
        if from_account.balance >= amount:
            # Deduct from sender
            from_account.balance -= amount
            
            # Credit to receiver
            to_account.balance += amount
            
            # ❌ VIOLATION: No audit log here
            # Should log: transaction_id, user_id, timestamp, amount, accounts
            
            # ❌ VIOLATION: No dual authorization check
            # Large transactions (>₹1L) should require approval
            
            return {
                "status": "success",
                "transaction_id": self._generate_tx_id(),
                "timestamp": datetime.now()
            }
        else:
            return {
                "status": "failed",
                "error": "Insufficient balance"
            }
    
    def store_card_details(self, user_id, card_number, cvv, expiry):
        """
        Store customer card details
        ❌ VIOLATION: Storing CVV is forbidden by PCI-DSS
        ❌ VIOLATION: Card number not encrypted
        """
        card_data = {
            "user_id": user_id,
            "card_number": card_number,  # ❌ Should be encrypted
            "cvv": cvv,  # ❌ CVV should NEVER be stored
            "expiry": expiry,
            "stored_at": datetime.now()
        }
        
        # Save to database (unencrypted)
        db.cards.insert(card_data)
        
        return {"status": "saved"}
    
    def _generate_tx_id(self):
        import uuid
        return str(uuid.uuid4())
