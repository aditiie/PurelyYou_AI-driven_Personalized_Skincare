import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from model import recommend_products
from data import load_product_data, get_acne_types, get_skin_types
from utils import display_product, get_educational_content, get_before_after_examples
from skin_analyzer import analyze_skin_from_image
from ayurvedic_remedies import get_ayurvedic_remedies
import base64
import time
import json
import os
from db_service import (
    init_database, create_user, authenticate_user, get_user_profile, 
    update_user_profile, save_skin_analysis, get_latest_skin_analysis,
    create_treatment_plan, get_active_treatment_plan, update_treatment_progress
)

# Page configuration
st.set_page_config(
    page_title="Purely You - Personalized Skincare Journey",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Define custom CSS for a more attractive UI
def set_custom_theme():
    st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
        color: #333;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #e9ecef;
        border-radius: 4px 4px 0px 0px;
        padding: 10px 16px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #6c9a8b !important;
        color: white !important;
    }
    h1, h2, h3 {
        color: #2d6a4f;
    }
    .product-card {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .inr-price {
        color: #388e3c;
        font-weight: bold;
    }
    .remedy-card {
        background-color: #f0f7e6;
        border-left: 4px solid #2d6a4f;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 15px;
    }
    .image-upload-section {
        background-color: #e9f2ef;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .analysis-result {
        background-color: white;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 10px;
        background-color: #f5f5f5;
        border-radius: 5px;
        margin: 5px;
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #2d6a4f;
    }
    .metric-label {
        font-size: 14px;
        color: #666;
    }
    .auth-form {
        background-color: white;
        max-width: 450px;
        margin: 0 auto;
        padding: 30px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .login-heading {
        text-align: center;
        color: #2d6a4f;
        margin-bottom: 25px;
    }
    .btn-primary {
        background-color: #2d6a4f;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 16px;
        cursor: pointer;
    }
    .btn-primary:hover {
        background-color: #1b4332;
    }
    .btn-secondary {
        background-color: #e9ecef;
        color: #2d6a4f;
        border: 1px solid #2d6a4f;
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 16px;
        cursor: pointer;
    }
    .quiz-container {
        background-color: white;
        border-radius: 10px;
        padding: 25px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .progress-container {
        margin-bottom: 20px;
    }
    .question-container {
        margin-bottom: 20px;
    }
    .day-counter {
        background-color: #2d6a4f;
        color: white;
        border-radius: 50%;
        width: 36px;
        height: 36px;
        display: inline-flex;
        justify-content: center;
        align-items: center;
        margin-right: 10px;
    }
    .product-link {
        color: #0366d6;
        text-decoration: none;
    }
    .product-link:hover {
        text-decoration: underline;
    }
    </style>
    """, unsafe_allow_html=True)

# Apply custom theme
set_custom_theme()

# Initialize the database on app startup
init_database()

# Add a helper function to save skin analysis results
def save_analysis_results(username, results):
    """Save skin analysis results to the database"""
    if username and results:
        # Save to database
        save_skin_analysis(username, results)
        
        # Update user profile with skin type and concern
        update_user_profile(username, {
            'skin_type': results.get('skin_type', ''),
            'acne_concern': results.get('acne_concern', ''),
            'sensitivity': results.get('sensitivity', 'Medium'),
            'analysis_completed': True
        })
        return True
    return False

# Add a helper function to create a treatment plan
def create_user_treatment_plan(username, acne_concern):
    """Create a treatment plan based on user's acne concern"""
    # Get ayurvedic remedies for the concern
    remedies = get_ayurvedic_remedies(acne_concern)
    if username and remedies:
        # Save to database
        create_treatment_plan(username, remedies)
        return True
    return False

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if 'username' not in st.session_state:
    st.session_state.username = ""

if 'page' not in st.session_state:
    st.session_state.page = "login"

if 'user_inputs' not in st.session_state:
    st.session_state.user_inputs = {
        'skin_type': '',
        'acne_concern': '',
        'sensitivity': 'Medium',
        'budget': 'Medium'
    }

if 'analyzed_image' not in st.session_state:
    st.session_state.analyzed_image = False

if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None

if 'quiz_step' not in st.session_state:
    st.session_state.quiz_step = 0

if 'quiz_responses' not in st.session_state:
    st.session_state.quiz_responses = {}

# Function to convert USD to INR
def usd_to_inr(usd_price, conversion_rate=83.0):  # Using an approximate conversion rate
    return usd_price * conversion_rate

# Navigation functions
def go_to_page(page_name):
    st.session_state.page = page_name
    
def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.page = "login"
    st.session_state.quiz_step = 0
    st.session_state.quiz_responses = {}
    st.session_state.analyzed_image = False
    st.session_state.analysis_results = None
    
def next_quiz_step():
    st.session_state.quiz_step += 1
    
def go_to_quiz_step(step):
    st.session_state.quiz_step = step

# Header with logo when logged in
def show_header():
    col1, col2, col3 = st.columns([1, 5, 1])
    with col1:
        st.markdown("<div style='font-size:45px; text-align:right;'>🌿</div>", unsafe_allow_html=True)
    with col2:
        st.title("Purely You - Your Natural Skincare Journey")
        st.markdown("<p style='font-size:18px; color:#5a5a5a;'>Personalized recommendations for your unique skin needs</p>", unsafe_allow_html=True)
    with col3:
        if st.session_state.logged_in:
            st.markdown(f"<p style='text-align:right; padding-top:10px;'>Hello, <b>{st.session_state.username}</b>!<br><a href='#' onclick='logout()'>Logout</a></p>", unsafe_allow_html=True)
            if st.button("Logout"):
                logout()
                st.rerun()

# Add a colorful separator
def show_separator():
    st.markdown("<div style='height: 3px; background: linear-gradient(90deg, #2d6a4f, #e9f2ef, #2d6a4f); margin-bottom: 20px;'></div>", unsafe_allow_html=True)

# Main application structure
# Define quiz questions
def get_quiz_questions():
    return [
        {
            "question": "How would you describe your skin type?",
            "type": "radio",
            "options": ["Dry", "Oily", "Combination", "Normal", "Not sure"]
        },
        {
            "question": "What is your primary skin concern related to acne?",
            "type": "radio",
            "options": ["Blackheads", "Whiteheads", "Papules", "Pustules", "Cystic Acne", "Hormonal Acne", "Adult Acne"]
        },
        {
            "question": "How would you rate your skin's sensitivity?",
            "type": "radio",
            "options": ["Low", "Medium", "High"]
        },
        {
            "question": "How often do you experience breakouts?",
            "type": "radio",
            "options": ["Rarely", "Occasionally", "Frequently", "Constantly"]
        },
        {
            "question": "Where do you typically get acne?",
            "type": "multiselect",
            "options": ["Forehead", "Cheeks", "Chin", "Jawline", "Nose", "Back", "Chest"]
        },
        {
            "question": "What is your skincare budget preference?",
            "type": "radio",
            "options": ["Low", "Medium", "High"]
        },
        {
            "question": "Do you have any known allergies to skincare ingredients?",
            "type": "text",
            "placeholder": "List any allergies or sensitivities..."
        },
        {
            "question": "How many hours of sleep do you typically get per night?",
            "type": "radio",
            "options": ["Less than 5 hours", "5-6 hours", "7-8 hours", "More than 8 hours"]
        },
        {
            "question": "How would you describe your diet?",
            "type": "radio",
            "options": ["High in processed foods", "Balanced", "Mostly plant-based", "High in dairy", "High in sugar"]
        },
        {
            "question": "How much water do you drink daily?",
            "type": "radio",
            "options": ["Less than 1 liter", "1-2 liters", "More than 2 liters"]
        }
    ]

# Login page
def show_login_page():
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("assets/LOGIN page img.jpeg", use_column_width=True)
    
    with col2:
        st.markdown("<div class='auth-form'>", unsafe_allow_html=True)
        st.markdown("<h1 class='login-heading'>Welcome to Purely You</h1>", unsafe_allow_html=True)
        
        login_tab, signup_tab = st.tabs(["Login", "Sign Up"])
        
        with login_tab:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                login_button = st.form_submit_button("Login")
                
                if login_button:
                    if username and password:
                        success, message = authenticate_user(username, password)
                        if success:
                            st.session_state.logged_in = True
                            st.session_state.username = username
                            # Load user profile data
                            profile = get_user_profile(username)
                            if profile:
                                st.session_state.user_inputs = {
                                    'skin_type': profile.get('skin_type', ''),
                                    'acne_concern': profile.get('acne_concern', ''),
                                    'sensitivity': profile.get('sensitivity', 'Medium'),
                                    'budget': profile.get('budget', 'Medium')
                                }
                                
                                # Check if quiz is completed
                                if profile.get('quiz_completed', False):
                                    st.session_state.page = "dashboard"
                                else:
                                    st.session_state.page = "quiz"
                                    
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
                    else:
                        st.warning("Please enter both username and password.")
        
        with signup_tab:
            with st.form("signup_form"):
                new_username = st.text_input("Choose a Username")
                new_password = st.text_input("Choose a Password", type="password")
                confirm_password = st.text_input("Confirm Password", type="password")
                signup_button = st.form_submit_button("Sign Up")
                
                if signup_button:
                    if new_username and new_password:
                        if new_password != confirm_password:
                            st.error("Passwords do not match.")
                        else:
                            success, message = create_user(new_username, new_password)
                            if success:
                                st.success(message)
                            else:
                                st.error(message)
                    else:
                        st.warning("Please fill in all fields.")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
    st.markdown("""
    <div style='text-align: center; margin-top: 20px;'>
        <p style='color: #2d6a4f; font-style: italic;'>
            "Our natural remedies help you restore your skin's natural balance and beauty."
        </p>
    </div>
    """, unsafe_allow_html=True)

# Skin quiz page
def show_quiz_page():
    show_header()
    show_separator()
    
    st.markdown("<h2 style='text-align: center;'>Your Personalized Skin Assessment</h2>", unsafe_allow_html=True)
    
    questions = get_quiz_questions()
    total_questions = len(questions) + 1  # +1 for the image upload step
    
    # Show progress
    st.markdown("<div class='quiz-container'>", unsafe_allow_html=True)
    st.markdown("<div class='progress-container'>", unsafe_allow_html=True)
    progress = st.session_state.quiz_step / total_questions
    st.progress(progress)
    st.markdown(f"Question {st.session_state.quiz_step + 1} of {total_questions}", unsafe_allow_html=False)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Display current question or image upload
    if st.session_state.quiz_step < len(questions):
        current_question = questions[st.session_state.quiz_step]
        
        st.markdown("<div class='question-container'>", unsafe_allow_html=True)
        st.markdown(f"### {current_question['question']}")
        
        # Different input types based on question type
        if current_question['type'] == 'radio':
            response = st.radio("Select one:", current_question['options'], key=f"q{st.session_state.quiz_step}")
            st.session_state.quiz_responses[st.session_state.quiz_step] = response
        
        elif current_question['type'] == 'multiselect':
            response = st.multiselect("Select all that apply:", current_question['options'], key=f"q{st.session_state.quiz_step}")
            st.session_state.quiz_responses[st.session_state.quiz_step] = response
        
        elif current_question['type'] == 'text':
            response = st.text_area("Your answer:", placeholder=current_question.get('placeholder', ''), key=f"q{st.session_state.quiz_step}")
            st.session_state.quiz_responses[st.session_state.quiz_step] = response
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Navigation buttons
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if st.session_state.quiz_step > 0:
                if st.button("Previous"):
                    st.session_state.quiz_step -= 1
                    st.rerun()
        
        with col2:
            if st.button("Next"):
                next_quiz_step()
                st.rerun()
    
    else:
        # Final step - Image upload
        st.markdown("<div class='image-upload-section'>", unsafe_allow_html=True)
        st.markdown("### Upload a Photo of Your Skin Concern")
        st.markdown("This will help us better analyze your skin condition and provide more personalized recommendations.")
        
        uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
        
        if uploaded_file is not None:
            # Display the uploaded image
            image_bytes = uploaded_file.getvalue()
            st.image(image_bytes, caption="Uploaded Image", use_container_width=True)
            
            # Analyze button
            if st.button("Analyze My Skin"):
                with st.spinner("Analyzing your skin..."):
                    # Call the skin analyzer function
                    analysis_results = analyze_skin_from_image(image_bytes)
                    st.session_state.analysis_results = analysis_results
                    st.session_state.analyzed_image = True
                    
                    # Update user inputs with analysis results
                    st.session_state.user_inputs = {
                        'skin_type': analysis_results['skin_type'],
                        'acne_concern': analysis_results['acne_concern'],
                        'sensitivity': analysis_results['sensitivity'],
                        'budget': st.session_state.quiz_responses.get(5, 'Medium')  # Get budget from quiz
                    }
                    
                    # Process and save quiz results
                    if st.session_state.username:
                        # Save analysis results to database
                        save_analysis_results(st.session_state.username, analysis_results)
                        
                        # Update profile with quiz responses
                        update_user_profile(st.session_state.username, {
                            "budget": st.session_state.quiz_responses.get(5, 'Medium'),
                            "quiz_completed": True,
                            "quiz_responses": st.session_state.quiz_responses
                        })
                    
                    # Go to results page
                    st.session_state.page = "results"
                    st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Skip image upload
        if st.button("Skip this step"):
            # Process quiz results without image analysis
            skin_type_response = st.session_state.quiz_responses.get(0, "Combination")
            acne_concern_response = st.session_state.quiz_responses.get(1, "Blackheads")
            sensitivity_response = st.session_state.quiz_responses.get(2, "Medium")
            budget_response = st.session_state.quiz_responses.get(5, "Medium")
            
            # Map quiz responses to skin profile
            skin_type_map = {
                "Dry": "Dry", 
                "Oily": "Oily", 
                "Combination": "Combination", 
                "Normal": "Normal",
                "Not sure": "Combination"
            }
            
            st.session_state.user_inputs = {
                'skin_type': skin_type_map.get(skin_type_response, "Combination"),
                'acne_concern': acne_concern_response,
                'sensitivity': sensitivity_response,
                'budget': budget_response
            }
            
            # Save profile data
            if st.session_state.username:
                update_user_profile(st.session_state.username, {
                    "skin_type": st.session_state.user_inputs['skin_type'],
                    "acne_concern": st.session_state.user_inputs['acne_concern'],
                    "sensitivity": st.session_state.user_inputs['sensitivity'],
                    "budget": st.session_state.user_inputs['budget'],
                    "quiz_completed": True,
                    "analysis_completed": False,
                    "quiz_responses": st.session_state.quiz_responses
                })
            
            # Go to results page
            st.session_state.page = "results"
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

# Results page with recommendations
def show_results_page():
    show_header()
    show_separator()
    
    st.markdown("<h2 style='text-align: center;'>Your Personalized Skincare Results</h2>", unsafe_allow_html=True)
    
    # Display analysis results if available
    if st.session_state.analyzed_image and st.session_state.analysis_results is not None:
        st.markdown("<div class='analysis-result' style='margin-bottom: 30px;'>", unsafe_allow_html=True)
        st.markdown("<h3>Your Skin Analysis Results</h3>", unsafe_allow_html=True)
        
        # Create three columns for the main metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">🔍</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.analysis_results['skin_type']}</span><br>
                <span style="color: #666;">Skin Type</span>
            </div>
            """, unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">🔎</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.analysis_results['acne_concern']}</span><br>
                <span style="color: #666;">Primary Concern</span>
            </div>
            """, unsafe_allow_html=True)
            
        with col3:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">👍</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.analysis_results['sensitivity']}</span><br>
                <span style="color: #666;">Sensitivity Level</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Create two columns for severity and properties
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h4>Acne Severity Assessment</h4>", unsafe_allow_html=True)
            
            # Create a gauge for acne severity
            acne_severity = min(st.session_state.analysis_results['detected_acne_spots'] / 50, 1.0)
            st.progress(acne_severity)
            severity_level = "Low" if acne_severity < 0.33 else "Moderate" if acne_severity < 0.66 else "High"
            st.markdown(f"<p style='text-align: center;'><b>Severity: {severity_level}</b></p>", unsafe_allow_html=True)
            
        with col2:
            st.markdown("<h4>Skin Properties</h4>", unsafe_allow_html=True)
            
            # Display skin oiliness
            oiliness = st.session_state.analysis_results['skin_oiliness']
            st.markdown("<p><b>Skin Oiliness:</b></p>", unsafe_allow_html=True)
            st.progress(oiliness)
            st.markdown(f"<p style='text-align: center;'>{int(oiliness * 100)}%</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Display user's skin profile
    else:
        st.markdown("<div class='analysis-result' style='margin-bottom: 30px;'>", unsafe_allow_html=True)
        st.markdown("<h3>Your Skin Profile</h3>", unsafe_allow_html=True)
        
        # Create three columns for the main metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">🔍</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.user_inputs['skin_type']}</span><br>
                <span style="color: #666;">Skin Type</span>
            </div>
            """, unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">🔎</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.user_inputs['acne_concern']}</span><br>
                <span style="color: #666;">Primary Concern</span>
            </div>
            """, unsafe_allow_html=True)
            
        with col3:
            st.markdown(f"""
            <div style="text-align: center;">
                <span style="font-size: 24px; color: #2d6a4f;">👍</span><br>
                <span style="font-size: 20px; font-weight: bold;">{st.session_state.user_inputs['sensitivity']}</span><br>
                <span style="color: #666;">Sensitivity Level</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Create tabs for remedies and products
    remedy_tab, product_tab = st.tabs(["Natural Remedies", "Recommended Products"])
    
    with remedy_tab:
        st.markdown("<h3>🌿 Recommended Ayurvedic Remedies</h3>", unsafe_allow_html=True)
        ayurvedic_remedies = get_ayurvedic_remedies(st.session_state.user_inputs['acne_concern'])
        
        if ayurvedic_remedies:
            st.markdown(f"""
            <div style='background-color: #e9f2ef; padding: 15px; border-radius: 5px; margin-bottom: 20px;'>
                <p><strong>Note:</strong> These natural remedies can help improve your {st.session_state.user_inputs['acne_concern'].lower()}. 
                For best results, follow the recommended treatment schedule and be consistent. If you don't see improvement after 3-4 weeks, 
                consider consulting a dermatologist.</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Create a treatment plan with daily schedule
            st.markdown("### Your 4-Week Treatment Plan")
            st.markdown("Follow this schedule for optimal results:")
            
            weeks = 4
            for week in range(1, weeks+1):
                st.markdown(f"<h4>Week {week}</h4>", unsafe_allow_html=True)
                
                # Alternate between remedies during the week
                days_col1, days_col2 = st.columns(2)
                
                with days_col1:
                    for day in range(1, 4):
                        remedy_index = (week + day) % len(ayurvedic_remedies)
                        remedy = ayurvedic_remedies[remedy_index]
                        
                        st.markdown(f"""
                        <div class='remedy-card'>
                            <span class='day-counter'>{day}</span>
                            <strong>Day {day}:</strong> {remedy['name']}
                            <ul>
                                <li>Apply in the evening after cleansing</li>
                                <li>Leave on for {15 + (remedy_index * 5)} minutes</li>
                                <li>Rinse with lukewarm water</li>
                            </ul>
                        </div>
                        """, unsafe_allow_html=True)
                
                with days_col2:
                    for day in range(4, 8):
                        remedy_index = (week + day) % len(ayurvedic_remedies)
                        remedy = ayurvedic_remedies[remedy_index]
                        
                        st.markdown(f"""
                        <div class='remedy-card'>
                            <span class='day-counter'>{day}</span>
                            <strong>Day {day}:</strong> {remedy['name']}
                            <ul>
                                <li>Apply in the evening after cleansing</li>
                                <li>Leave on for {15 + (remedy_index * 5)} minutes</li>
                                <li>Rinse with lukewarm water</li>
                            </ul>
                        </div>
                        """, unsafe_allow_html=True)
            
            # Expected outcomes
            st.markdown("### Expected Results")
            
            # Create a chart showing expected improvement over time
            if ayurvedic_remedies and len(ayurvedic_remedies) > 0:
                # Get the first remedy to use its expected results
                selected_remedy = ayurvedic_remedies[0]
                
                if 'expected_results' in selected_remedy:
                    # Extract data from expected results
                    weeks = ['Week 1', 'Week 2', 'Week 4']
                    improvement_levels = [30, 60, 90]  # Default values
                    
                    # If we have specific expected results data
                    expected_results = selected_remedy.get('expected_results', {})
                    descriptions = [
                        expected_results.get('week1', 'Initial improvement'),
                        expected_results.get('week2', 'Continued improvement'),
                        expected_results.get('week4', 'Significant improvement')
                    ]
                    
                    # Create tabs for chart and text descriptions
                    chart_tab, text_tab = st.tabs(["Visual Progress", "Detailed Description"])
                    
                    with chart_tab:
                        # Create a line chart for improvement over time
                        fig = px.line(
                            x=weeks, 
                            y=improvement_levels,
                            markers=True,
                            labels={"x": "Treatment Duration", "y": "Improvement (%)"},
                            title=f"Expected Improvement Using {selected_remedy['name']}"
                        )
                        
                        # Customize the chart to match the app's theme
                        fig.update_traces(line_color="#2d6a4f", line_width=3)
                        fig.update_layout(
                            plot_bgcolor="white",
                            title_font_color="#2d6a4f",
                            title_x=0.5,
                            height=400
                        )
                        
                        # Add an area fill below the line
                        fig.update_traces(fill='tozeroy', fillcolor='rgba(108, 154, 139, 0.3)')
                        
                        # Display the chart
                        st.plotly_chart(fig, use_container_width=True)
                    
                    with text_tab:
                        # Create columns for weeks
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.markdown(f"""
                            <div style='background-color: #e9f2ef; padding: 15px; border-radius: 10px; height: 200px;'>
                                <h4>Week 1:</h4>
                                <p>{descriptions[0]}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                        with col2:
                            st.markdown(f"""
                            <div style='background-color: #d0e8e0; padding: 15px; border-radius: 10px; height: 200px;'>
                                <h4>Week 2:</h4>
                                <p>{descriptions[1]}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                        with col3:
                            st.markdown(f"""
                            <div style='background-color: #b3d9c7; padding: 15px; border-radius: 10px; height: 200px;'>
                                <h4>Week 4:</h4>
                                <p>{descriptions[2]}</p>
                            </div>
                            """, unsafe_allow_html=True)
                
                # Add a bar chart comparing this remedy to pharmaceutical options
                st.markdown("### Effectiveness Comparison")
                
                comparison_categories = ['Natural Remedy Effectiveness', 'Skin Irritation Risk', 'Cost Effectiveness']
                
                natural_values = [85, 25, 90]  # Effectiveness, Irritation Risk, Cost-effectiveness
                pharmaceutical_values = [90, 65, 40]
                
                comparison_df = pd.DataFrame({
                    'Category': comparison_categories * 2,
                    'Score': natural_values + pharmaceutical_values,
                    'Type': ['Ayurvedic Remedies'] * 3 + ['Pharmaceutical Options'] * 3
                })
                
                fig = px.bar(
                    comparison_df, 
                    x='Category', 
                    y='Score', 
                    color='Type',
                    barmode='group',
                    title='Ayurvedic Remedies vs Pharmaceutical Options',
                    color_discrete_map={'Ayurvedic Remedies': '#2d6a4f', 'Pharmaceutical Options': '#919191'}
                )
                
                fig.update_layout(
                    plot_bgcolor="white",
                    title_font_color="#2d6a4f",
                    title_x=0.5,
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            # Warning about irritation
            st.markdown("""
            <div style='background-color: #f8d7da; padding: 15px; border-radius: 5px; margin-top: 15px;'>
                <p><strong>Important:</strong> If you experience any irritation, discontinue use immediately. If you don't see improvement after 4 weeks of consistent use, we recommend consulting a dermatologist for professional advice.</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Detailed remedy information
            st.markdown("### Detailed Remedy Information")
            for remedy in ayurvedic_remedies:
                with st.expander(f"{remedy['name']} - Details"):
                    st.markdown(f"#### {remedy['name']}")
                    
                    # Ingredients
                    st.markdown("**Ingredients:**")
                    for ingredient in remedy['ingredients']:
                        st.markdown(f"- {ingredient}")
                    
                    # Preparation and usage
                    st.markdown(f"**How to prepare:** {remedy['preparation']}")
                    st.markdown(f"**Use:** {remedy['frequency']}")
                    st.markdown(f"**Benefits:** {remedy['benefits']}")
                    
                    # Why it works for your condition
                    st.markdown(f"**Why it works for {st.session_state.user_inputs['acne_concern']}:**")
                    
                    # Generate explanation based on the concern and remedy
                    if "Tulsi" in remedy['name'] or "Neem" in remedy['name']:
                        st.markdown("This remedy contains powerful antibacterial ingredients that help fight acne-causing bacteria. The anti-inflammatory properties help reduce redness and swelling associated with your concern.")
                    elif "Clay" in remedy['name'] or "Earth" in remedy['name']:
                        st.markdown("This remedy helps draw out impurities from clogged pores, absorb excess oil, and reduce inflammation - all essential for treating your skin concerns.")
                    elif "Turmeric" in remedy['name']:
                        st.markdown("Turmeric's powerful anti-inflammatory and antibacterial properties make it particularly effective for your skin concern. It helps reduce redness, kill acne-causing bacteria, and promote healing.")
                    else:
                        st.markdown("This remedy's unique combination of ingredients addresses multiple factors of your skin concern - reducing inflammation, fighting bacteria, and supporting skin healing.")
        else:
            st.info("No specific Ayurvedic remedies found for your concern. Please check the recommendations tab for product suggestions.")
    
    with product_tab:
        st.markdown("<h3>Recommended Products</h3>", unsafe_allow_html=True)
        
        # Get product recommendations
        products_df = load_product_data()
        
        # Get recommendations based on user inputs
        recommended_products = recommend_products(
            products_df,
            st.session_state.user_inputs['skin_type'],
            st.session_state.user_inputs['acne_concern'],
            st.session_state.user_inputs['sensitivity'],
            st.session_state.user_inputs['budget']
        )
        
        if recommended_products.empty:
            st.warning("No products found matching your criteria. Please try adjusting your preferences.")
        else:
            # Filter options
            with st.expander("Filter Recommendations"):
                # Product category filter
                if len(recommended_products['category'].unique()) > 1:
                    selected_categories = st.multiselect(
                        "Filter by Product Category",
                        options=sorted(recommended_products['category'].unique()),
                        default=sorted(recommended_products['category'].unique())
                    )
                    if selected_categories:
                        filtered_products = recommended_products[recommended_products['category'].isin(selected_categories)]
                    else:
                        filtered_products = recommended_products
                else:
                    filtered_products = recommended_products
                
                # Price range filter - show in INR
                if len(filtered_products) > 0:
                    min_price_inr = int(usd_to_inr(filtered_products['price'].min()))
                    max_price_inr = int(usd_to_inr(filtered_products['price'].max()))
                    if min_price_inr < max_price_inr:
                        price_range_inr = st.slider(
                            "Price Range (₹)",
                            min_value=min_price_inr,
                            max_value=max_price_inr,
                            value=(min_price_inr, max_price_inr)
                        )
                        # Convert back to USD for filtering
                        price_range_usd = (price_range_inr[0] / 83.0, price_range_inr[1] / 83.0)
                        filtered_products = filtered_products[
                            (filtered_products['price'] >= price_range_usd[0]) & 
                            (filtered_products['price'] <= price_range_usd[1])
                        ]
            
            # Display products
            if len(filtered_products) > 0:
                for i, (_, product) in enumerate(filtered_products.iterrows()):
                    st.markdown("<div class='product-card'>", unsafe_allow_html=True)
                    
                    # Product header
                    col1, col2 = st.columns([1, 3])
                    
                    with col1:
                        st.markdown(f"### {product['brand']}")
                        
                        # Display rating as stars
                        stars = "★" * int(product['rating']) + "☆" * (5 - int(product['rating']))
                        st.markdown(f"**Rating:** {stars} ({product['rating']})")
                        
                        # Display price in both USD and INR
                        inr_price = usd_to_inr(product['price'])
                        st.markdown(f"**Price:** ${product['price']:.2f}")
                        st.markdown(f"<span class='inr-price'>**Price (INR):** ₹{inr_price:.2f}</span>", unsafe_allow_html=True)
                        
                    with col2:
                        st.markdown(f"## {product['name']}")
                        
                        # Add product link using official website from data
                        if 'official_website' in product and product['official_website']:
                            official_url = product['official_website']
                            
                            # Ensure the URL is valid and properly formatted
                            if not official_url.startswith(('http://', 'https://')):
                                official_url = 'https://' + official_url
                                
                            st.markdown(f"<a href='{official_url}' target='_blank' class='product-link'>Visit Official Product Page</a>", unsafe_allow_html=True)
                        else:
                            # Instead of a potentially 404 link, provide brand website
                            brand_websites = {
                                'Himalaya Herbals': 'https://himalayawellness.in',
                                'Biotique': 'https://www.biotique.com',
                                'Mamaearth': 'https://mamaearth.in',
                                'Kama Ayurveda': 'https://www.kamaayurveda.com',
                                'Forest Essentials': 'https://www.forestessentialsindia.com',
                                'Khadi Natural': 'https://khadinatural.com',
                                'Juicy Chemistry': 'https://juicychemistry.com',
                                'Dr. Sheth\'s': 'https://www.drsheths.com',
                                'Kerala Ayurveda': 'https://keralaayurveda.store',
                                'Lotus Herbals': 'https://lotusherbals.com',
                                'Plum': 'https://plumgoodness.com',
                                'CeraVe': 'https://www.cerave.com',
                                'La Roche-Posay': 'https://www.laroche-posay.us',
                                'The Ordinary': 'https://theordinary.com',
                                'Neutrogena': 'https://www.neutrogena.com',
                                'Differin': 'https://www.differin.com',
                                'Innisfree': 'https://www.innisfree.com'
                            }
                            
                            brand = product['brand']
                            if brand in brand_websites:
                                brand_url = brand_websites[brand]
                                st.markdown(f"<a href='{brand_url}' target='_blank' class='product-link'>Visit Brand Website</a>", unsafe_allow_html=True)
                            else:
                                # Generic link that won't cause 404
                                st.markdown("<span class='product-link'>Contact brand for purchase information</span>", unsafe_allow_html=True)
                        
                        st.markdown(f"**Category:** {product['category']}")
                        st.markdown(product['description'])
                    
                    # Product details
                    with st.expander("View Product Details"):
                        # Display key ingredients
                        st.markdown("### Key Ingredients")
                        ingredients_list = ", ".join(product['key_ingredients'])
                        st.markdown(ingredients_list)
                        
                        # Display concerns it addresses
                        st.markdown("### Treats")
                        concerns_list = ", ".join(product['treats_concerns'])
                        st.markdown(concerns_list)
                        
                        # Display suitable skin types
                        st.markdown("### Suitable For")
                        suitable_list = ", ".join(product['suitable_for'])
                        st.markdown(suitable_list)
                        
                        # How to use
                        st.markdown("### How to Use")
                        usage_instructions = {
                            "Cleanser": "Apply to damp skin, massage gently in circular motions, then rinse thoroughly with lukewarm water. Use morning and evening.",
                            "Serum": "Apply a few drops to clean, dry skin. Gently pat into skin until absorbed. Use before moisturizer.",
                            "Moisturizer": "Apply to clean skin morning and/or evening after serums. Use a pea-sized amount and gently massage until absorbed.",
                            "Spot Treatment": "Apply a small amount directly to blemishes after cleansing and moisturizing. Use once or twice daily.",
                            "Toner": "After cleansing, apply to a cotton pad and sweep across face and neck. Allow to dry before applying other products.",
                            "Mask": "Apply to clean skin, leave on for the recommended time, then rinse thoroughly. Use 1-3 times per week depending on skin needs."
                        }
                        
                        if product['category'] in usage_instructions:
                            st.markdown(usage_instructions[product['category']])
                        else:
                            st.markdown("Apply as directed on the product packaging.")
                    
                    st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.warning("No products match your selected filters. Please adjust your criteria.")
    
    # Navigation buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Retake Skin Quiz"):
            st.session_state.quiz_step = 0
            st.session_state.quiz_responses = {}
            st.session_state.page = "quiz"
            st.rerun()
    
    with col2:
        if st.button("Go to Education"):
            st.session_state.page = "education"
            st.rerun()

# Education page
def show_education_page():
    show_header()
    show_separator()
    
    st.markdown("<h2 style='text-align: center;'>Understanding Your Skin</h2>", unsafe_allow_html=True)
    
    # Create tabs for different educational content
    acne_tab, prevention_tab, skin_types_tab, dermatologist_tab = st.tabs(["Acne Education", "Prevention Tips", "Skin Types", "Find a Dermatologist"])
    
    with acne_tab:
        # Educational content about acne
        acne_types = get_acne_types()
        selected_info = st.selectbox("Learn about:", acne_types)
        
        # Get and display educational content
        education_content = get_educational_content(selected_info)
        
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        st.markdown(f"<h3>{selected_info}</h3>", unsafe_allow_html=True)
        st.markdown(education_content['description'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h4>Common Causes</h4>", unsafe_allow_html=True)
            for cause in education_content['causes']:
                st.markdown(f"- {cause}")
        
        with col2:
            st.markdown("<h4>Recommended Ingredients</h4>", unsafe_allow_html=True)
            for ingredient in education_content['recommended_ingredients']:
                st.markdown(f"- **{ingredient['name']}**: {ingredient['benefit']}")
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Display acne types diagram
        st.markdown("<h3>Visual Guide to Acne Types</h3>", unsafe_allow_html=True)
        st.image("assets/acne_types.svg", use_container_width=True)
        
        # Ingredients effectiveness visualization
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        st.markdown("<h3>Effectiveness of Active Ingredients</h3>", unsafe_allow_html=True)
        
        # Create sample data for the visualization
        ingredients = ["Salicylic Acid", "Benzoyl Peroxide", "Retinoids", "Niacinamide", "Azelaic Acid"]
        acne_categories = ["Whiteheads", "Blackheads", "Papules", "Pustules", "Cystic Acne"]
        
        effectiveness_data = {
            "Salicylic Acid": [0.8, 0.9, 0.6, 0.5, 0.3],
            "Benzoyl Peroxide": [0.5, 0.4, 0.8, 0.9, 0.7],
            "Retinoids": [0.7, 0.8, 0.7, 0.6, 0.8],
            "Niacinamide": [0.6, 0.5, 0.7, 0.6, 0.5],
            "Azelaic Acid": [0.5, 0.6, 0.7, 0.7, 0.6]
        }
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        x = np.arange(len(acne_categories))
        width = 0.15
        multiplier = 0
        
        for ingredient, effectiveness in effectiveness_data.items():
            offset = width * multiplier
            rects = ax.bar(x + offset, effectiveness, width, label=ingredient)
            multiplier += 1
        
        ax.set_ylabel('Effectiveness Score')
        ax.set_title('Effectiveness of Ingredients by Acne Type')
        ax.set_xticks(x + width * 2)
        ax.set_xticklabels(acne_categories)
        ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=3)
        ax.set_ylim(0, 1)
        
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with prevention_tab:
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        st.markdown("<h3>Acne Prevention Tips</h3>", unsafe_allow_html=True)
        
        # Daily habits section
        st.markdown("<h4>Daily Habits for Clearer Skin</h4>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            #### Skincare Routine
            * **Cleanse twice daily** with a gentle, pH-balanced cleanser
            * **Don't over-wash** - more than twice daily can irritate skin
            * **Exfoliate 1-2 times weekly** (not daily) to remove dead skin cells
            * **Moisturize after washing** even if you have oily skin
            * **Use sunscreen daily** (SPF 30 or higher) to prevent hyperpigmentation
            
            #### Product Selection
            * **Choose non-comedogenic products** that won't clog pores
            * **Look for oil-free formulations** if you have oily skin
            * **Avoid known irritants** like alcohol, fragrance, and essential oils if you have sensitive skin
            * **Introduce new products gradually** - one at a time, with 1-2 weeks between
            """)
        
        with col2:
            st.markdown("""
            #### Lifestyle Factors
            * **Change pillowcases 1-2 times weekly** to reduce bacteria exposure
            * **Keep hair off your face**, especially if you use styling products
            * **Don't pick or pop pimples** as this can lead to scarring
            * **Clean phone screens regularly** as they collect bacteria
            * **Avoid touching your face** throughout the day
            
            #### Diet & Hydration
            * **Drink plenty of water** (at least 8 glasses daily)
            * **Limit dairy, sugar, and high-glycemic foods** if they trigger breakouts
            * **Eat more omega-3 fatty acids** found in fish, walnuts, and flaxseeds
            * **Consume antioxidant-rich foods** like fruits, vegetables, and green tea
            """)
        
        # Stress management section
        st.markdown("<h4>Stress Management</h4>", unsafe_allow_html=True)
        st.markdown("""
        Stress triggers hormonal changes that can increase sebum production and inflammation, leading to breakouts. Consider these stress-reduction techniques:
        
        * **Regular exercise** - at least 30 minutes most days of the week
        * **Meditation or deep breathing exercises** - even 5-10 minutes daily can help
        * **Adequate sleep** - aim for 7-8 hours per night
        * **Yoga or stretching** to reduce physical tension
        * **Time in nature** which has been shown to reduce stress hormones
        """)
        
        # Signs to see a dermatologist
        st.markdown("<h4>When to See a Dermatologist</h4>", unsafe_allow_html=True)
        st.markdown("""
        Consider consulting a dermatologist if:
        
        * Your acne is severe, painful, or cystic
        * Over-the-counter treatments haven't worked after 2-3 months
        * Your acne is causing scarring
        * You experience sudden onset of adult acne
        * Your acne is affecting your self-esteem or mental health
        
        A dermatologist can provide prescription treatments and professional procedures that may be more effective for persistent acne.
        """)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with skin_types_tab:
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        st.markdown("<h3>Understanding Skin Types</h3>", unsafe_allow_html=True)
        
        skin_types = {
            "Dry": {
                "characteristics": [
                    "Feels tight or rough",
                    "May have flaking or peeling",
                    "Small, nearly invisible pores",
                    "Fine lines and wrinkles more visible",
                    "Prone to irritation and redness"
                ],
                "causes": [
                    "Insufficient sebum (natural oil) production",
                    "Reduced natural moisturizing factors",
                    "Environmental factors (low humidity, cold weather)",
                    "Age (oil production decreases with age)",
                    "Genetics"
                ],
                "care_tips": [
                    "Use gentle, creamy cleansers that don't strip oils",
                    "Look for hydrating ingredients like hyaluronic acid, glycerin, and ceramides",
                    "Apply moisturizer to damp skin to lock in hydration",
                    "Consider using facial oils",
                    "Avoid hot water when washing face"
                ]
            },
            "Oily": {
                "characteristics": [
                    "Shiny appearance, especially in T-zone",
                    "Enlarged, visible pores",
                    "Prone to blackheads and pimples",
                    "Skin feels greasy by midday",
                    "Makeup tends to slide off"
                ],
                "causes": [
                    "Overactive sebaceous glands",
                    "Hormonal fluctuations",
                    "Genetic predisposition",
                    "Humid climate",
                    "Using too many products or harsh products"
                ],
                "care_tips": [
                    "Use gentle foaming cleansers",
                    "Incorporate products with salicylic acid to help control oil",
                    "Don't skip moisturizer - use oil-free, lightweight formulations",
                    "Use clay masks 1-2 times weekly to absorb excess oil",
                    "Blotting papers can help manage midday shine"
                ]
            },
            "Combination": {
                "characteristics": [
                    "Oily T-zone (forehead, nose, chin)",
                    "Dry or normal cheeks",
                    "Pores more visible in T-zone",
                    "Prone to breakouts in oily areas",
                    "May experience flakiness in dry areas"
                ],
                "causes": [
                    "Genetics",
                    "Climate changes",
                    "Hormonal fluctuations",
                    "Using products not balanced for your skin's needs"
                ],
                "care_tips": [
                    "Consider multi-masking (different masks for different zones)",
                    "Use gentle, balanced cleansers",
                    "May need different products for different areas",
                    "Focus oil-controlling products on T-zone only",
                    "Lightweight, balanced moisturizers work best"
                ]
            },
            "Normal": {
                "characteristics": [
                    "Balanced oil production",
                    "Not too dry or too oily",
                    "Small, barely visible pores",
                    "Few to no imperfections",
                    "Even tone and smooth texture"
                ],
                "causes": [
                    "Balanced sebum production",
                    "Good skin barrier function",
                    "Often genetic"
                ],
                "care_tips": [
                    "Focus on maintenance and protection",
                    "Use gentle cleansers and balanced moisturizers",
                    "Regular exfoliation to maintain smooth texture",
                    "Always use sunscreen to preserve skin health",
                    "Antioxidant products help maintain skin condition"
                ]
            },
            "Sensitive": {
                "characteristics": [
                    "Reacts easily to products or environmental factors",
                    "May experience redness, itching, burning, or stinging",
                    "Prone to rashes and irritation",
                    "Easily flushed",
                    "May have visible broken capillaries"
                ],
                "causes": [
                    "Thin or compromised skin barrier",
                    "Allergies or skin conditions (eczema, rosacea)",
                    "Reaction to specific ingredients",
                    "Environmental factors",
                    "Genetics"
                ],
                "care_tips": [
                    "Use fragrance-free, hypoallergenic products",
                    "Avoid common irritants (alcohol, strong acids, fragrance)",
                    "Patch test all new products",
                    "Look for soothing ingredients (aloe, oat, centella asiatica)",
                    "Minimal ingredient lists are often better"
                ]
            }
        }
        
        selected_skin_type = st.selectbox("Learn about skin type:", list(skin_types.keys()))
        
        st.markdown(f"<h4>{selected_skin_type} Skin</h4>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h5>Characteristics</h5>", unsafe_allow_html=True)
            for characteristic in skin_types[selected_skin_type]["characteristics"]:
                st.markdown(f"- {characteristic}")
                
            st.markdown("<h5>Common Causes</h5>", unsafe_allow_html=True)
            for cause in skin_types[selected_skin_type]["causes"]:
                st.markdown(f"- {cause}")
        
        with col2:
            st.markdown("<h5>Care Tips</h5>", unsafe_allow_html=True)
            for tip in skin_types[selected_skin_type]["care_tips"]:
                st.markdown(f"- {tip}")
        
        # Skin type diagram
        st.markdown("<h4>Visual Guide to Skin Types</h4>", unsafe_allow_html=True)
        
        # Display a simple diagram showing skin types
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Create a radar chart of skin characteristics
        categories = ['Oil Production', 'Moisture Level', 'Sensitivity', 'Pore Size', 'Resilience']
        
        # Values for each skin type (on a scale of 0-5)
        values = {
            'Dry': [1, 1, 4, 1, 2],
            'Oily': [5, 3, 2, 4, 3],
            'Combination': [3, 2, 3, 3, 3],
            'Normal': [3, 4, 2, 2, 5],
            'Sensitive': [2, 2, 5, 2, 1]
        }
        
        # Number of variables
        N = len(categories)
        
        # What will be the angle of each axis
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]  # Close the loop
        
        # Draw the plot
        ax = plt.subplot(111, polar=True)
        
        # Draw one axis per variable and add labels
        plt.xticks(angles[:-1], categories, size=12)
        
        # Draw the selected skin type
        values_selected = values[selected_skin_type]
        values_selected += values_selected[:1]  # Close the loop
        ax.plot(angles, values_selected, linewidth=2, linestyle='solid', label=selected_skin_type)
        ax.fill(angles, values_selected, alpha=0.25)
        
        # Set y-axis limits
        plt.ylim(0, 5)
        
        # Add legend
        plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
        
        st.pyplot(fig)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
    with dermatologist_tab:
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        st.markdown("<h3>Find a Dermatologist Near You</h3>", unsafe_allow_html=True)
        
        # Add a doctor image
        col1, col2 = st.columns([1, 2])
        
        with col1:
            # Display dermatologist image
            st.markdown("""
            <div style="display: flex; justify-content: center; align-items: center; height: 100%;">
                <div style="background-color: #edf7f0; border-radius: 50%; width: 150px; height: 150px; display: flex; justify-content: center; align-items: center; overflow: hidden;">
                    <span style="font-size: 80px;">👩‍⚕️</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <p>When home remedies and over-the-counter products aren't enough, it's time to consult a professional. Our network includes certified dermatologists who specialize in treating various skin conditions including acne concerns.</p>
            
            <p>A dermatologist can offer:</p>
            <ul>
                <li>Personalized treatment plans</li>
                <li>Prescription medications</li>
                <li>Advanced procedures (chemical peels, laser therapy)</li>
                <li>Scar treatment options</li>
                <li>Ongoing support for chronic skin conditions</li>
            </ul>
            """, unsafe_allow_html=True)
        
        # Add a form to find a dermatologist
        st.markdown("<h4>Locate a Dermatologist in Your Area</h4>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Location input
            location_options = ["Select your city", "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Jaipur", "Ahmedabad", "Lucknow"]
            selected_location = st.selectbox("City:", location_options)
        
        with col2:
            # Specialization filter
            specializations = ["General Dermatology", "Acne Specialist", "Cosmetic Dermatology", "Pediatric Dermatology"]
            selected_specialization = st.multiselect("Specialization (Optional):", specializations)
        
        # Search button
        if st.button("Find Dermatologists"):
            if selected_location != "Select your city":
                st.markdown("<h4>Dermatologists in your area</h4>", unsafe_allow_html=True)
                
                # Sample list of dermatologists (in a real app, this would come from a database)
                dermatologists = [
                    {
                        "name": "Dr. Anjali Sharma",
                        "qualification": "MD, Dermatology",
                        "clinic": "Skin & Wellness Clinic",
                        "address": f"123 Healthcare Avenue, {selected_location}",
                        "phone": "+91 98765 43210",
                        "specialties": ["Acne Specialist", "Cosmetic Dermatology"],
                        "years_experience": 12
                    },
                    {
                        "name": "Dr. Rajesh Khanna",
                        "qualification": "MBBS, DVD",
                        "clinic": "Clear Skin Center",
                        "address": f"456 Medical Plaza, {selected_location}",
                        "phone": "+91 87654 32109",
                        "specialties": ["General Dermatology", "Acne Specialist"],
                        "years_experience": 8
                    },
                    {
                        "name": "Dr. Priya Patel",
                        "qualification": "MD, DNB (Dermatology)",
                        "clinic": "Glow Dermatology",
                        "address": f"789 Wellness Road, {selected_location}",
                        "phone": "+91 76543 21098",
                        "specialties": ["Cosmetic Dermatology", "Pediatric Dermatology"],
                        "years_experience": 15
                    }
                ]
                
                # Filter by specialization if selected
                if selected_specialization:
                    dermatologists = [d for d in dermatologists if any(s in d["specialties"] for s in selected_specialization)]
                
                if dermatologists:
                    for doctor in dermatologists:
                        st.markdown(f"""
                        <div style="background-color: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                            <h5>{doctor['name']} - {doctor['qualification']}</h5>
                            <p><strong>Clinic:</strong> {doctor['clinic']}<br>
                            <strong>Address:</strong> {doctor['address']}<br>
                            <strong>Phone:</strong> {doctor['phone']}<br>
                            <strong>Experience:</strong> {doctor['years_experience']} years<br>
                            <strong>Specialties:</strong> {', '.join(doctor['specialties'])}</p>
                            <button style="background-color: #2d6a4f; color: white; border: none; padding: 8px 15px; border-radius: 5px; cursor: pointer;">Book Appointment</button>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.info("No dermatologists found matching your criteria. Please try different filters.")
            else:
                st.warning("Please select a city to find dermatologists.")
                
        # Telemedicine option
        st.markdown("<h4>Online Consultation Options</h4>", unsafe_allow_html=True)
        st.markdown("""
        <p>Can't visit in person? Many dermatologists now offer video consultations. Benefits include:</p>
        <ul>
            <li>Convenience of consulting from home</li>
            <li>Reduced waiting time</li>
            <li>Follow-up appointments without travel</li>
            <li>Prescription delivery to your home</li>
        </ul>
        <button style="background-color: #2d6a4f; color: white; border: none; padding: 8px 15px; border-radius: 5px; cursor: pointer;">Find Online Dermatologists</button>
        """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Navigation button
    if st.button("Back to Your Recommendations"):
        st.session_state.page = "results"
        st.rerun()

# Dashboard/home page
def show_dashboard():
    show_header()
    show_separator()
    
    st.markdown("<h2 style='text-align: center;'>Welcome to Your Personal Skincare Dashboard</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        
        # If we have user profile, show a welcome message
        if st.session_state.username:
            profile = get_user_profile(st.session_state.username)
            if profile:
                st.markdown(f"<h3>Welcome back, {st.session_state.username}!</h3>", unsafe_allow_html=True)
                
                # Check if they've completed the quiz
                if profile.get("quiz_completed", False):
                    st.markdown("""
                    <p>Your personalized skincare routine is ready. What would you like to do today?</p>
                    """, unsafe_allow_html=True)
                    
                    if st.button("View My Recommendations"):
                        # Load their profile data into session state
                        st.session_state.user_inputs = {
                            'skin_type': profile.get('skin_type', 'Combination'),
                            'acne_concern': profile.get('acne_concern', 'Blackheads'),
                            'sensitivity': profile.get('sensitivity', 'Medium'),
                            'budget': profile.get('budget', 'Medium')
                        }
                        st.session_state.page = "results"
                        st.rerun()
                        
                    if st.button("Explore Skin Education"):
                        st.session_state.page = "education"
                        st.rerun()
                        
                    if st.button("Retake Skin Quiz"):
                        st.session_state.quiz_step = 0
                        st.session_state.quiz_responses = {}
                        st.session_state.page = "quiz"
                        st.rerun()
                        
                else:
                    st.markdown("""
                    <p>You haven't completed your skin assessment yet. Let's get started!</p>
                    """, unsafe_allow_html=True)
                    
                    if st.button("Start Skin Assessment"):
                        st.session_state.quiz_step = 0
                        st.session_state.quiz_responses = {}
                        st.session_state.page = "quiz"
                        st.rerun()
        else:
            st.markdown("<h3>Welcome to Purely You!</h3>", unsafe_allow_html=True)
            st.markdown("Please log in to continue.", unsafe_allow_html=True)
            
            if st.button("Go to Login Page"):
                st.session_state.page = "login"
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)

# Main app logic
def main():
    # Apply custom theme
    set_custom_theme()
    
    # Route to the correct page
    if not st.session_state.logged_in:
        show_login_page()
    else:
        if st.session_state.page == "login":
            show_login_page()
        elif st.session_state.page == "quiz":
            show_quiz_page()
        elif st.session_state.page == "results":
            show_results_page()
        elif st.session_state.page == "education":
            show_education_page()
        else:
            show_dashboard()

# Footer
st.markdown("---")
st.markdown("© 2025 Purely You - Your Natural Skincare Journey. All rights reserved.")

# Run the app
if __name__ == "__main__":
    main()