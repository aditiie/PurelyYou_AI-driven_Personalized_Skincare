import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity

def recommend_products(products_df, skin_type, acne_concern, sensitivity, budget):
    """
    Recommend skincare products based on user's skin profile.
    
    Args:
        products_df: DataFrame containing skincare products
        skin_type: User's skin type
        acne_concern: User's primary acne concern
        sensitivity: User's skin sensitivity level
        budget: User's budget preference
    
    Returns:
        DataFrame containing recommended products sorted by relevance
    """
    # Filter products by skin type compatibility
    skin_type_filter = products_df['suitable_for'].apply(lambda x: skin_type in x)
    filtered_products = products_df[skin_type_filter].copy()
    
    if filtered_products.empty:
        return pd.DataFrame()
    
    # Map sensitivity and budget to numerical values
    sensitivity_map = {'Low': 1, 'Medium': 2, 'High': 3}
    budget_map = {'Low': 1, 'Medium': 2, 'High': 3}
    
    user_sensitivity = sensitivity_map[sensitivity]
    user_budget = budget_map[budget]
    
    # Calculate price factor (inverse of price to prioritize lower prices for low budget)
    filtered_products['price_factor'] = filtered_products['price'].max() / filtered_products['price']
    
    # Calculate sensitivity compatibility
    # High product potency is less compatible with high skin sensitivity
    filtered_products['sensitivity_compatibility'] = filtered_products['potency'].apply(
        lambda x: 3 if (user_sensitivity == 1 and x == 3) or (user_sensitivity == 2 and x <= 2) or (user_sensitivity == 3 and x == 1)
        else 2 if (user_sensitivity == 1 and x == 2) or (user_sensitivity == 2 and x == 3) or (user_sensitivity == 3 and x == 2)
        else 1
    )
    
    # Calculate budget compatibility
    price_ranges = {
        'Low': (0, filtered_products['price'].quantile(0.33)),
        'Medium': (filtered_products['price'].quantile(0.33), filtered_products['price'].quantile(0.67)),
        'High': (filtered_products['price'].quantile(0.67), filtered_products['price'].max() + 1)
    }
    
    filtered_products['budget_compatibility'] = filtered_products['price'].apply(
        lambda x: 3 if price_ranges[budget][0] <= x < price_ranges[budget][1]
        else 2 if (budget == 'Low' and price_ranges['Medium'][0] <= x < price_ranges['Medium'][1]) or
                 (budget == 'Medium' and (price_ranges['Low'][0] <= x < price_ranges['Low'][1] or 
                                     price_ranges['High'][0] <= x < price_ranges['High'][1])) or
                 (budget == 'High' and price_ranges['Medium'][0] <= x < price_ranges['Medium'][1])
        else 1
    )
    
    # Calculate acne concern compatibility
    filtered_products['acne_compatibility'] = filtered_products['treats_concerns'].apply(
        lambda x: 3 if acne_concern in x else 1
    )
    
    # Combine factors with weights
    filtered_products['relevance_score'] = (
        filtered_products['acne_compatibility'] * 0.5 +
        filtered_products['sensitivity_compatibility'] * 0.25 +
        filtered_products['budget_compatibility'] * 0.25
    )
    
    # Sort by relevance and category importance
    category_order = ['Cleanser', 'Treatment', 'Moisturizer', 'Sunscreen', 'Mask']
    filtered_products['category_importance'] = filtered_products['category'].apply(
        lambda x: category_order.index(x) if x in category_order else len(category_order)
    )
    
    # Sort by relevance score (descending) and then by category importance (ascending)
    recommended_products = filtered_products.sort_values(
        by=['relevance_score', 'category_importance'], 
        ascending=[False, True]
    )
    
    # Make sure we have a balanced routine with at least one product from each essential category if available
    essential_categories = ['Cleanser', 'Treatment', 'Moisturizer']
    final_recommendations = pd.DataFrame()
    
    # First add top products from essential categories
    for category in essential_categories:
        category_products = recommended_products[recommended_products['category'] == category]
        if not category_products.empty:
            final_recommendations = pd.concat([final_recommendations, category_products.head(1)])
    
    # Then add remaining top products
    remaining_products = recommended_products[~recommended_products.index.isin(final_recommendations.index)]
    final_recommendations = pd.concat([final_recommendations, remaining_products])
    
    # Limit to top 5-8 products
    final_recommendations = final_recommendations.head(min(8, len(final_recommendations)))
    
    # Return only the product information columns
    return final_recommendations[['name', 'brand', 'category', 'description', 'key_ingredients', 
                                'price', 'rating', 'image_url', 'suitable_for', 'treats_concerns']]
