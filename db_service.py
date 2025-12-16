from database import Session, User, UserProfile, SkinAnalysis, TreatmentPlan, TreatmentProgress
import datetime
import json

# User management functions
def get_user_by_username(username):
    """Get a user by username"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        return user
    finally:
        session.close()

def create_user(username, password):
    """Create a new user"""
    session = Session()
    try:
        # Check if user exists
        existing_user = session.query(User).filter_by(username=username).first()
        if existing_user:
            return False, "Username already exists. Please choose another."
        
        # Create new user
        hashed_pwd = User.hash_password(password)
        new_user = User(username=username, password=hashed_pwd)
        session.add(new_user)
        session.flush()  # To get the user ID
        
        # Create empty profile
        new_profile = UserProfile(
            user_id=new_user.id,
            skin_type="",
            acne_concern="",
            sensitivity="Medium",
            budget="Medium"
        )
        session.add(new_profile)
        
        session.commit()
        return True, "Registration successful! Please log in."
    except Exception as e:
        session.rollback()
        return False, f"Error creating user: {str(e)}"
    finally:
        session.close()

def authenticate_user(username, password):
    """Authenticate a user"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return False, "Username not found."
        
        hashed_pwd = User.hash_password(password)
        if user.password != hashed_pwd:
            return False, "Incorrect password."
        
        return True, "Login successful!"
    finally:
        session.close()

def get_user_profile(username):
    """Get user profile data"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if user and user.profile:
            # Convert SQLAlchemy object to dictionary
            profile = {
                'skin_type': user.profile.skin_type,
                'acne_concern': user.profile.acne_concern,
                'sensitivity': user.profile.sensitivity,
                'budget': user.profile.budget,
                'quiz_completed': user.profile.quiz_completed,
                'analysis_completed': user.profile.analysis_completed,
                'quiz_responses': user.profile.quiz_responses
            }
            return profile
        return None
    finally:
        session.close()

def update_user_profile(username, profile_data):
    """Update user profile data"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if user and user.profile:
            # Update profile fields
            for key, value in profile_data.items():
                if hasattr(user.profile, key):
                    setattr(user.profile, key, value)
            
            session.commit()
            return True
        return False
    except Exception as e:
        session.rollback()
        print(f"Error updating profile: {e}")
        return False
    finally:
        session.close()

# Skin analysis functions
def save_skin_analysis(username, analysis_data):
    """Save skin analysis results"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return False
        
        # Create new analysis entry
        new_analysis = SkinAnalysis(
            user_id=user.id,
            analysis_date=datetime.datetime.now().isoformat(),
            skin_type=analysis_data.get('skin_type', ''),
            acne_concern=analysis_data.get('acne_concern', ''),
            sensitivity=analysis_data.get('sensitivity', ''),
            detected_acne_spots=analysis_data.get('detected_acne_spots', 0),
            skin_redness=analysis_data.get('skin_redness', 0.0),
            skin_oiliness=analysis_data.get('skin_oiliness', 0.0)
        )
        session.add(new_analysis)
        
        # Update user profile to mark analysis as completed
        if user.profile:
            user.profile.analysis_completed = True
            user.profile.skin_type = analysis_data.get('skin_type', user.profile.skin_type)
            user.profile.acne_concern = analysis_data.get('acne_concern', user.profile.acne_concern)
            user.profile.sensitivity = analysis_data.get('sensitivity', user.profile.sensitivity)
        
        session.commit()
        return True
    except Exception as e:
        session.rollback()
        print(f"Error saving analysis: {e}")
        return False
    finally:
        session.close()

def get_latest_skin_analysis(username):
    """Get user's latest skin analysis"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return None
            
        # Get the most recent analysis
        latest_analysis = session.query(SkinAnalysis).filter_by(
            user_id=user.id
        ).order_by(SkinAnalysis.id.desc()).first()
        
        if latest_analysis:
            return {
                'skin_type': latest_analysis.skin_type,
                'acne_concern': latest_analysis.acne_concern,
                'sensitivity': latest_analysis.sensitivity,
                'detected_acne_spots': latest_analysis.detected_acne_spots,
                'skin_redness': latest_analysis.skin_redness,
                'skin_oiliness': latest_analysis.skin_oiliness,
                'analysis_date': latest_analysis.analysis_date
            }
        return None
    finally:
        session.close()

# Treatment plan functions
def create_treatment_plan(username, remedies):
    """Create a new treatment plan for a user"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return False
        
        # Create new treatment plan
        new_plan = TreatmentPlan(
            user_id=user.id,
            start_date=datetime.datetime.now().isoformat(),
            current_week=1,
            remedies=remedies
        )
        session.add(new_plan)
        
        # Create progress entries for the first week
        for day in range(1, 8):
            progress_entry = TreatmentProgress(
                treatment_plan_id=new_plan.id,
                day=day,
                completed=False
            )
            session.add(progress_entry)
        
        session.commit()
        return True
    except Exception as e:
        session.rollback()
        print(f"Error creating treatment plan: {e}")
        return False
    finally:
        session.close()

def get_active_treatment_plan(username):
    """Get user's active treatment plan"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return None
            
        # Get the most recent treatment plan
        active_plan = session.query(TreatmentPlan).filter_by(
            user_id=user.id
        ).order_by(TreatmentPlan.id.desc()).first()
        
        if active_plan:
            # Get progress for this plan
            progress_entries = session.query(TreatmentProgress).filter_by(
                treatment_plan_id=active_plan.id
            ).all()
            
            progress = {}
            for entry in progress_entries:
                progress[entry.day] = {
                    'completed': entry.completed,
                    'notes': entry.notes
                }
            
            return {
                'start_date': active_plan.start_date,
                'current_week': active_plan.current_week,
                'remedies': active_plan.remedies,
                'progress': progress
            }
        return None
    finally:
        session.close()

def update_treatment_progress(username, day, completed, notes=None):
    """Update treatment progress for a specific day"""
    session = Session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return False
            
        # Get the active treatment plan
        active_plan = session.query(TreatmentPlan).filter_by(
            user_id=user.id
        ).order_by(TreatmentPlan.id.desc()).first()
        
        if not active_plan:
            return False
            
        # Find progress entry for this day
        progress_entry = session.query(TreatmentProgress).filter_by(
            treatment_plan_id=active_plan.id,
            day=day
        ).first()
        
        if progress_entry:
            progress_entry.completed = completed
            if notes:
                progress_entry.notes = notes
            
            session.commit()
            return True
        return False
    except Exception as e:
        session.rollback()
        print(f"Error updating treatment progress: {e}")
        return False
    finally:
        session.close()

# Initialize database tables (call from app.py)
def init_database():
    """Initialize database tables and migrate existing users"""
    from database import create_tables, migrate_users_from_json
    create_tables()
    migrate_users_from_json()