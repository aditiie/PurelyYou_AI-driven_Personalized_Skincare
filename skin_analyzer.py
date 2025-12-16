import cv2
import numpy as np
from PIL import Image
import io

def analyze_skin_from_image(image_bytes):
    """
    Analyze uploaded image to determine skin type and acne concerns.
    
    Args:
        image_bytes: BytesIO object containing the uploaded image
        
    Returns:
        dict: Dictionary containing skin analysis results
    """
    # Convert BytesIO to numpy array
    image = Image.open(io.BytesIO(image_bytes))
    image = np.array(image)
    
    # Convert to RGB if image has an alpha channel
    if image.shape[2] == 4:
        image = cv2.cvtColor(image, cv2.COLOR_RGBA2RGB)
    
    # Convert to HSV color space for better skin color analysis
    hsv_img = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    
    # Simple skin color detection (this is a simplified approach)
    lower_skin_hsv = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin_hsv = np.array([20, 150, 255], dtype=np.uint8)
    mask = cv2.inRange(hsv_img, lower_skin_hsv, upper_skin_hsv)
    
    # Calculate skin region properties
    skin_region = cv2.bitwise_and(image, image, mask=mask)
    
    # Analyze skin texture (simplified)
    gray = cv2.cvtColor(skin_region, cv2.COLOR_RGB2GRAY)
    _, skin_only = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY)
    
    # Simple acne detection (look for red spots in potential skin areas)
    red_channel = image[:,:,0].astype(float)
    green_channel = image[:,:,1].astype(float)
    blue_channel = image[:,:,2].astype(float)
    
    # Use redness measure to detect potential acne
    redness = np.zeros(red_channel.shape, dtype=np.float32)
    mask_norm = mask / 255.0
    np.divide(red_channel, (green_channel + blue_channel + 1), out=redness, where=mask_norm>0)
    
    # Count potential acne spots (simplified)
    _, threshold = cv2.threshold(redness, 0.6, 1.0, cv2.THRESH_BINARY)
    threshold = (threshold * 255).astype(np.uint8)
    contours, _ = cv2.findContours(threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Count significant red spots
    acne_count = sum(1 for c in contours if cv2.contourArea(c) > 5)
    
    # Analyze skin shininess for oiliness detection
    _, max_val, _, _ = cv2.minMaxLoc(cv2.cvtColor(skin_region, cv2.COLOR_RGB2GRAY))
    brightness = max_val / 255.0
    
    # Basic skin analysis (simplified for demonstration)
    # In a real application, this would use more sophisticated image processing and machine learning
    
    # Determine skin type
    if brightness > 0.85:
        skin_type = "Oily"
    elif brightness < 0.6:
        skin_type = "Dry"
    else:
        skin_type = "Combination"
    
    # Determine acne concern
    if acne_count > 50:
        primary_concern = "Cystic Acne"
    elif acne_count > 30:
        primary_concern = "Pustules"
    elif acne_count > 15:
        primary_concern = "Papules"
    elif acne_count > 5:
        primary_concern = "Whiteheads"
    else:
        primary_concern = "Blackheads"
    
    # Sensitivity estimation (simplified)
    redness_mean = np.mean(redness[mask > 0]) if np.sum(mask) > 0 else 0
    if redness_mean > 0.65:
        sensitivity = "High"
    elif redness_mean > 0.55:
        sensitivity = "Medium"
    else:
        sensitivity = "Low"
    
    # Create the analysis result
    analysis_result = {
        "skin_type": skin_type,
        "acne_concern": primary_concern,
        "sensitivity": sensitivity,
        "detected_acne_spots": int(acne_count),
        "skin_redness": float(redness_mean),
        "skin_oiliness": float(brightness)
    }
    
    return analysis_result