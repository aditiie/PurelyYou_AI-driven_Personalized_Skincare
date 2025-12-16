import streamlit as st
import pandas as pd

def usd_to_inr(usd_price, conversion_rate=83.0):  # Using an approximate conversion rate
    """
    Convert USD to INR with a fixed conversion rate.
    
    Args:
        usd_price: Price in USD
        conversion_rate: USD to INR conversion rate
    
    Returns:
        Price in INR
    """
    return usd_price * conversion_rate

def display_product(product):
    """
    Display a product card with all relevant information including prices in INR.
    
    Args:
        product: Series containing product information
    """
    # Enhanced product display with Indian Rupee pricing
    col1, col2 = st.columns([1, 3])
    
    st.markdown("<div class='product-card'>", unsafe_allow_html=True)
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
        st.markdown(f"**Category:** {product['category']}")
        st.markdown(product['description'])
        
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
    st.markdown("</div>", unsafe_allow_html=True)

def get_educational_content(acne_type):
    """
    Return educational content about the specified acne type.
    
    Args:
        acne_type: The type of acne to get information about
    
    Returns:
        Dictionary with educational content
    """
    education_content = {
        'Blackheads': {
            'description': """
            Blackheads are small bumps that appear on your skin due to clogged hair follicles. These bumps are called blackheads because the surface looks dark or black. They're a mild type of acne that usually form on the face, but they can also appear on the back, chest, neck, arms, and shoulders.
            
            Blackheads are also called open comedones. Comedones are the skin-colored bumps that form when you have acne. When the comedone remains open at the skin's surface, it's called a blackhead because it looks black.
            """,
            'causes': [
                "Excess oil (sebum) production",
                "Accumulation of dead skin cells",
                "Bacteria buildup",
                "Hormonal changes",
                "Certain medications",
                "Heavy or oil-based skincare products"
            ],
            'recommended_ingredients': [
                {'name': 'Salicylic Acid (BHA)', 'benefit': 'Oil-soluble exfoliant that penetrates pores to dissolve debris and reduce blackheads'},
                {'name': 'Retinoids', 'benefit': 'Promote cell turnover and prevent clogged pores'},
                {'name': 'Benzoyl Peroxide', 'benefit': 'Kills bacteria and helps remove excess oil'},
                {'name': 'Niacinamide', 'benefit': 'Reduces inflammation and regulates oil production'},
                {'name': 'Clay', 'benefit': 'Absorbs excess oil and draws impurities from pores'}
            ]
        },
        'Whiteheads': {
            'description': """
            Whiteheads are a mild form of acne that appear as small, round, white bumps on the surface of the skin. They're medically known as closed comedones and form when dead skin cells, oil, and bacteria become trapped within a pore.
            
            Unlike blackheads, whiteheads are closed at the surface of the skin, which prevents the trapped substances from being exposed to air. This is why they maintain their white appearance rather than turning black through oxidation.
            """,
            'causes': [
                "Excess sebum production",
                "Dead skin cell accumulation",
                "Hormonal changes",
                "Certain medications",
                "Cosmetic products",
                "Diet (high-glycemic foods)"
            ],
            'recommended_ingredients': [
                {'name': 'Salicylic Acid', 'benefit': 'Exfoliates inside the pore to clear blockages'},
                {'name': 'Glycolic Acid', 'benefit': 'Surface exfoliation to prevent dead skin cell buildup'},
                {'name': 'Retinoids', 'benefit': 'Normalizes skin cell turnover and prevents clogged pores'},
                {'name': 'Niacinamide', 'benefit': 'Reduces inflammation and regulates oil production'},
                {'name': 'Tea Tree Oil', 'benefit': 'Natural antibacterial that can help reduce acne-causing bacteria'}
            ]
        },
        'Papules': {
            'description': """
            Papules are small, raised, solid pimples that do not contain pus. They appear as small, inflamed red or pink bumps that may be tender to touch. Papules occur when the walls of your pores break down from severe inflammation.
            
            They're a moderate form of acne, more severe than whiteheads and blackheads, but less severe than pustules or cystic acne. They can appear anywhere on the body but are most common on the face, chest, and back.
            """,
            'causes': [
                "Excessive oil production",
                "Bacterial infection (P. acnes)",
                "Inflammation",
                "Hormonal fluctuations",
                "Stress",
                "Certain medications"
            ],
            'recommended_ingredients': [
                {'name': 'Benzoyl Peroxide', 'benefit': 'Kills acne-causing bacteria and reduces inflammation'},
                {'name': 'Salicylic Acid', 'benefit': 'Exfoliates and reduces inflammation'},
                {'name': 'Azelaic Acid', 'benefit': 'Reduces inflammation and kills bacteria'},
                {'name': 'Retinoids', 'benefit': 'Speeds cell turnover and reduces inflammation'},
                {'name': 'Niacinamide', 'benefit': 'Calms inflammation and strengthens skin barrier'}
            ]
        },
        'Pustules': {
            'description': """
            Pustules are inflamed pimples that contain pus. They appear as small bumps with a white or yellowish center surrounded by red, inflamed skin. Pustules form when white blood cells rush to fight infection in a clogged pore, creating pus.
            
            They're similar to papules but contain the yellowish or whitish pus visible at the tip. Pustules can appear anywhere on the body but are most common on the face, chest, back, and shoulders.
            """,
            'causes': [
                "Bacterial infection",
                "Inflammatory response",
                "Excess sebum production",
                "Dead skin cell buildup",
                "Hormonal changes",
                "Stress"
            ],
            'recommended_ingredients': [
                {'name': 'Benzoyl Peroxide', 'benefit': 'Kills bacteria and dries up pus'},
                {'name': 'Sulfur', 'benefit': 'Dries out pustules and has mild antibacterial properties'},
                {'name': 'Retinoids', 'benefit': 'Reduces inflammation and speeds healing'},
                {'name': 'Salicylic Acid', 'benefit': 'Exfoliates and reduces inflammation'},
                {'name': 'Hydrocolloid Patches', 'benefit': 'Absorbs pus and protects pustules while healing'}
            ]
        },
        'Cystic Acne': {
            'description': """
            Cystic acne is the most severe form of acne, characterized by large, painful cysts deep within the skin. These cysts form when infections occur deep in the skin, creating tender, painful bumps filled with pus.
            
            Unlike other forms of acne, cystic acne can cause permanent scarring and typically doesn't respond well to over-the-counter treatments. It often requires prescription-strength medication and should be treated by a dermatologist.
            """,
            'causes': [
                "Severe infection deep in the skin",
                "Hormonal imbalances",
                "Genetics",
                "High stress levels",
                "Certain medications",
                "Diet (in some cases)"
            ],
            'recommended_ingredients': [
                {'name': 'Isotretinoin (prescription)', 'benefit': 'Reduces oil production, bacteria, and inflammation'},
                {'name': 'Oral Antibiotics (prescription)', 'benefit': 'Controls bacterial infection and inflammation'},
                {'name': 'Benzoyl Peroxide', 'benefit': 'Helps kill bacteria and may reduce inflammation'},
                {'name': 'Retinoids', 'benefit': 'Can help with long-term management'},
                {'name': 'Azelaic Acid', 'benefit': 'Reduces inflammation and prevents future breakouts'}
            ]
        },
        'Hormonal Acne': {
            'description': """
            Hormonal acne is exactly what it sounds like — acne that is tied to fluctuations in your hormones. While hormonal acne typically affects teenagers going through puberty, it can affect adults of any age, especially women.
            
            This type of acne often appears along the jawline, chin, and lower cheeks. It frequently flares up before or during menstruation, during pregnancy, perimenopause and menopause, or when starting or stopping birth control pills.
            """,
            'causes': [
                "Hormonal fluctuations (especially androgens)",
                "Menstrual cycle changes",
                "Pregnancy or menopause",
                "Polycystic ovary syndrome (PCOS)",
                "Birth control changes",
                "Stress"
            ],
            'recommended_ingredients': [
                {'name': 'Retinoids', 'benefit': 'Reduces oil production and inflammation'},
                {'name': 'Salicylic Acid', 'benefit': 'Exfoliates and clears pores'},
                {'name': 'Benzoyl Peroxide', 'benefit': 'Kills bacteria and reduces inflammation'},
                {'name': 'Niacinamide', 'benefit': 'Regulates oil production and reduces inflammation'},
                {'name': 'Green Tea Extract', 'benefit': 'Has anti-androgenic effects that can help with hormonal acne'}
            ]
        },
        'Adult Acne': {
            'description': """
            Adult acne refers to acne that occurs in adults over the age of 25. It can be particularly frustrating because it often appears alongside signs of aging like fine lines and wrinkles, making treatment more complex.
            
            Adult acne typically appears in the lower face, particularly along the jawline and chin, though it can affect any part of the face or body. It tends to be more inflammatory than teenage acne, with fewer comedones (blackheads and whiteheads) and more red papules and pustules.
            """,
            'causes': [
                "Hormonal fluctuations",
                "Stress",
                "Genetics",
                "Skincare and makeup products",
                "Diet and lifestyle factors",
                "Medications"
            ],
            'recommended_ingredients': [
                {'name': 'Retinoids', 'benefit': 'Addresses both acne and aging concerns'},
                {'name': 'AHAs (Glycolic, Lactic Acid)', 'benefit': 'Exfoliates and addresses both acne and fine lines'},
                {'name': 'Niacinamide', 'benefit': 'Reduces inflammation and improves skin texture'},
                {'name': 'Azelaic Acid', 'benefit': 'Reduces redness and hyperpigmentation'},
                {'name': 'Mandelic Acid', 'benefit': 'Gentle AHA that\'s effective for adult acne and aging skin'}
            ]
        }
    }
    
    return education_content.get(acne_type, {
        'description': f"Information about {acne_type} is not available.",
        'causes': [],
        'recommended_ingredients': []
    })

