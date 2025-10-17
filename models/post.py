# models/post.py

class Post:
    def __init__(self, conn):
        """Initializes the Post model with the database connection object."""
        self.conn = conn

    def create_post(self, content, user_id):
        """Inserts a new post into the database."""
        sql = "INSERT INTO posts (user_id, content) VALUES (?, ?)"
        self.conn.execute(sql, (user_id, content))
        self.conn.commit()

    def get_all_posts(self):
        """Retrieves all posts with the author's name, sorted by newest first."""
        sql = """
            SELECT 
                p.id, 
                p.content, 
                p.created_at, 
                u.fullname, 
                p.user_id
            FROM posts p
            JOIN users u ON p.user_id = u.id
            ORDER BY p.created_at DESC
        """
        cursor = self.conn.execute(sql)
        # We use sqlite3.Row in app.py, which makes results easy to access
        return cursor.fetchall()

    def get_post_by_id(self, post_id):
        """Retrieves a single post by its ID."""
        sql = "SELECT id, user_id FROM posts WHERE id = ?"
        cursor = self.conn.execute(sql, (post_id,))
        return cursor.fetchone()

    def delete_post(self, post_id):
        """Deletes a post by its ID."""
        sql = "DELETE FROM posts WHERE id = ?"
        self.conn.execute(sql, (post_id,))
        self.conn.commit()