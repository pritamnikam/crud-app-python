"""
CRUD operations for the User model.
Follows the repository pattern for data access.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from .models import User


class UserRepository:
    """Repository class for User CRUD operations"""
    # ...existing code...
    @staticmethod
    def create(db: Session, name: str, email: str, age: int = None, phone_number: str = None) -> Optional[User]:
        try:
            user = User(name=name, email=email, age=age, phone_number=phone_number)
            db.add(user)
            db.commit()
            db.refresh(user)
            print(f"✓ User created: {user}")
            return user
        except IntegrityError as e:
            db.rollback()
            print(f"✗ Error creating user (duplicate email): {e}")
            return None
        except Exception as e:
            db.rollback()
            print(f"✗ Error creating user: {e}")
            return None

    @staticmethod
    def read_all(db: Session) -> List[User]:
        """
        Fetch all users from database.
        Args:
            db: Database session
        Returns:
            List of all User objects
        """
        try:
            users = db.query(User).all()
            print(f"\n📋 Total users: {len(users)}")
            for user in users:
                print(f"  {user}")
            return users
        except Exception as e:
            print(f"✗ Error fetching users: {e}")
            return []

    @staticmethod
    def read_by_id(db: Session, user_id: int) -> Optional[User]:
        """
        Fetch a user by ID.
        Args:
            db: Database session
            user_id: User's ID
        Returns:
            User object if found, None otherwise
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if user:
                print(f"✓ Found: {user}")
                return user
            else:
                print(f"✗ User with ID {user_id} not found")
                return None
        except Exception as e:
            print(f"✗ Error fetching user: {e}")
            return None

    @staticmethod
    def read_by_email(db: Session, email: str) -> Optional[User]:
        """
        Fetch a user by email.
        Args:
            db: Database session
            email: User's email address
        Returns:
            User object if found, None otherwise
        """
        try:
            user = db.query(User).filter(User.email == email).first()
            if user:
                return user
            return None
        except Exception as e:
            print(f"✗ Error fetching user by email: {e}")
            return None

    @staticmethod
    def update(
        db: Session,
        user_id: int,
        name: str = None,
        email: str = None,
        age: int = None,
        phone_number: str = None
    ) -> Optional[User]:
        """
        Update user information.
        Args:
            db: Database session
            user_id: User's ID
            name: New name (optional)
            email: New email (optional)
            age: New age (optional)
            phone_number: New phone number (optional)
        Returns:
            Updated User object or None if update fails
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"✗ User with ID {user_id} not found")
                return None
            if name:
                user.name = name
            if email:
                user.email = email
            if age is not None:
                user.age = age
            if phone_number is not None:
                user.phone_number = phone_number
            db.commit()
            db.refresh(user)
            print(f"✓ User updated: {user}")
            return user
        except IntegrityError as e:
            db.rollback()
            print(f"✗ Error updating user (duplicate email): {e}")
            return None
        except Exception as e:
            db.rollback()
            print(f"✗ Error updating user: {e}")
            return None

    @staticmethod
    def delete(db: Session, user_id: int) -> bool:
        """
        Delete a user by ID.
        Args:
            db: Database session
            user_id: User's ID
        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"✗ User with ID {user_id} not found")
                return False
            db.delete(user)
            db.commit()
            print(f"✓ User deleted: {user}")
            return True
        except Exception as e:
            db.rollback()
            print(f"✗ Error deleting user: {e}")
            return False

    @staticmethod
    def delete_all(db: Session) -> bool:
        """
        Delete all users (use with caution).
        Args:
            db: Database session
        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            db.query(User).delete()
            db.commit()
            print("✓ All users deleted")
            return True
        except Exception as e:
            db.rollback()
            print(f"✗ Error deleting all users: {e}")
            return False

# --- FastAPI-compatible CRUD functions at module level ---
def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Get all users with optional skip/limit."""
    return UserRepository.read_all(db)[skip:skip+limit]