def get_before_after_examples():
    """
    Return examples of before and after success stories.
    
    Returns:
        List of dictionaries with before and after examples
    """
    examples = [
        {
            'name': 'Sarah',
            'concern': 'Hormonal Acne',
            'skin_type': 'Combination',
            'duration': '3 months',
            'products': [
                {'name': 'CeraVe Foaming Facial Cleanser', 'role': 'Morning and evening cleanser'},
                {'name': 'Paula\'s Choice 2% BHA Liquid Exfoliant', 'role': 'Evening treatment, 3 times per week'},
                {'name': 'The Ordinary Niacinamide 10% + Zinc 1%', 'role': 'Morning and evening serum'},
                {'name': 'CeraVe PM Facial Moisturizing Lotion', 'role': 'Morning and evening moisturizer'},
                {'name': 'EltaMD UV Clear SPF 46', 'role': 'Morning sunscreen'}
            ],
            'story': """I struggled with hormonal acne along my jawline for years, especially during my menstrual cycle. After trying countless products with little success, I started this routine and stuck with it consistently. The first month was challenging as I experienced some purging from the BHA, but by month two I started seeing significant improvement. The niacinamide helped control oil production while the BHA kept my pores clear. Now my skin is clearer than it's been in years, and I only get an occasional pimple during my period, which heals much faster than before."""
        },
        {
            'name': 'Michael',
            'concern': 'Cystic Acne',
            'skin_type': 'Oily',
            'duration': '6 months',
            'products': [
                {'name': 'La Roche-Posay Acne Foaming Cream Cleanser', 'role': 'Morning and evening cleanser'},
                {'name': 'Differin Gel', 'role': 'Evening treatment'},
                {'name': 'Acne.org Benzoyl Peroxide 2.5%', 'role': 'Morning spot treatment'},
                {'name': 'COSRX Acne Clear Invisible Dots', 'role': 'Overnight treatment for active breakouts'},
                {'name': 'La Roche-Posay Effaclar Mat Moisturizer', 'role': 'Morning moisturizer'},
                {'name': 'Neutrogena Clear Face Sunscreen', 'role': 'Morning sun protection'}
            ],
            'story': """I had severe cystic acne that not only caused physical pain but also affected my self-confidence. Starting this routine was a game-changer, though it took patience. The Differin Gel was crucial for preventing new cysts, while the benzoyl peroxide helped reduce inflammation in existing breakouts. I experienced dryness in the first few weeks, but as my skin adjusted, the results became evident. Six months later, my skin is almost completely clear, and the scarring has significantly faded. What worked best was being consistent with the routine and not picking at my skin, which only caused more inflammation and scarring."""
        },
        {
            'name': 'Aisha',
            'concern': 'Blackheads and Whiteheads',
            'skin_type': 'Combination',
            'duration': '2 months',
            'products': [
                {'name': 'The Ordinary Salicylic Acid Cleanser', 'role': 'Evening cleanser'},
                {'name': 'CeraVe Hydrating Cleanser', 'role': 'Morning cleanser'},
                {'name': 'Paula\'s Choice 2% BHA Liquid', 'role': 'Evening treatment, every other day'},
                {'name': 'The Ordinary Niacinamide 10% + Zinc 1%', 'role': 'Morning and evening serum'},
                {'name': 'Innisfree Clay Mask', 'role': 'Weekly treatment'},
                {'name': 'CeraVe PM Facial Moisturizing Lotion', 'role': 'Morning and evening moisturizer'}
            ],
            'story': """I've struggled with persistent blackheads and whiteheads on my nose and chin since high school. Nothing seemed to help until I started using products with salicylic acid regularly. The Paula's Choice BHA liquid was particularly effective at clearing my pores, while the weekly clay mask helped absorb excess oil. I noticed significant improvement after just two weeks, and by the end of two months, my skin was noticeably clearer. The combination of gentle cleansing and targeted treatments prevented new comedones from forming without irritating my skin. I'm amazed at how smooth my skin feels now."""
        }
    ]
    
    return examples
