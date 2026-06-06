"""User model and related operations."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    roles: List[str] = field(default_factory=lambda: ["user"])

    def has_role(self, role: str) -> bool:
        """Check if user has a specific role."""
        return role in self.roles

    def add_role(self, role: str) -> None:
        """Add a role to the user."""
        if role not in self.roles:
            self.roles.append(role)

    def remove_role(self, role: str) -> None:
        """Remove a role from the user."""
        if role in self.roles:
            self.roles.remove(role)

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True

    @property
    def display_name(self) -> str:
        """Return a display-friendly name."""
        return self.username.replace("_", " ").title()


class UserRepository:
    """In-memory user repository."""

    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    def add(self, user: User) -> None:
        """Add a user to the repository."""
        if user.username in self._users:
            raise ValueError(f"User '{user.username}' already exists")
        self._users[user.username] = user

    def get(self, username: str) -> Optional[User]:
        """Get a user by username."""
        return self._users.get(username)

    def delete(self, username: str) -> bool:
        """Delete a user by username. Returns True if deleted."""
        if username in self._users:
            del self._users[username]
            return True
        return False

    def list_active(self) -> List[User]:
        """List all active users."""
        return [u for u in self._users.values() if u.is_active]

    def count(self) -> int:
        """Return total number of users."""
        return len(self._users)

    def find_by_email(self, email: str) -> Optional[User]:
        """Find a user by email address."""
        for user in self._users.values():
            if user.email == email:
                return user
        return None

    def find_by_role(self, role: str) -> List[User]:
        """Find all users with a specific role."""
        return [u for u in self._users.values() if u.has_role(role)]