def get_user(db: Session, user_id: int) -> Optional[User]:
    """Get a user by ID."""
    return UserRepository.read_by_id(db, user_id)

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get a user by email."""
    return UserRepository.read_by_email(db, email)

def create_user(db: Session, user) -> Optional[User]:
    """Create a user from a Pydantic model."""
    return UserRepository.create(db, name=user.name, email=user.email, age=user.age, phone_number=user.phone_number)

def update_user(db: Session, user_id: int, user) -> Optional[User]:
    """Update a user from a Pydantic model."""
    return UserRepository.update(db, user_id, name=user.name, email=user.email, age=user.age, phone_number=user.phone_number)

def delete_user(db: Session, user_id: int) -> Optional[User]:
    """Delete a user and return the deleted user if successful."""
    user_obj = UserRepository.read_by_id(db, user_id)
    if user_obj and UserRepository.delete(db, user_id):
        return user_obj
    return None
    
    @staticmethod
    def read_all(db: Session) -> List[User]:
        """
        Fetch all users from database.
        
        Args:
            db: Database session
            
        Returns:
            List of all User objects
        """
        try:
            users = db.query(User).all()
            print(f"\n📋 Total users: {len(users)}")
            for user in users:
                print(f"  {user}")
            return users
        except Exception as e:
            print(f"✗ Error fetching users: {e}")
            return []
    
    @staticmethod
    def read_by_id(db: Session, user_id: int) -> Optional[User]:
        """
        Fetch a user by ID.
        
        Args:
            db: Database session
            user_id: User's ID
            
        Returns:
            User object if found, None otherwise
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if user:
                print(f"✓ Found: {user}")
                return user
            else:
                print(f"✗ User with ID {user_id} not found")
                return None
        except Exception as e:
            print(f"✗ Error fetching user: {e}")
            return None
    
    @staticmethod
    def read_by_email(db: Session, email: str) -> Optional[User]:
        """
        Fetch a user by email.
        
        Args:
            db: Database session
            email: User's email address
            
        Returns:
            User object if found, None otherwise
        """
        try:
            user = db.query(User).filter(User.email == email).first()
            if user:
                return user
            return None
        except Exception as e:
            print(f"✗ Error fetching user by email: {e}")
            return None
    
    @staticmethod
    def update(
        db: Session,
        user_id: int,
        name: str = None,
        email: str = None,
        age: int = None,
        phone_number: str = None
    ) -> Optional[User]:
        """
        Update user information.
        
        Args:
            db: Database session
            user_id: User's ID
            name: New name (optional)
            email: New email (optional)
            age: New age (optional)
            phone_number: New phone number (optional)
            
        Returns:
            Updated User object or None if update fails
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"✗ User with ID {user_id} not found")
                return None
            
            if name:
                user.name = name
            if email:
                user.email = email
            if age is not None:
                user.age = age
            if phone_number is not None:
                user.phone_number = phone_number
            
            db.commit()
            db.refresh(user)
            print(f"✓ User updated: {user}")
            return user
        except IntegrityError as e:
            db.rollback()
            print(f"✗ Error updating user (duplicate email): {e}")
            return None
        except Exception as e:
            db.rollback()
            print(f"✗ Error updating user: {e}")
            return None
    
    @staticmethod
    def delete(db: Session, user_id: int) -> bool:
        """
        Delete a user by ID.
        
        Args:
            db: Database session
            user_id: User's ID
            
        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"✗ User with ID {user_id} not found")
                return False
            
            db.delete(user)
            db.commit()
            print(f"✓ User deleted: {user}")
            return True
        except Exception as e:
            db.rollback()
            print(f"✗ Error deleting user: {e}")
            return False
    
    @staticmethod
    def delete_all(db: Session) -> bool:
        """
        Delete all users (use with caution).
        
        Args:
            db: Database session
            
        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            db.query(User).delete()
            db.commit()
            print("✓ All users deleted")
            return True
        except Exception as e:
            db.rollback()
            print(f"✗ Error deleting all users: {e}")
            return False
