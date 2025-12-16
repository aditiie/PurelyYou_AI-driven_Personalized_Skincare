import pandas as pd
import numpy as np

def get_skin_types():
    """
    Return a list of skin types.
    """
    return ['Oily', 'Dry', 'Combination', 'Normal', 'Sensitive']

def get_acne_types():
    """
    Return a list of acne types/concerns.
    """
    return ['Blackheads', 'Whiteheads', 'Papules', 'Pustules', 'Cystic Acne', 'Hormonal Acne', 'Adult Acne']

def load_product_data():
    """
    Load and return a DataFrame of skincare products.
    In a real application, this might load from a database or API.
    """
    # Create a comprehensive dataset of skincare products for acne,
    # including Indian brands and Ayurvedic products
    products = [
        # Indian Ayurvedic Products
        {
            'name': 'Neem & Tulsi Face Wash',
            'brand': 'Himalaya Herbals',
            'category': 'Cleanser',
            'description': 'Ayurvedic face wash with purifying neem and antibacterial tulsi that helps fight acne and pimples while gently cleansing the skin.',
            'key_ingredients': ['Neem Extract', 'Tulsi Extract', 'Turmeric'],
            'price': 3.50,
            'rating': 4.5,
            'image_url': 'himalaya_neem_facewash.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 2,
            'official_website': 'https://himalayawellness.in/products/purifying-neem-face-wash'
        },
        {
            'name': 'Anti-Acne Neem & Clove Face Pack',
            'brand': 'Biotique',
            'category': 'Mask',
            'description': '100% botanical extract formula with neem, clove, and turmeric to target acne and prevent further breakouts while reducing inflammation.',
            'key_ingredients': ['Neem', 'Clove Oil', 'Turmeric', 'Multani Mitti'],
            'price': 5.20,
            'rating': 4.4,
            'image_url': 'biotique_neem_pack.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Papules', 'Pustules', 'Cystic Acne', 'Hormonal Acne'],
            'potency': 3,
            'official_website': 'https://www.biotique.com/bio-neem-clove-face-pack'
        },
        {
            'name': 'Tea Tree & Neem Face Wash',
            'brand': 'Mamaearth',
            'category': 'Cleanser',
            'description': 'SLS and paraben-free cleanser that removes excess oil and impurities with the antibacterial properties of tea tree and neem.',
            'key_ingredients': ['Tea Tree Oil', 'Neem Extract', 'Aloe Vera'],
            'price': 6.50,
            'rating': 4.3,
            'image_url': 'mamaearth_teatree_facewash.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Pustules'],
            'potency': 2,
            'official_website': 'https://mamaearth.in/product/tea-tree-face-wash'
        },
        {
            'name': 'Anti-Acne Gel',
            'brand': 'Kama Ayurveda',
            'category': 'Treatment',
            'description': 'Ayurvedic spot treatment gel with neem, tulsi, and tea tree oil to reduce inflammation and treat acne without drying the skin.',
            'key_ingredients': ['Neem Extract', 'Tulsi Extract', 'Tea Tree Oil', 'Lodhra Bark'],
            'price': 11.50,
            'rating': 4.6,
            'image_url': 'kama_antiacne_gel.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Sensitive'],
            'treats_concerns': ['Papules', 'Pustules', 'Cystic Acne', 'Hormonal Acne'],
            'potency': 3,
            'official_website': 'https://www.kamaayurveda.com/nimrah-anti-acne-face-gel.html'
        },
        {
            'name': 'Kumkumadi Brightening Ayurvedic Face Oil',
            'brand': 'Forest Essentials',
            'category': 'Treatment',
            'description': 'Luxurious, lightweight oil with 24K gold and saffron that balances oil production while reducing blemishes and dark spots for a natural glow.',
            'key_ingredients': ['Saffron', 'Sandalwood', 'Manjistha', 'Lotus Seed Extract'],
            'price': 32.50,
            'rating': 4.7,
            'image_url': 'forest_kumkumadi_oil.jpg',
            'suitable_for': ['Normal', 'Dry', 'Combination'],
            'treats_concerns': ['Papules', 'Adult Acne', 'Hormonal Acne'],
            'potency': 2,
            'official_website': 'https://www.forestessentialsindia.com/kumkumadi-night-beauty-elixir-tejasvi-advanced-formula'
        },
        {
            'name': 'Cinnamon & Honey Pimple Dry Lotion',
            'brand': 'Kama Ayurveda',
            'category': 'Treatment',
            'description': 'Overnight spot treatment with powerful anti-inflammatory cinnamon and antiseptic honey that dries up pimples while you sleep.',
            'key_ingredients': ['Cinnamon Extract', 'Honey', 'Neem', 'Multani Mitti'],
            'price': 9.80,
            'rating': 4.4,
            'image_url': 'kama_pimple_lotion.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Pustules', 'Cystic Acne'],
            'potency': 3,
            'official_website': 'https://www.kamaayurveda.com/cinnamon-honey-pimple-dry-lotion.html'
        },
        {
            'name': 'Aloe Vera Gel with Tea Tree Oil',
            'brand': 'Khadi Natural',
            'category': 'Treatment',
            'description': 'Pure aloe vera gel infused with tea tree oil to soothe inflammation, reduce redness, and fight acne-causing bacteria without clogging pores.',
            'key_ingredients': ['Aloe Vera Extract', 'Tea Tree Oil', 'Vitamin E'],
            'price': 5.99,
            'rating': 4.2,
            'image_url': 'khadi_aloevera_gel.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Sensitive'],
            'treats_concerns': ['Papules', 'Pustules', 'Hormonal Acne'],
            'potency': 2,
            'official_website': 'https://khadinatural.com/collections/aloe-vera'
        },
        {
            'name': 'Neem & Tea Tree Face Serum',
            'brand': 'Juicy Chemistry',
            'category': 'Treatment',
            'description': 'Organic serum with potent neem and tea tree oils that targets acne and blemishes while reducing excess oil production and inflammation.',
            'key_ingredients': ['Neem Oil', 'Tea Tree Oil', 'Tamanu Oil', 'Rosehip Oil'],
            'price': 18.50,
            'rating': 4.5,
            'image_url': 'juicy_neem_serum.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Pustules', 'Hormonal Acne'],
            'potency': 3,
            'official_website': 'https://juicychemistry.com/products/tamanu-tea-tree-neem-organic-face-serum'
        },
        {
            'name': 'Hemp & Tea Tree Oil Anti-Acne Moisturizer',
            'brand': 'Dr. Sheth\'s',
            'category': 'Moisturizer',
            'description': 'Non-comedogenic moisturizer with hemp seed oil and tea tree that hydrates oily skin without clogging pores while treating and preventing acne.',
            'key_ingredients': ['Hemp Seed Oil', 'Tea Tree Oil', 'Niacinamide', 'Calendula Extract'],
            'price': 14.99,
            'rating': 4.3,
            'image_url': 'drsheths_hemp_moisturizer.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Papules', 'Pustules', 'Hormonal Acne'],
            'potency': 2,
            'official_website': 'https://www.drsheths.com/products/hemp-tea-tree-anti-acne-rapid-relief-moisturizer'
        },
        {
            'name': 'Kumkumadi Tailam',
            'brand': 'Kerala Ayurveda',
            'category': 'Treatment',
            'description': 'Traditional Ayurvedic oil blend of 16 herbs including saffron and sandalwood that helps clear acne, reduce scars, and improve skin texture and tone.',
            'key_ingredients': ['Saffron', 'Sandalwood', 'Manjistha', 'Rose Extract'],
            'price': 22.50,
            'rating': 4.6,
            'image_url': 'kerala_kumkumadi.jpg',
            'suitable_for': ['All Skin Types', 'Dry', 'Normal', 'Combination'],
            'treats_concerns': ['Papules', 'Adult Acne', 'Hormonal Acne'],
            'potency': 2,
            'official_website': 'https://keralaayurveda.store/products/kumkumadi-tailam'
        },
        {
            'name': 'Aloe Vera & Neem Clay Face Pack',
            'brand': 'Lotus Herbals',
            'category': 'Mask',
            'description': 'Clay-based face mask with aloe vera, neem and fuller\'s earth that draws out impurities, removes excess oil, and treats acne.',
            'key_ingredients': ['Aloe Vera Extract', 'Neem Extract', 'Fuller\'s Earth (Multani Mitti)', 'Kaolin Clay'],
            'price': 6.99,
            'rating': 4.1,
            'image_url': 'lotus_aloevera_mask.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 2,
            'official_website': 'https://lotusherbals.com/products/neem-clay-face-pack'
        },
        {
            'name': 'Tea Tree & Basil Anti-Blemish Face Cream',
            'brand': 'Plum',
            'category': 'Moisturizer',
            'description': 'Oil-free, mattifying cream with tea tree and basil extract that treats active acne while preventing future breakouts and reducing oil production.',
            'key_ingredients': ['Tea Tree Oil', 'Basil Extract', 'Witch Hazel', 'Glycolic Acid'],
            'price': 9.99,
            'rating': 4.4,
            'image_url': 'plum_teatree_cream.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Pustules'],
            'potency': 2,
            'official_website': 'https://plumgoodness.com/products/green-tea-anti-acne-face-cream'
        },
        
        # Common International Products
        {
            'name': 'Gentle Foaming Cleanser',
            'brand': 'CeraVe',
            'category': 'Cleanser',
            'description': 'A gentle foaming facial cleanser with three essential ceramides and hyaluronic acid to cleanse without stripping the skin barrier.',
            'key_ingredients': ['Ceramides', 'Niacinamide', 'Hyaluronic Acid'],
            'price': 15.99,
            'rating': 4.5,
            'image_url': 'cerave_foaming_cleanser.jpg',
            'suitable_for': ['Oily', 'Combination', 'Normal'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 1,
            'official_website': 'https://www.cerave.com/skincare/cleansers/foaming-facial-cleanser'
        },
        {
            'name': 'Acne Foaming Cream Cleanser',
            'brand': 'La Roche-Posay',
            'category': 'Cleanser',
            'description': 'Medicated cleanser with 4.4% Benzoyl Peroxide helps clear acne and blackheads. Targets excess oil while helping to maintain skin\'s moisture balance.',
            'key_ingredients': ['Benzoyl Peroxide 4.4%', 'Glycerin'],
            'price': 24.99,
            'rating': 4.3,
            'image_url': 'laroche_acne_cleanser.jpg',
            'suitable_for': ['Oily', 'Combination'],
            'treats_concerns': ['Whiteheads', 'Papules', 'Pustules', 'Cystic Acne'],
            'potency': 3,
            'official_website': 'https://www.laroche-posay.us/our-products/acne-oily-skin/acne-face-wash/effaclar-medicated-acne-face-wash-effaclarmedacnefacewash.html'
        },
        {
            'name': 'Salicylic Acid Cleanser',
            'brand': 'The Ordinary',
            'category': 'Cleanser',
            'description': 'A gentle exfoliating cleanser with 2% salicylic acid that cleanses the skin and removes makeup.',
            'key_ingredients': ['Salicylic Acid 2%', 'Squalane'],
            'price': 8.20,
            'rating': 4.2,
            'image_url': 'ordinary_sa_cleanser.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 2,
            'official_website': 'https://theordinary.com/en-us/salicylic-acid-2-solution-exfoliator-100436.html'
        },
        {
            'name': 'Oil-Free Acne Wash',
            'brand': 'Neutrogena',
            'category': 'Cleanser',
            'description': 'Maximum strength salicylic acid acne treatment cleanser that fights and prevents breakouts.',
            'key_ingredients': ['Salicylic Acid 2%'],
            'price': 9.99,
            'rating': 4.0,
            'image_url': 'neutrogena_oil_free.jpg',
            'suitable_for': ['Oily', 'Combination', 'Acne-Prone'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 2,
            'official_website': 'https://www.neutrogena.com/products/skincare/oil-free-acne-wash/6801710.html'
        },
        {
            'name': 'Niacinamide 10% + Zinc 1%',
            'brand': 'The Ordinary',
            'category': 'Treatment',
            'description': 'High-strength vitamin and mineral formula to reduce the appearance of blemishes and congestion.',
            'key_ingredients': ['Niacinamide 10%', 'Zinc PCA 1%'],
            'price': 6.50,
            'rating': 4.3,
            'image_url': 'ordinary_niacinamide.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Dry', 'Normal', 'Sensitive'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Hormonal Acne'],
            'potency': 2,
            'official_website': 'https://theordinary.com/en-us/niacinamide-10-zinc-1-serum-100436.html'
        },
        {
            'name': 'Adapalene Gel 0.1%',
            'brand': 'Differin',
            'category': 'Treatment',
            'description': 'Once-daily topical retinoid that treats acne deep in the pores at the source, prevents new acne from forming, and restores skin tone and texture.',
            'key_ingredients': ['Adapalene 0.1%'],
            'price': 14.99,
            'rating': 4.5,
            'image_url': 'differin_gel.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Normal'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Pustules', 'Hormonal Acne', 'Adult Acne'],
            'potency': 3,
            'official_website': 'https://www.differin.com/shop/differin-gel'
        },
        {
            'name': 'PM Facial Moisturizing Lotion',
            'brand': 'CeraVe',
            'category': 'Moisturizer',
            'description': 'Night cream with hyaluronic acid and niacinamide to help restore and maintain the skin\'s natural barrier overnight.',
            'key_ingredients': ['Ceramides', 'Hyaluronic Acid', 'Niacinamide'],
            'price': 16.99,
            'rating': 4.7,
            'image_url': 'cerave_pm_lotion.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Dry', 'Normal', 'Sensitive'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules', 'Hormonal Acne', 'Adult Acne'],
            'potency': 1,
            'official_website': 'https://www.cerave.com/skincare/moisturizers/pm-facial-moisturizing-lotion'
        },
        {
            'name': 'Deep Cleansing Clay Mask',
            'brand': 'Innisfree',
            'category': 'Mask',
            'description': 'Pore-clearing clay mask with natural volcanic clusters that absorbs excess oil and impurities for clearer, smoother skin.',
            'key_ingredients': ['Jeju Volcanic Clusters', 'AHA', 'Glycerin'],
            'price': 15.00,
            'rating': 4.3,
            'image_url': 'innisfree_clay_mask.jpg',
            'suitable_for': ['Oily', 'Combination'],
            'treats_concerns': ['Blackheads', 'Whiteheads', 'Papules'],
            'potency': 2,
            'official_website': 'https://us.innisfree.com/products/pore-clearing-clay-mask-with-volcanic-clusters'
        },
        {
            'name': 'Acne Clear Invisible Dots',
            'brand': 'COSRX',
            'category': 'Treatment',
            'description': 'Hydrocolloid patches that help reduce pimple size and redness overnight by absorbing impurities and protecting from bacteria.',
            'key_ingredients': ['Hydrocolloid'],
            'price': 7.00,
            'rating': 4.6,
            'image_url': 'cosrx_pimple_patch.jpg',
            'suitable_for': ['All Skin Types', 'Oily', 'Combination', 'Dry', 'Normal', 'Sensitive'],
            'treats_concerns': ['Pustules', 'Cystic Acne'],
            'potency': 1,
            'official_website': 'https://www.cosrx.com/products/ac-collection-acne-patch'
        }
    ]
    
    return pd.DataFrame(products)
