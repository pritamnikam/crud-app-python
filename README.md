# CRUD App with SQLAlchemy & PostgreSQL

A complete CRUD (Create, Read, Update, Delete) application using SQLAlchemy ORM and PostgreSQL, with professional modular design and best practices.

## Features

✅ **Modular Architecture**: Clean separation of concerns with app package structure  
✅ **ORM Models**: SQLAlchemy declarative models for easy database management  
✅ **Repository Pattern**: Professional data access layer using UserRepository  
✅ **Configuration Management**: Environment-based configuration (dev, prod, testing)  
✅ **CRUD Operations**: Complete Create, Read, Update, Delete functionality  
✅ **Error Handling**: Graceful error handling with rollback on failures  
✅ **Type Hints**: Modern Python type annotations for better code clarity  
✅ **Documentation**: Comprehensive docstrings and comments  
✅ **Auto Table Creation**: Tables created automatically on app initialization  

## Project Structure

```
crud-app/
├── app/
│   ├── __init__.py              # Package initialization
│   ├── config.py                # Configuration management
│   ├── database.py              # Database connection & session factory
│   ├── models.py                # SQLAlchemy ORM models
│   └── crud.py                  # UserRepository with CRUD operations
├── main.py                      # Application entry point
├── requirments.txt              # Python dependencies
├── .env.example                 # Environment variable template
├── .gitignore                   # Git ignore file
└── README.md                    # This file
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirments.txt
```

### 2. Configure Database Connection
Copy `.env.example` to `.env` and update your PostgreSQL credentials:
```bash
cp .env.example .env
```

Edit `.env`:
```
DATABASE_URL=postgresql://username:password@localhost:5432/your_database
ENV=development
SQLALCHEMY_ECHO=True
```

### 3. Create PostgreSQL Database
```sql
CREATE DATABASE crud_db;
```

### 4. Run the Application
```bash
python main.py
```

## Module Overview

### `app/config.py`
Centralized configuration management supporting multiple environments:
- `DevelopmentConfig` - Debug enabled
- `ProductionConfig` - Optimized for production
- `TestingConfig` - Configuration for test environment

### `app/database.py`
Database connection and session management:
- `init_db()` - Create all tables
- `drop_db()` - Drop all tables (use with caution)
- `get_db()` - Dependency injection for database session
- `engine` - SQLAlchemy engine instance
- `SessionLocal` - Session factory

### `app/models.py`
SQLAlchemy ORM models:
- `User` - User model with id, name, email, age, phone_number, created_at fields
  - `to_dict()` - Convert to dictionary

### `app/crud.py`
Repository pattern implementation:
- `UserRepository.create()` - Add new user
- `UserRepository.read_all()` - Fetch all users
- `UserRepository.read_by_id()` - Get user by ID
- `UserRepository.read_by_email()` - Get user by email
- `UserRepository.update()` - Modify user information
- `UserRepository.delete()` - Remove user by ID
- `UserRepository.delete_all()` - Remove all users

## Database Schema

### Users Table
| Column       | Type        | Constraints                        |
|-------------|-------------|-------------------------------------|
| id          | Integer     | PRIMARY KEY, Auto-increment         |
| name        | String(100) | NOT NULL, Indexed                   |
| email       | String(100) | UNIQUE, NOT NULL, Indexed           |
| age         | Integer     | Nullable                            |
| phone_number| String(20)  | Nullable                            |
| created_at  | DateTime    | DEFAULT: UTC now                    |

## Database Schema Migration with Alembic

This project uses **Alembic** for safe, version-controlled database schema migrations.

### Why Alembic?
Alembic tracks changes to your SQLAlchemy models and generates migration scripts, so your database schema always matches your code. This is essential for production and team development.

### Typical Migration Workflow

1. **Modify your models**
   - Example: Add `age` and `phone_number` fields to the `User` model in `app/models.py`.

2. **Generate a migration script**
   ```bash
   alembic revision --autogenerate -m "Add age and phone_number to User"
   ```
   This creates a migration file in `alembic/versions/` describing the schema change.

