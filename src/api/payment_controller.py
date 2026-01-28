"""
Payment API controller
INTENTIONAL VIOLATIONS:
- No rate limiting
- No input validation
- CORS misconfiguration
- Sensitive data in error messages
"""

from flask import Flask, request, jsonify
from services.payment_service import PaymentService

app = Flask(__name__)
payment_service = PaymentService()

# ❌ VIOLATION: CORS allows all origins (security risk)
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE')
    return response

@app.route('/api/payment', methods=['POST'])
def process_payment():
    """
    Process payment API endpoint
    ❌ VIOLATION: No rate limiting
    ❌ VIOLATION: No input validation
    ❌ VIOLATION: Sensitive data in error messages
    """
    try:
        # ❌ VIOLATION: No input validation
        # Should validate: amount is positive, account IDs exist, etc.
        data = request.json
        
        from_account = data.get('from_account')
        to_account = data.get('to_account')
        amount = data.get('amount')
        card_number = data.get('card_number')
        cvv = data.get('cvv')
        
        # ❌ VIOLATION: No rate limiting
        # User can make unlimited payment requests
        
        # ❌ VIOLATION: No authentication check
        # Anyone can call this API
        
        result = payment_service.process_payment(
            from_account, 
            to_account, 
            amount,
            card_number,
            cvv
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        # ❌ VIOLATION: Exposing internal error details
        # Should return generic error message
        return jsonify({
            "error": str(e),
            "stack_trace": traceback.format_exc(),
            "database_connection": db.connection_string  # ❌ Leaking DB info
        }), 500

@app.route('/api/user/<user_id>/transactions', methods=['GET'])
def get_transactions(user_id):
    """
    Get user transactions
    ❌ VIOLATION: No authorization check
    ❌ VIOLATION: Direct object reference vulnerability
    """
    # ❌ VIOLATION: No check if requester is the user or has permission
    # User A can access User B's transactions by changing user_id
    
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    # ❌ VIOLATION: No input sanitization (SQL injection possible)
    transactions = db_service.get_transactions(user_id, start_date, end_date)
    
    # ❌ VIOLATION: Returning full transaction details including sensitive info
    return jsonify(transactions), 200

@app.route('/api/admin/delete-user/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    Delete user (admin endpoint)
    ❌ VIOLATION: No admin authentication
    ❌ VIOLATION: No authorization check
    """
    # ❌ VIOLATION: No check if requester is admin
    # Anyone can delete any user
    
    result = db_service.delete_user(user_id)
    
    return jsonify(result), 200
