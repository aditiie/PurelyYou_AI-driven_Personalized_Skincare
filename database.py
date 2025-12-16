import os
import json
from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, Float, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import hashlib

# Get database URL from environment variables
DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    engine = create_engine(DATABASE_URL)
else:
    # Fallback for development
    engine = create_engine('sqlite:///purely_you.db')

Base = declarative_base()
Session = sessionmaker(bind=engine)

class User(Base):
    """User model for authentication and profile storage"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(256), nullable=False)  # Stores hashed password
    
    # Relationships
    profile = relationship("UserProfile", uselist=False, back_populates="user", cascade="all, delete-orphan")
    skin_analyses = relationship("SkinAnalysis", back_populates="user", cascade="all, delete-orphan")
    treatment_plans = relationship("TreatmentPlan", back_populates="user", cascade="all, delete-orphan")
    
    @staticmethod
    def hash_password(password):
        """Create a hashed password"""
        return hashlib.sha256(password.encode()).hexdigest()

class UserProfile(Base):
    """User profile data including skin preferences and quiz results"""
    __tablename__ = 'user_profiles'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    skin_type = Column(String(50), default='')
    acne_concern = Column(String(50), default='')
    sensitivity = Column(String(20), default='Medium')
    budget = Column(String(20), default='Medium')
    quiz_completed = Column(Boolean, default=False)
    analysis_completed = Column(Boolean, default=False)
    quiz_responses = Column(JSON, default={})
    
    # Relationships
    user = relationship("User", back_populates="profile")

class SkinAnalysis(Base):
    """Stores results from image analysis"""
    __tablename__ = 'skin_analyses'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    analysis_date = Column(String(50), nullable=False)  # ISO format date
    skin_type = Column(String(50))
    acne_concern = Column(String(50))
    sensitivity = Column(String(20))
    detected_acne_spots = Column(Integer)
    skin_redness = Column(Float)
    skin_oiliness = Column(Float)
    
    # Relationships
    user = relationship("User", back_populates="skin_analyses")

class TreatmentPlan(Base):
    """Tracks user's current treatment plan"""
    __tablename__ = 'treatment_plans'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    start_date = Column(String(50), nullable=False)  # ISO format date
    current_week = Column(Integer, default=1)
    remedies = Column(JSON)  # List of remedies in the plan
    
    # Relationships
    user = relationship("User", back_populates="treatment_plans")
    progress_entries = relationship("TreatmentProgress", back_populates="treatment_plan", cascade="all, delete-orphan")

class TreatmentProgress(Base):
    """Tracks user's progress and adherence to treatment plan"""
    __tablename__ = 'treatment_progress'
    
    id = Column(Integer, primary_key=True)
    treatment_plan_id = Column(Integer, ForeignKey('treatment_plans.id'), nullable=False)
    day = Column(Integer, nullable=False)
    completed = Column(Boolean, default=False)
    notes = Column(Text)
    
    # Relationships
    treatment_plan = relationship("TreatmentPlan", back_populates="progress_entries")

# Create all tables
def create_tables():
    from sqlalchemy import inspect
    inspector = inspect(engine)
    
    # Check if tables exist before creating them
    existing_tables = inspector.get_table_names()
    if 'users' not in existing_tables:
        Base.metadata.create_all(engine)
    else:
        print("Tables already exist, skipping creation")

# Migrate users from JSON to database
def migrate_users_from_json():
    """Migrate existing users from JSON file to database"""
    # Check if users already exist in database
    session = Session()
    user_count = session.query(User).count()
    session.close()
    
    # If users already exist in the database, skip migration
    if user_count > 0:
        print("Users already exist in database, skipping migration")
        return
    
    if os.path.exists('users.json'):
        try:
            with open('users.json', 'r') as f:
                users_data = json.load(f)
                
            session = Session()
            migrated_count = 0
            
            for username, user_data in users_data.items():
                try:
                    # Check if user already exists
                    existing_user = session.query(User).filter_by(username=username).first()
                    if not existing_user:
                        # Create new user
                        new_user = User(
                            username=username,
                            password=user_data['password']  # Passwords are already hashed
                        )
                        session.add(new_user)
                        session.flush()  # To get the user ID
                        
                        # Create user profile
                        profile_data = user_data.get('profile', {})
                        new_profile = UserProfile(
                            user_id=new_user.id,
                            skin_type=profile_data.get('skin_type', ''),
                            acne_concern=profile_data.get('acne_concern', ''),
                            sensitivity=profile_data.get('sensitivity', 'Medium'),
                            budget=profile_data.get('budget', 'Medium'),
                            quiz_completed=profile_data.get('quiz_completed', False),
                            analysis_completed=profile_data.get('analysis_completed', False),
                            quiz_responses=profile_data.get('quiz_responses', {})
                        )
                        session.add(new_profile)
                        migrated_count += 1
                        session.commit()
                except Exception as user_error:
                    session.rollback()
                    print(f"Error migrating user {username}: {user_error}")
            
            session.close()
            print(f"Successfully migrated {migrated_count} users from JSON to database")
            
        except Exception as e:
            print(f"Error opening or parsing users.json: {e}")
    else:
        print("No users.json file found, skipping migration")

if __name__ == "__main__":
    create_tables()
    migrate_users_from_json()