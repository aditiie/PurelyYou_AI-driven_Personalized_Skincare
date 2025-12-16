from database import create_tables, migrate_users_from_json

def initialize_database():
    print("Creating database tables...")
    create_tables()
    
    print("Migrating existing users...")
    migrate_users_from_json()
    
    print("Database initialization complete!")

if __name__ == "__main__":
    initialize_database()