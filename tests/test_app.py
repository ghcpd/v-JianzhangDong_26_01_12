import unittest

from app import storage
from app.user import register_user, login_user
from app.post import create_post, list_posts, ADMIN_ROLE


class AppTests(unittest.TestCase):
    def setUp(self) -> None:
        storage.reset_store()

    def test_register_and_login(self):
        self.assertTrue(register_user("alice", "s3cret"))
        self.assertFalse(register_user("alice", "other"))  # duplicate
        self.assertTrue(login_user("alice", "s3cret"))
        self.assertFalse(login_user("alice", "wrong"))
        self.assertFalse(login_user("bob", "nope"))

    def test_post_creation_and_listing(self):
        # no posts initially
        self.assertEqual(list_posts(), [])

        # non-admin cannot create
        with self.assertRaises(PermissionError):
            create_post("t", "c", role="USER")

        # admin can create
        p = create_post("Title", "Body", role=ADMIN_ROLE)
        self.assertIn("id", p)
        posts = list_posts()
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["title"], "Title")


if __name__ == "__main__":
    unittest.main()
