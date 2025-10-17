# models/user.py

from werkzeug.security import generate_password_hash, check_password_hash

class User:
    def __init__(self, conn):
        """Initializes the User model with the database connection object."""
        self.conn = conn

    def create_user(self, fullname, email, password):
        """Inserts a new user, hashing the password before storage."""
        hashed_pw = generate_password_hash(password)
        sql = "INSERT INTO users (fullname, email, password) VALUES (?, ?, ?)"
        # We use a cursor for execution, then commit/close the connection in app.py's context
        self.conn.execute(sql, (fullname, email, hashed_pw))
        self.conn.commit()

    def get_user_by_email(self, email):
        """Retrieves a user by their email address."""
        sql = "SELECT id, fullname, email, password FROM users WHERE email = ?"
        cursor = self.conn.execute(sql, (email,))
        return cursor.fetchone() # Returns one row (sqlite3.Row object)

    def check_password(self, stored_hash, provided_password):
        """Checks the provided password against the stored hash."""
        return check_password_hash(stored_hash, provided_password)