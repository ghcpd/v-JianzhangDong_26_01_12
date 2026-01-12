# main.py
"""Small CLI demonstration for the app package. Use as `python -m app.main`."""
from __future__ import annotations

import argparse
import logging

from app.user import register_user, login_user
from app.post import create_post, list_posts

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Demo: register a user and create a post")
    parser.add_argument("--create-admin", action="store_true", help="Create an admin user and post")
    args = parser.parse_args()

    if args.create_admin:
        username = "admin"
        pw = "password123"
        success = register_user(username, pw, role="ADMIN")
        if success:
            logger.info("Admin user created: %s", username)
        else:
            logger.info("Admin user already exists: %s", username)

        ok = create_post(username, "Hello World", "This is the first post")
        if ok:
            logger.info("Post created by %s", username)
        else:
            logger.error("Failed to create post as %s", username)

    logger.info("Existing posts: %s", list_posts())


if __name__ == "__main__":
    main()
