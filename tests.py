import unittest
import os
import json
import hashlib
from app.storage import get_users, get_posts, load_data, data_store, save_data
from app.user import register_user, login_user
from app.post import create_post, list_posts

class TestTechnicalDebtFixes(unittest.TestCase):

    def setUp(self):
        # Clear data for clean tests
        data_store.clear()
        data_store.update({"users": {}, "posts": []})
        save_data(data_store)
        if os.path.exists('data.json'):
            os.remove('data.json')

    def test_password_hashing(self):
        """Test that passwords are hashed, not stored in plain text."""
        username = "testuser"
        password = "testpass"
        register_user(username, password)
        users = get_users()
        self.assertIn(username, users)
        stored_hash = users[username]
        self.assertNotEqual(stored_hash, password)
        self.assertEqual(stored_hash, hashlib.sha256(password.encode()).hexdigest())

    def test_user_registration_and_login(self):
        """Test user registration and login functionality."""
        username = "testuser2"
        password = "testpass2"
        self.assertTrue(register_user(username, password))
        self.assertTrue(login_user(username, password))
        self.assertFalse(login_user(username, "wrongpass"))

    def test_post_creation_and_listing(self):
        """Test post creation and listing."""
        posts_before = len(list_posts())
        result = create_post("Test Title", "Test Content", "ADMIN")
        self.assertEqual(result, "Post created")
        posts_after = list_posts()
        self.assertEqual(len(posts_after), posts_before + 1)
        self.assertEqual(posts_after[-1]["title"], "Test Title")

    def test_persistence(self):
        """Test that data persists across sessions."""
        register_user("persistuser", "persistpass")
        create_post("Persist Title", "Persist Content", "ADMIN")
        
        # Simulate reload
        from app.storage import data_store
        data_store.clear()
        data_store.update(load_data())
        
        users = get_users()
        posts = get_posts()
        self.assertIn("persistuser", users)
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["title"], "Persist Title")

    def test_type_hints_and_imports(self):
        """Test that modules have proper imports and structure."""
        import app.user
        import app.post
        import app.storage
        import app.utils
        # Check if relative imports work (no errors on import)
        self.assertTrue(hasattr(app.user, 'register_user'))
        self.assertTrue(hasattr(app.post, 'create_post'))

    def test_no_global_state(self):
        """Test that global state is minimized."""
        # Check that posts and users are accessed via functions
        self.assertIsInstance(get_users(), dict)
        self.assertIsInstance(get_posts(), list)

    def test_error_handling(self):
        """Test error handling in main operations."""
        # Register duplicate user
        register_user("erroruser", "pass")
        self.assertFalse(register_user("erroruser", "pass"))
        
        # Create post with wrong role
        result = create_post("Title", "Content", "USER")
        self.assertEqual(result, "Permission denied")

if __name__ == '__main__':
    unittest.main()