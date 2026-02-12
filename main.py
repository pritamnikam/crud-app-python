"""
Main entry point for the CRUD application.
Demonstrates all CRUD operations using the modular structure.
"""

from app.database import init_db, SessionLocal
from app.crud import UserRepository


def main() -> None:
    """Main function to demonstrate CRUD operations"""
    
    print("\n🚀 CRUD App with SQLAlchemy & PostgreSQL\n")
    
    # Initialize database (create tables)
    init_db()
    
    # Get database session
    db = SessionLocal()
    
    try:
        # ============= CREATE =============
        print("--- CREATE ---")
        UserRepository.create(db, "Alice", "alice@example.com", age=30, phone_number="123-456-7890")
        UserRepository.create(db, "Bob", "bob@example.com", age=25, phone_number="234-567-8901")
        UserRepository.create(db, "Charlie", "charlie@example.com", age=28, phone_number="345-678-9012")
        
        # ============= READ ALL =============
        print("\n--- READ ALL ---")
        UserRepository.read_all(db)
        
        # ============= READ ONE =============
        print("\n--- READ ONE ---")
        UserRepository.read_by_id(db, 1)
        
        # ============= READ BY EMAIL =============
        print("\n--- READ BY EMAIL ---")
        user = UserRepository.read_by_email(db, "bob@example.com")
        if user:
            print(f"✓ Found: {user}")
        
        # ============= UPDATE =============
        print("\n--- UPDATE ---")
        UserRepository.update(db, 1, name="Alice Updated", email="alice.new@example.com", age=31, phone_number="999-999-9999")
        
        # ============= READ ALL (After Update) =============
        print("\n--- READ ALL (After Update) ---")
        UserRepository.read_all(db)
        
        # ============= DELETE =============
        print("\n--- DELETE ---")
        UserRepository.delete(db, 2)
        
        # ============= READ ALL (After Delete) =============
        print("\n--- READ ALL (After Delete) ---")
        UserRepository.read_all(db)
        
        print("\n✨ CRUD operations completed!\n")
        
    finally:
        db.close()


if __name__ == "__main__":
    main()

# FastAPI entrypoint
# To run: uvicorn app.api:app --reload
