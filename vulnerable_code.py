import sqlite3
import os

def get_user(user_id):
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)
    return cursor.fetchone()

def authenticate(username, password):
    # Hardcoded credentials - security issue
    admin_password = "admin123"
    secret_key = "hardcoded_secret_key_12345"
    if password == admin_password:
        return True
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    # Another SQL injection
    cursor.execute("SELECT * FROM users WHERE username='" + username + "'")
    return cursor.fetchone()

def read_file(filename):
    # Path traversal vulnerability
    with open("/var/data/" + filename, 'r') as f:
        return f.read()
```

### Step 3 — Commit to test-pr branch
- Scroll down → **"Commit directly to the `test-pr` branch"**
- Click **"Commit new file"**

### Step 4 — Create PR
Go to:
```
https://github.com/riaatiwarii/test-code-review/compare/main...test-pr
