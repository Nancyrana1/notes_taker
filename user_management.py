"""User management system for Stress Reliever app with floating bubbles."""

import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

USERS_FILE = Path(__file__).resolve().parent / "data" / "users.json"


def _ensure_data_dir() -> None:
    """Ensure data directory exists."""
    USERS_FILE.parent.mkdir(parents=True, exist_ok=True)


def _hash_password(password: str) -> str:
    """Hash password for security."""
    return hashlib.sha256(password.encode()).hexdigest()


def load_users() -> List[Dict]:
    """Load all users from storage."""
    _ensure_data_dir()
    if not USERS_FILE.exists():
        return []
    
    try:
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_users(users: List[Dict]) -> None:
    """Save users to storage."""
    _ensure_data_dir()
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=2, ensure_ascii=False)


def create_user(name: str, gender: str, email: str, password: str) -> Optional[Dict]:
    """Create a new user."""
    users = load_users()
    
    # Check if email already exists
    if any(user['email'] == email for user in users):
        return None
    
    # Create new user
    user = {
        'id': datetime.now().strftime('%Y%m%d_%H%M%S'),
        'name': name,
        'gender': gender.lower(),
        'email': email,
        'password': _hash_password(password),
        'created_at': datetime.now().isoformat(),
        'last_login': None
    }
    
    users.append(user)
    save_users(users)
    return user


def authenticate_user(email: str, password: str) -> Optional[Dict]:
    """Authenticate user with email and password."""
    users = load_users()
    hashed_password = _hash_password(password)
    
    for user in users:
        if user['email'] == email and user['password'] == hashed_password:
            # Update last login
            user['last_login'] = datetime.now().isoformat()
            save_users(users)
            return user
    
    return None


def get_user_by_id(user_id: str) -> Optional[Dict]:
    """Get user by ID."""
    users = load_users()
    for user in users:
        if user['id'] == user_id:
            return user
    return None


def get_all_users() -> List[Dict]:
    """Get all users for bubble display."""
    users = load_users()
    # Return only safe info for bubbles
    return [
        {
            'id': user['id'],
            'name': user['name'],
            'gender': user['gender'],
            'created_at': user['created_at']
        }
        for user in users
    ]


def validate_email(email: str) -> bool:
    """Simple email validation."""
    import re
    pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    return re.match(pattern, email) is not None
