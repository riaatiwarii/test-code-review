import sqlite3

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ' + username
    cursor.execute(query)
    return cursor.fetchone()

def login(request):
    user_input = request.GET['username']
    password = request.GET['password']
    if password == 'admin123':
        return get_user(user_input)
