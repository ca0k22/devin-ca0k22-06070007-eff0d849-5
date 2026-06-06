"""Tests for User model and UserRepository."""

import pytest

from src.models.user import User, UserRepository


class TestUser:
    def test_creation_defaults(self):
        user = User(username="alice", email="alice@example.com")
        assert user.is_active
        assert user.roles == ["user"]

    def test_has_role(self):
        user = User(username="alice", email="alice@example.com")
        assert user.has_role("user")
        assert not user.has_role("admin")

    def test_add_role(self):
        user = User(username="alice", email="alice@example.com")
        user.add_role("admin")
        assert user.has_role("admin")

    def test_add_role_idempotent(self):
        user = User(username="alice", email="alice@example.com")
        user.add_role("admin")
        user.add_role("admin")
        assert user.roles.count("admin") == 1

    def test_remove_role(self):
        user = User(username="alice", email="alice@example.com", roles=["user", "admin"])
        user.remove_role("admin")
        assert not user.has_role("admin")

    def test_remove_nonexistent_role(self):
        user = User(username="alice", email="alice@example.com")
        user.remove_role("nonexistent")  # should not raise

    def test_deactivate_and_activate(self):
        user = User(username="alice", email="alice@example.com")
        user.deactivate()
        assert not user.is_active
        user.activate()
        assert user.is_active

    def test_display_name(self):
        user = User(username="john_doe", email="john@example.com")
        assert user.display_name == "John Doe"


class TestUserRepository:
    def test_add_and_get(self):
        repo = UserRepository()
        user = User(username="alice", email="alice@example.com")
        repo.add(user)
        assert repo.get("alice") is user

    def test_add_duplicate_raises(self):
        repo = UserRepository()
        user = User(username="alice", email="alice@example.com")
        repo.add(user)
        with pytest.raises(ValueError, match="already exists"):
            repo.add(User(username="alice", email="alice2@example.com"))

    def test_get_nonexistent(self):
        repo = UserRepository()
        assert repo.get("nobody") is None

    def test_delete(self):
        repo = UserRepository()
        repo.add(User(username="alice", email="alice@example.com"))
        assert repo.delete("alice")
        assert repo.get("alice") is None

    def test_delete_nonexistent(self):
        repo = UserRepository()
        assert not repo.delete("nobody")

    def test_list_active(self):
        repo = UserRepository()
        active = User(username="active", email="a@example.com")
        inactive = User(username="inactive", email="i@example.com")
        inactive.deactivate()
        repo.add(active)
        repo.add(inactive)
        assert repo.list_active() == [active]

    def test_count(self):
        repo = UserRepository()
        assert repo.count() == 0
        repo.add(User(username="a", email="a@example.com"))
        assert repo.count() == 1

    def test_find_by_email(self):
        repo = UserRepository()
        user = User(username="alice", email="alice@example.com")
        repo.add(user)
        assert repo.find_by_email("alice@example.com") is user
        assert repo.find_by_email("nobody@example.com") is None

    def test_find_by_role(self):
        repo = UserRepository()
        admin = User(username="admin", email="admin@example.com", roles=["user", "admin"])
        regular = User(username="regular", email="regular@example.com")
        repo.add(admin)
        repo.add(regular)
        assert repo.find_by_role("admin") == [admin]
        assert set(u.username for u in repo.find_by_role("user")) == {"admin", "regular"}