3. **Review the migration script**
   - Check the generated file for correctness (e.g., `ALTER TABLE` statements).

4. **Apply the migration**
   ```bash
   alembic upgrade head
   ```
   This updates your database schema to match your models.

5. **Run your application**
   - Your CRUD operations will now use the updated schema.

### Example: User Schema Modification

Suppose you add new fields to the `User` model:
```python
class User(Base):
    # ...existing fields...
    age = mapped_column(Integer, nullable=True)
    phone_number = mapped_column(String(20), nullable=True)
```

Run:
```bash
alembic revision --autogenerate -m "Add age and phone_number to User"
alembic upgrade head
```

Your database now has the new columns, and you can use them in CRUD operations:
```python
# Create user with new fields
user = UserRepository.create(db, "John Doe", "john@example.com", age=35, phone_number="555-123-4567")

# Update user
UserRepository.update(db, 1, age=36, phone_number="555-987-6543")
```

### Common Alembic Commands
| Command | Description |
|---------|-------------|
| `alembic revision --autogenerate -m "msg"` | Generate migration from model changes |
| `alembic upgrade head` | Apply all pending migrations |
| `alembic downgrade -1` | Roll back last migration |
| `alembic current` | Show current migration version |
| `alembic history --verbose` | List all migrations |

**Tip:** Always review migration scripts before applying, especially in production.

## Running PostgreSQL with Docker

You can run a PostgreSQL database using Docker for local development. The provided `docker-compose.yml` and `Dockerfile.postgres` set up a PostgreSQL container with the correct credentials and database for this app.

### Start PostgreSQL with Docker Compose
```bash
docker-compose up -d
```

This will start a PostgreSQL server accessible at `localhost:5432` with:
- Database: `crud_db`
- User: `crud_user`
- Password: `crud_password`

The application will connect to this database using the `DATABASE_URL` in the `.env` file.

### Connecting from the Application
- **Locally:** The app connects to the Dockerized PostgreSQL via `localhost:5432`.
- **From another container:** Use `postgres` as the hostname in the connection string (e.g., `postgresql://crud_user:crud_password@postgres:5432/crud_db`).

Update your `.env` file as needed for your environment.

## Usage Example

```python
from app.database import SessionLocal, init_db
from app.crud import UserRepository

# Initialize database
init_db()

# Get session
db = SessionLocal()

# Create user with new fields
user = UserRepository.create(db, "John Doe", "john@example.com", age=35, phone_number="555-123-4567")

# Read user
user = UserRepository.read_by_id(db, 1)

# Update user (with new fields)
updated_user = UserRepository.update(db, 1, name="Jane Doe", age=36, phone_number="555-987-6543")

# Delete user
UserRepository.delete(db, 1)

# Clean up
db.close()
```

## Best Practices Implemented

🏗️ **Architecture**
- Repository pattern for data access
- Separation of concerns (config, models, database, crud)
- Dependency injection for database sessions

📝 **Code Quality**
- Type hints throughout
- Comprehensive docstrings
- Error handling with try-except-finally
- Logging of operations

🔒 **Security**
- Connection pooling with pre-ping
- Environment variables for sensitive data
- SQL injection prevention through ORM

🗄️ **Database**
- Connection pooling
- Session management
- Transaction handling
- Database indexing on frequently queried fields

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| DATABASE_URL | postgresql://postgres:password@localhost:5432/crud_db | PostgreSQL connection string |
| ENV | development | Environment (development, production, testing) |
| SQLALCHEMY_ECHO | True | Log SQL queries |

## Notes

- Database sessions are properly managed with context managers
- All CRUD operations include error handling and rollback on failure
- The `echo=True` parameter logs all SQL queries for debugging
- Pool configuration prevents connection exhaustion
- Indexes on frequently queried columns improve performance

## Requirements

- Python 3.8+
- PostgreSQL 10+
- See `requirments.txt` for package dependencies
