SUMMARY OF VIOLATIONS (What Your Scanner Should Detect)
RBI Violations:

RBI-8.4.3 (Audit Trail): No logging in payment_service.py, authentication.py
RBI-8.5.2 (Password Policy): Weak passwords allowed (4 chars, no complexity)
RBI-8.5.3 (Session Management): No session timeout
RBI-8.5.1 (Multi-factor Auth): No MFA in login
RBI-8.5.7 (Dual Authorization): No maker-checker for large payments
RBI-8.6.2 (Encryption): Credit card data not encrypted
RBI-8.7.1 (Secrets Management): Hardcoded credentials

PCI-DSS Violations:

PCI-DSS-3.2 (Card Data in Logs): Logging full card number and CVV
PCI-DSS-3.4 (CVV Storage): Storing CVV (forbidden)
PCI-DSS-3.5 (Encryption): Card numbers stored unencrypted
PCI-DSS-6.5.1 (SQL Injection): Direct SQL concatenation
PCI-DSS-8.2 (Strong Authentication): Weak password policy, MD5 hashing
PCI-DSS-10.2 (Audit Logs): No logging of access to cardholder data

Other Security Issues:

SQL Injection vulnerabilities
No input validation
No rate limiting
CORS misconfiguration
Insecure direct object references
Information disclosure in errors
Hardcoded secrets


HOW TO USE THIS TEST REPO

Create these 5 files in your test repository
Run your scanner against this repo
Expected results:

Repository Agent: Should mark files 1, 2, 4 as CRITICAL/HIGH risk
Classification Agent: Should identify payment_service.py as PAYMENT_PROCESSING, authentication.py as AUTHENTICATION
Rule Matching Agent: Should find 20+ violations across these files


Success criteria:

Detects hardcoded secrets (config file)
Detects missing audit logs (payment, auth files)
Detects SQL injection (database file)
Detects PCI-DSS violations (card data handling)
Detects weak authentication (auth file)
