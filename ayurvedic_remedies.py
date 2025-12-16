def get_ayurvedic_remedies(acne_concern):
    """
    Get Ayurvedic home remedies for the specified acne concern.
    
    Args:
        acne_concern: The type of acne concern
    
    Returns:
        List of dictionaries with Ayurvedic remedies
    """
    all_remedies = {
        'Blackheads': [
            {
                'name': 'Multani Mitti (Fuller\'s Earth) Mask',
                'ingredients': ['2 tbsp Multani Mitti', '1 tbsp Rose Water', '5 drops Lemon Juice'],
                'preparation': 'Mix all ingredients to form a paste. Apply to affected areas, leave for 15 minutes, then rinse with lukewarm water.',
                'frequency': '2-3 times per week',
                'benefits': 'Removes excess oil, unclogs pores, and gently exfoliates to remove blackheads.',
                'expected_results': {
                    'week1': 'Initial reduction in oiliness, slight improvement in blackhead appearance',
                    'week2': 'Reduced number of blackheads, smoother skin texture',
                    'week4': 'Significantly fewer blackheads, clearer and more refined pores'
                }
            },
            {
                'name': 'Neem and Tulsi Paste',
                'ingredients': ['10-12 Neem leaves', '10-12 Tulsi (Holy Basil) leaves', '1 tsp Honey'],
                'preparation': 'Grind neem and tulsi leaves to make a paste. Add honey and mix well. Apply to affected areas for 20 minutes, then wash off.',
                'frequency': '2 times per week',
                'benefits': 'Neem has antibacterial properties, while tulsi helps detoxify skin. Together they help remove blackheads and prevent new ones from forming.',
                'expected_results': {
                    'week1': 'Mild reduction in inflammation, slight improvement in blackheads',
                    'week2': 'Decreased oil production, fewer new blackheads forming',
                    'week4': 'Clearer pores, prevention of new blackheads, overall improvement in skin clarity'
                }
            },
            {
                'name': 'Besan and Turmeric Scrub',
                'ingredients': ['2 tbsp Besan (Gram Flour)', '1/4 tsp Turmeric', '1 tbsp Plain Yogurt'],
                'preparation': 'Mix all ingredients to form a paste. Gently massage on face in circular motions, leave for 10 minutes, then rinse off.',
                'frequency': '1-2 times per week',
                'benefits': 'Gently exfoliates, removes impurities, and reduces blackheads over time.',
                'expected_results': {
                    'week1': 'Smoother skin texture, temporary brightening effect',
                    'week2': 'Gradual reduction in blackheads, improved skin tone',
                    'week4': 'Noticeable decrease in blackheads, more even complexion and brighter skin'
                }
            },
            {
                'name': 'Lemon and Honey Spot Treatment',
                'ingredients': ['1/2 tsp Fresh Lemon Juice', '1 tsp Raw Honey'],
                'preparation': 'Mix lemon juice with honey and apply directly to blackhead-prone areas. Leave for 10-15 minutes, then rinse with lukewarm water.',
                'frequency': '2-3 times per week',
                'benefits': 'Lemon\'s natural acids help dissolve blackheads while honey provides antibacterial and hydrating properties.',
                'expected_results': {
                    'week1': 'Initial tingling sensation indicating exfoliation, slight fading of blackheads',
                    'week2': 'Visible reduction in blackhead size and number, improved skin texture',
                    'week4': 'Significantly reduced blackheads, brighter and more even skin tone'
                }
            },
            {
                'name': 'Rice Flour and Apple Cider Vinegar Scrub',
                'ingredients': ['2 tbsp Rice Flour', '1 tbsp Apple Cider Vinegar', '1 tsp Aloe Vera Gel'],
                'preparation': 'Mix ingredients to form a paste. Gently scrub on dampened face in circular motions for 2-3 minutes, then rinse thoroughly.',
                'frequency': 'Once per week',
                'benefits': 'Rice flour provides gentle physical exfoliation while ACV helps dissolve oil buildup in pores.',
                'expected_results': {
                    'week1': 'Immediate improvement in skin texture, temporary pore tightening',
                    'week2': 'Gradual clearing of blackheads, reduced oiliness in T-zone',
                    'week4': 'Significant reduction in blackheads, smoother skin surface, more refined pores'
                }
            },
            {
                'name': 'Activated Charcoal and Aloe Vera Mask',
                'ingredients': ['1 tsp Activated Charcoal Powder', '2 tbsp Fresh Aloe Vera Gel', '3 drops Tea Tree Oil'],
                'preparation': 'Mix all ingredients to form a smooth paste. Apply to affected areas, leave for 15-20 minutes until dry, then rinse off.',
                'frequency': 'Once per week',
                'benefits': 'Activated charcoal draws impurities from deep within pores while aloe soothes and tea tree disinfects.',
                'expected_results': {
                    'week1': 'Immediate feeling of purified skin, temporary pore tightening',
                    'week2': 'Noticeable reduction in blackhead appearance, less oily T-zone',
                    'week4': 'Significantly clearer pores, reduced blackheads, and prevention of new formations'
                }
            },
            {
                'name': 'Fenugreek and Lemon Scrub',
                'ingredients': ['1 tbsp Fenugreek (Methi) Powder', '1 tsp Lemon Juice', '1 tsp Honey'],
                'preparation': 'Mix ingredients to form a paste. Apply to face, focusing on blackhead-prone areas. Gently scrub for 1-2 minutes, leave for 10 minutes, then rinse off.',
                'frequency': 'Twice per week',
                'benefits': 'Fenugreek has natural exfoliating properties while lemon helps dissolve oil and sebum trapped in pores.',
                'expected_results': {
                    'week1': 'Mild exfoliation and cleansing effect, softened blackheads',
                    'week2': 'Reduced number of blackheads, improvement in skin texture',
                    'week4': 'Significantly fewer blackheads, prevention of new blackheads, brighter complexion'
                }
            },
            {
                'name': 'Cucumber and Mint Cooling Pack',
                'ingredients': ['1/2 Cucumber (pureed)', '1 tbsp Fresh Mint Leaves (chopped)', '1 tsp Kaolin Clay'],
                'preparation': 'Blend cucumber and mint leaves. Mix with kaolin clay to form a paste. Apply to face, focusing on T-zone. Leave for 20 minutes, then rinse with cool water.',
                'frequency': '2 times per week',
                'benefits': 'Reduces excess oil production, soothes inflamed skin, and helps clear pores of debris that causes blackheads.',
                'expected_results': {
                    'week1': 'Immediate cooling and pore-tightening effect, reduced redness',
                    'week2': 'Decreased oil production, fewer new blackheads forming',
                    'week4': 'Visibly clearer pores, significant reduction in blackheads, more balanced oil production'
                }
            },
            {
                'name': 'Licorice Root and Green Tea Toner',
                'ingredients': ['2 tsp Licorice Root Powder', '1/4 cup Brewed Green Tea (cooled)', '5 drops Tea Tree Oil'],
                'preparation': 'Steep licorice root in green tea for 30 minutes. Strain and add tea tree oil. Apply with cotton pad to affected areas after cleansing.',
                'frequency': 'Twice daily',
                'benefits': 'Licorice has anti-inflammatory properties while green tea is rich in antioxidants that help regulate sebum production.',
                'expected_results': {
                    'week1': 'Immediate refreshing effect, temporary pore tightening',
                    'week2': 'Gradual reduction in blackhead formation, improved skin clarity',
                    'week4': 'Significant improvement in pore appearance, prevention of new blackheads, more even skin tone'
                }
            },
            {
                'name': 'Jojoba Oil Massage',
                'ingredients': ['1 tsp Jojoba Oil', '2 drops Rosemary Essential Oil'],
                'preparation': 'Mix oils together. Gently massage into clean skin using circular motions for 2-3 minutes, focusing on blackhead-prone areas. Blot excess oil with a tissue.',
                'frequency': 'Nightly',
                'benefits': 'Jojoba oil mimics skin\'s natural sebum, helping to dissolve existing blackheads and balance oil production.',
                'expected_results': {
                    'week1': 'Initial purging possible as oil dissolves blockages, softer skin texture',
                    'week2': 'Reduction in blackhead size and appearance, more balanced oil production',
                    'week4': 'Significant clearing of blackheads, prevention of new formations, more balanced skin'
                }
            }
        ],
        'Whiteheads': [
            {
                'name': 'Aloe Vera and Tea Tree Oil',
                'ingredients': ['2 tbsp Fresh Aloe Vera Gel', '2-3 drops Tea Tree Oil'],
                'preparation': 'Mix fresh aloe vera gel with tea tree oil. Apply to affected areas and leave overnight. Rinse in the morning.',
                'frequency': 'Daily at night',
                'benefits': 'Aloe soothes inflammation while tea tree oil\'s antibacterial properties help eliminate whiteheads.',
                'expected_results': {
                    'week1': 'Reduced inflammation, initial drying of existing whiteheads',
                    'week2': 'Fewer new whiteheads, existing ones start to diminish',
                    'week4': 'Significant reduction in whiteheads, calmer skin, prevention of new formations'
                }
            },
            {
                'name': 'Fenugreek Paste',
                'ingredients': ['1 tbsp Fenugreek (Methi) Seeds', 'Water for soaking'],
                'preparation': 'Soak fenugreek seeds overnight, then grind into a paste. Apply to face, leave for 20 minutes, then rinse off.',
                'frequency': '3 times per week',
                'benefits': 'Fenugreek has anti-inflammatory properties that help reduce whiteheads and prevent breakouts.',
                'expected_results': {
                    'week1': 'Initial purging possible, with some whiteheads coming to surface',
                    'week2': 'Visibly fewer whiteheads, improved skin texture',
                    'week4': 'Clear reduction in whitehead formation, smoother skin overall'
                }
            },
            {
                'name': 'Orange Peel Powder Mask',
                'ingredients': ['1 tbsp Orange Peel Powder', '1 tbsp Plain Yogurt', '1/2 tsp Honey'],
                'preparation': 'Mix all ingredients to form a paste. Apply to face, leave for 15-20 minutes, then rinse off with cool water.',
                'frequency': '2 times per week',
                'benefits': 'Rich in vitamin C, helps clear pores and reduce whiteheads while brightening skin.',
                'expected_results': {
                    'week1': 'Gentle exfoliation, brighter skin tone',
                    'week2': 'Reduction in whitehead size, improved skin clarity',
                    'week4': 'Significant decrease in whiteheads, more even skin tone, brighter complexion'
                }
            },
            {
                'name': 'Neem and Basil Steam Treatment',
                'ingredients': ['10-15 Neem Leaves', 'Handful of Basil Leaves', '4 cups Boiling Water'],
                'preparation': 'Add leaves to boiling water. Position face about 12 inches above the steam with a towel over your head to trap the steam. Steam for 5-10 minutes.',
                'frequency': '1-2 times per week',
                'benefits': 'Steam helps open pores while neem and basil provide antibacterial and purifying benefits to soften and remove whiteheads.',
                'expected_results': {
                    'week1': 'Improved circulation, softening of whiteheads',
                    'week2': 'Some whiteheads naturally expelled, fewer new formations',
                    'week4': 'Significant reduction in whiteheads, clearer pores, prevention of new whiteheads'
                }
            },
            {
                'name': 'Turmeric and Chickpea Flour Mask',
                'ingredients': ['1 tbsp Chickpea Flour (Besan)', '1/4 tsp Turmeric Powder', '1 tbsp Raw Milk', '1/2 tsp Honey'],
                'preparation': 'Mix all ingredients to form a smooth paste. Apply to clean face, allow to dry for 15-20 minutes, then rinse with lukewarm water.',
                'frequency': '2-3 times per week',
                'benefits': 'Gently exfoliates while turmeric provides anti-inflammatory and antibacterial benefits to treat whiteheads.',
                'expected_results': {
                    'week1': 'Improved skin tone, mild exfoliation of dead skin cells',
                    'week2': 'Fewer new whiteheads forming, reduction in existing ones',
                    'week4': 'Significantly clearer skin, reduced occurrence of whiteheads, brighter complexion'
                }
            },
            {
                'name': 'Potato and Lemon Juice Pack',
                'ingredients': ['1 Small Potato (grated)', '1 tsp Lemon Juice', '1/2 tsp Honey'],
                'preparation': 'Extract juice from grated potato by squeezing through a clean cloth. Mix with lemon juice and honey. Apply to face, leave for 15 minutes, then rinse off.',
                'frequency': '3 times per week',
                'benefits': 'Natural acids in potato and lemon help dissolve dead skin cells and unclog pores that cause whiteheads.',
                'expected_results': {
                    'week1': 'Mild skin brightening, initial loosening of whiteheads',
                    'week2': 'Noticeable reduction in number of whiteheads, improved skin texture',
                    'week4': 'Significantly fewer whiteheads, brighter skin tone, more refined pores'
                }
            },
            {
                'name': 'Triphala and Honey Cleanser',
                'ingredients': ['1 tsp Triphala Powder', '1 tbsp Raw Honey', '1 tsp Rose Water'],
                'preparation': 'Mix ingredients to form a paste. Massage gently onto damp skin for 2 minutes. Leave for another 5 minutes, then rinse thoroughly.',
                'frequency': 'Daily (evening)',
                'benefits': 'Triphala detoxifies skin while honey provides antibacterial properties and gentle exfoliation to remove whiteheads.',
                'expected_results': {
                    'week1': 'Initial deep cleansing feeling, some purging possible',
                    'week2': 'Decreased formation of new whiteheads, improved skin clarity',
                    'week4': 'Significant reduction in whiteheads, more balanced skin, prevention of new formations'
                }
            },
            {
                'name': 'Tomato Pulp and Fuller\'s Earth Mask',
                'ingredients': ['2 tbsp Fresh Tomato Pulp', '1 tbsp Multani Mitti (Fuller\'s Earth)', '1/2 tsp Sandalwood Powder'],
                'preparation': 'Mix all ingredients to form a smooth paste. Apply to face, leave until completely dry (about 20 minutes), then rinse off with cool water.',
                'frequency': 'Twice weekly',
                'benefits': 'Natural acids in tomato help exfoliate while fuller\'s earth draws out impurities from pores, reducing whiteheads.',
                'expected_results': {
                    'week1': 'Mild astringent effect, temporary pore tightening',
                    'week2': 'Reduction in whitehead formation, improved oil control',
                    'week4': 'Significantly fewer whiteheads, more refined pores, clearer complexion'
                }
            },
            {
                'name': 'Apple Cider Vinegar and Green Tea Toner',
                'ingredients': ['1 tbsp Apple Cider Vinegar', '3 tbsp Brewed Green Tea (cooled)', '1 tsp Aloe Vera Gel'],
                'preparation': 'Mix all ingredients in a small bottle. Apply with a cotton pad to affected areas after cleansing.',
                'frequency': 'Twice daily',
                'benefits': 'ACV helps balance skin pH while green tea provides antioxidants that reduce inflammation and help prevent whiteheads.',
                'expected_results': {
                    'week1': 'Immediate refreshing and tightening effect, slightly reduced inflammation',
                    'week2': 'Improved clarity, fewer new whiteheads forming',
                    'week4': 'Significantly clearer skin, prevention of new whiteheads, more balanced oil production'
                }
            },
            {
                'name': 'Gooseberry (Amla) and Licorice Paste',
                'ingredients': ['1 tbsp Amla Powder', '1 tsp Licorice Root Powder', '1 tbsp Rose Water'],
                'preparation': 'Mix powders with rose water to form a paste. Apply to face, focusing on whitehead-prone areas. Leave for 15 minutes, then rinse off.',
                'frequency': '2 times per week',
                'benefits': 'Amla is rich in vitamin C that helps clear skin while licorice soothes inflammation and helps reduce whiteheads.',
                'expected_results': {
                    'week1': 'Mild exfoliation, initial brightening effect',
                    'week2': 'Reduced appearance of whiteheads, improved skin texture',
                    'week4': 'Significant reduction in whiteheads, more even skin tone, prevention of new formations'
                }
            }
        ],
        'Papules': [
            {
                'name': 'Neem and Coriander Juice',
                'ingredients': ['Handful of Neem Leaves', 'Handful of Coriander Leaves', '1 tsp Lemon Juice'],
                'preparation': 'Blend neem and coriander leaves with a little water to extract juice. Mix with lemon juice and apply to affected areas. Rinse after 20 minutes.',
                'frequency': '3-4 times per week',
                'benefits': 'Reduces inflammation and redness associated with papules. Neem\'s antibacterial properties help heal acne faster.',
                'expected_results': {
                    'week1': 'Initial cooling effect, slight reduction in redness',
                    'week2': 'Noticeable reduction in papule size and inflammation',
                    'week4': 'Significant improvement in papules, reduced occurrence of new formations'
                }
            },
            {
                'name': 'Sandalwood and Rose Water Paste',
                'ingredients': ['2 tbsp Sandalwood Powder', 'Rose Water (as needed)'],
                'preparation': 'Mix sandalwood powder with rose water to form a paste. Apply to affected areas, leave until dry, then rinse off.',
                'frequency': 'Daily',
                'benefits': 'Sandalwood has cooling and anti-inflammatory properties that help reduce redness and inflammation of papules.',
                'expected_results': {
                    'week1': 'Soothing effect on inflamed skin, mild reduction in redness',
                    'week2': 'Decreased papule size, less inflammation and tenderness',
                    'week4': 'Significant clearing of papules, prevention of new formations, more even skin tone'
                }
            },
            {
                'name': 'Turmeric Milk Paste',
                'ingredients': ['1/2 tsp Turmeric Powder', '1 tbsp Milk'],
                'preparation': 'Mix turmeric with milk to form a paste. Apply to affected areas for 15-20 minutes, then rinse off.',
                'frequency': 'Daily',
                'benefits': 'Turmeric has strong anti-inflammatory and antibacterial properties that help reduce papules.',
                'expected_results': {
                    'week1': 'Initial reduction in redness, calming effect on inflamed papules',
                    'week2': 'Visibly smaller papules, decreased inflammation',
                    'week4': 'Significant improvement in papule healing time, fewer new formations'
                }
            },
            {
                'name': 'Aloe Vera and Calendula Gel',
                'ingredients': ['2 tbsp Fresh Aloe Vera Gel', '1 tsp Calendula Extract or Oil', '2 drops Lavender Essential Oil'],
                'preparation': 'Mix all ingredients thoroughly. Apply a thin layer to affected areas. Leave on overnight.',
                'frequency': 'Nightly',
                'benefits': 'Aloe and calendula work synergistically to reduce inflammation, redness, and irritation associated with papules.',
                'expected_results': {
                    'week1': 'Initial soothing effect, reduced redness overnight',
                    'week2': 'Decreased inflammation, papules begin to flatten and resolve faster',
                    'week4': 'Significantly reduced healing time of papules, prevention of scarring'
                }
            },
            {
                'name': 'Holy Basil (Tulsi) and Mint Compress',
                'ingredients': ['15-20 Holy Basil Leaves', '10 Mint Leaves', '2 cups Water'],
                'preparation': 'Boil leaves in water for 10 minutes. Strain and let cool slightly. Soak a clean cloth in the liquid and apply as a compress to affected areas for 5-10 minutes.',
                'frequency': 'Twice daily',
                'benefits': 'Both herbs have antibacterial and anti-inflammatory properties that help reduce papules and prevent infection.',
                'expected_results': {
                    'week1': 'Immediate cooling and calming effect, temporary reduction in redness',
                    'week2': 'Decreased inflammation, reduced papule formation',
                    'week4': 'Significantly fewer papules, faster healing time, more balanced skin'
                }
            },
            {
                'name': 'Licorice Root and Honey Mask',
                'ingredients': ['1 tsp Licorice Root Powder', '1 tbsp Raw Honey', '1/2 tsp Aloe Vera Gel'],
                'preparation': 'Mix all ingredients to form a paste. Apply to affected areas, leave for 20 minutes, then rinse off with lukewarm water.',
                'frequency': '3 times per week',
                'benefits': 'Licorice contains glabridin which helps reduce inflammation and redness, while honey provides antibacterial benefits.',
                'expected_results': {
                    'week1': 'Initial calming effect, slight reduction in inflammation',
                    'week2': 'Noticeably reduced redness, papules begin to heal faster',
                    'week4': 'Significantly fewer papules, reduced inflammation, prevention of new formations'
                }
            },
            {
                'name': 'Guduchi (Giloy) and Neem Tea Spray',
                'ingredients': ['1 tbsp Dried Guduchi', '1 tbsp Dried Neem', '1 cup Water', '5 drops Tea Tree Oil'],
                'preparation': 'Boil herbs in water for 15 minutes. Strain, cool, and add tea tree oil. Transfer to spray bottle and mist onto affected areas.',
                'frequency': '3-4 times daily',
                'benefits': 'Guduchi has immune-modulating properties while neem and tea tree provide powerful antibacterial action to heal papules.',
                'expected_results': {
                    'week1': 'Refreshing and slightly drying effect on papules',
                    'week2': 'Reduced inflammation, faster healing of existing papules',
                    'week4': 'Significant reduction in papule formation, clearer skin overall'
                }
            },
            {
                'name': 'Neem and Clay Cooling Mask',
                'ingredients': ['1 tbsp Neem Powder', '1 tbsp Bentonite or Kaolin Clay', '1 tsp Raw Honey', 'Rose Water (as needed)'],
                'preparation': 'Mix all ingredients to form a smooth paste. Apply to affected areas, leave until completely dry (about 20 minutes), then rinse off.',
                'frequency': 'Twice weekly',
                'benefits': 'Neem fights bacteria while clay draws out impurities and reduces inflammation of papules.',
                'expected_results': {
                    'week1': 'Immediate relief from inflammation, temporary pore tightening',
                    'week2': 'Reduced size and number of papules, less redness',
                    'week4': 'Significant improvement in skin texture, fewer papules, faster healing time'
                }
            },
            {
                'name': 'Manjistha and Turmeric Milk',
                'ingredients': ['1 tsp Manjistha Powder', '1/4 tsp Turmeric', '1 cup Warm Milk (or Almond Milk)', '1 tsp Honey'],
                'preparation': 'Mix powders into warm milk, add honey. Drink warm and also apply a small amount topically to affected areas.',
                'frequency': 'Drink daily, apply topically once daily',
                'benefits': 'Manjistha purifies blood and reduces inflammation from within, while turmeric provides both internal and external anti-inflammatory benefits.',
                'expected_results': {
                    'week1': 'Initial internal detoxification, possible slight purging',
                    'week2': 'Reduced formation of new papules, existing ones heal faster',
                    'week4': 'Significant improvement in skin clarity, reduced inflammation, fewer papules'
                }
            },
            {
                'name': 'Triphala and Aloe Face Pack',
                'ingredients': ['1 tsp Triphala Powder', '2 tbsp Fresh Aloe Vera Gel', '1/2 tsp Honey'],
                'preparation': 'Mix all ingredients to form a paste. Apply to face, leave for 20 minutes, then rinse with lukewarm water.',
                'frequency': '3 times per week',
                'benefits': 'Triphala detoxifies and purifies skin while aloe provides soothing anti-inflammatory benefits for papules.',
                'expected_results': {
                    'week1': 'Initial purifying effect, slight reduction in inflammation',
                    'week2': 'Decreased papule size, faster healing time',
                    'week4': 'Significant improvement in skin clarity, fewer papules, more balanced skin'
                }
            }
        ],
        'Pustules': [
            {
                'name': 'Neem Oil Spot Treatment',
                'ingredients': ['Few drops of Neem Oil', '1 tsp Aloe Vera Gel'],
                'preparation': 'Mix neem oil with aloe vera gel. Apply directly to pustules as a spot treatment. Leave overnight.',
                'frequency': 'Nightly',
                'benefits': 'Neem oil is a powerful antibacterial agent that helps dry out pustules and kill acne-causing bacteria.',
                'expected_results': {
                    'week1': 'Initial drying effect on pustules, reduced inflammation',
                    'week2': 'Pustules begin to heal faster, reduced redness',
                    'week4': 'Significantly reduced healing time, prevention of new pustules'
                }
            },
            {
                'name': 'Garlic and Honey Treatment',
                'ingredients': ['1 Garlic Clove', '1 tsp Honey'],
                'preparation': 'Crush garlic and mix with honey. Apply directly to pustules for 5-10 minutes (not longer as garlic can irritate skin), then wash off.',
                'frequency': '2-3 times per week',
                'benefits': 'Garlic has strong antimicrobial properties that help kill bacteria in pustules.',
                'expected_results': {
                    'week1': 'Initial tingling and purifying effect, beginning to dry pustules',
                    'week2': 'Noticeably reduced pustule size, decreased redness',
                    'week4': 'Significantly faster healing time, fewer new pustule formations'
                }
            },
            {
                'name': 'Amla and Neem Powder Paste',
                'ingredients': ['1 tbsp Amla Powder', '1 tbsp Neem Powder', 'Rose Water (as needed)'],
                'preparation': 'Mix amla and neem powders with rose water to form a paste. Apply to affected areas for 20 minutes, then rinse off.',
                'frequency': '2-3 times per week',
                'benefits': 'Combination helps fight bacteria, reduce inflammation, and dry out pustules.',
                'expected_results': {
                    'week1': 'Mild drying of pustules, initial reduction in inflammation',
                    'week2': 'Pustules begin to heal faster, decreased formation of new ones',
                    'week4': 'Significant improvement in skin clarity, reduction in pustule occurrence'
                }
            },
            {
                'name': 'Tea Tree and Clay Spot Treatment',
                'ingredients': ['1 tbsp Bentonite Clay', '1 tsp Apple Cider Vinegar', '3 drops Tea Tree Oil'],
                'preparation': 'Mix ingredients to form a thick paste. Apply directly to pustules before bed, allow to dry completely, leave overnight.',
                'frequency': 'Nightly for active pustules',
                'benefits': 'Clay draws out pus while tea tree oil disinfects and ACV helps balance skin pH.',
                'expected_results': {
                    'week1': 'Immediate drying effect on pustules, reduced inflammation',
                    'week2': 'Pustules heal faster and are less inflamed, fewer new formations',
                    'week4': 'Significant reduction in pustules, faster healing time, prevention of scarring'
                }
            },
            {
                'name': 'Turmeric and Black Pepper Paste',
                'ingredients': ['1/2 tsp Turmeric Powder', 'Pinch of Black Pepper', '1 tsp Honey', '1/2 tsp Aloe Vera Gel'],
                'preparation': 'Mix all ingredients to form a paste. Apply as spot treatment directly to pustules. Leave for 20 minutes, then rinse off.',
                'frequency': 'Twice daily',
                'benefits': 'Turmeric has potent anti-inflammatory properties while black pepper enhances absorption and provides additional antibacterial benefits.',
                'expected_results': {
                    'week1': 'Initial reduction in redness and inflammation, beginning to dry pustules',
                    'week2': 'Decreased pustule size, faster healing, reduced pain',
                    'week4': 'Significantly fewer pustules, prevention of new formations, reduced scarring'
                }
            },
            {
                'name': 'Calendula and Witch Hazel Solution',
                'ingredients': ['2 tbsp Calendula Petals or 1 tsp Extract', '1/4 cup Witch Hazel', '5 drops Tea Tree Oil'],
                'preparation': 'If using petals, steep in witch hazel for 24 hours, then strain. Add tea tree oil. Apply to pustules with a cotton swab 3-4 times daily.',
                'frequency': 'Multiple times throughout the day',
                'benefits': 'Calendula reduces inflammation while witch hazel and tea tree oil dry out pustules and fight bacteria.',
                'expected_results': {
                    'week1': 'Immediate cooling effect, reduced redness, beginning to dry pustules',
                    'week2': 'Faster healing time of pustules, decreased inflammation',
                    'week4': 'Significantly improved skin clarity, fewer pustules, prevention of scarring'
                }
            },
            {
                'name': 'Holy Basil and Sandalwood Pack',
                'ingredients': ['1 tbsp Holy Basil (Tulsi) Paste', '1 tsp Sandalwood Powder', '1 tsp Rose Water'],
                'preparation': 'Make paste from fresh basil leaves or use powder. Mix with sandalwood and rose water. Apply to affected areas for 15-20 minutes, then rinse.',
                'frequency': 'Daily',
                'benefits': 'Holy basil has strong antibacterial properties while sandalwood reduces inflammation and cools irritated skin.',
                'expected_results': {
                    'week1': 'Initial cooling and soothing effect, slight reduction in pustule inflammation',
                    'week2': 'Pustules begin to dry and heal faster, reduced formation of new ones',
                    'week4': 'Significant improvement in skin clarity, fewer pustules, more even skin tone'
                }
            },
            {
                'name': 'Lodhra Bark and Manjistha Treatment',
                'ingredients': ['1 tsp Lodhra Bark Powder', '1 tsp Manjistha Powder', '1 tbsp Aloe Vera Gel'],
                'preparation': 'Mix powders with aloe vera gel to form a paste. Apply to affected areas, leave for 20 minutes, then rinse off.',
                'frequency': '3 times per week',
                'benefits': 'Lodhra bark has astringent properties that help dry pustules while Manjistha purifies blood and reduces inflammation.',
                'expected_results': {
                    'week1': 'Gentle purifying effect, beginning to dry pustules',
                    'week2': 'Reduced inflammation, pustules heal faster',
                    'week4': 'Significantly fewer pustules, improved skin texture, reduced scarring'
                }
            },
            {
                'name': 'Neem and Guduchi Steam Treatment',
                'ingredients': ['1 tbsp Neem Leaves (dried)', '1 tbsp Guduchi Stem (dried)', '4 cups Boiling Water'],
                'preparation': 'Add herbs to boiling water. Position face 10-12 inches above the steam with a towel over your head. Steam for 5-7 minutes.',
                'frequency': 'Twice weekly',
                'benefits': 'Steam helps bring pustules to a head while the herbs provide antibacterial and anti-inflammatory benefits.',
                'expected_results': {
                    'week1': 'Initial purging possible as pustules come to a head',
                    'week2': 'Pustules drain and heal faster, fewer new formations',
                    'week4': 'Significant improvement in skin clarity, reduction in pustule occurrence'
                }
            },
            {
                'name': 'Camphor and Neem Oil Blend',
                'ingredients': ['Small Pinch of Camphor', '10 drops Neem Oil', '1 tsp Aloe Vera Gel'],
                'preparation': 'Dissolve camphor in neem oil, then mix with aloe vera gel. Apply as spot treatment to pustules at night.',
                'frequency': 'Nightly',
                'benefits': 'Camphor helps dry out pustules while neem oil fights bacteria and reduces inflammation.',
                'expected_results': {
                    'week1': 'Immediate cooling, slight numbing effect, beginning to dry pustules',
                    'week2': 'Reduced inflammation and size of pustules, faster healing',
                    'week4': 'Significantly fewer pustules, prevention of new formations, reduced scarring'
                }
            }
        ],
        'Cystic Acne': [
            {
                'name': 'Triphala Infusion',
                'ingredients': ['1 tsp Triphala Powder', '1 cup Hot Water', '1 tsp Honey'],
                'preparation': 'Steep triphala powder in hot water for 10 minutes. Add honey. Drink this infusion and also apply the cooled liquid to affected areas.',
                'frequency': 'Drink daily, apply topically twice daily',
                'benefits': 'Triphala has anti-inflammatory properties and helps detoxify from inside out, reducing severity of cystic acne.',
                'expected_results': {
                    'week1': 'Initial detoxification effect, slight reduction in cyst pain',
                    'week2': 'Reduced inflammation of existing cysts, fewer new formations',
                    'week4': 'Significant improvement in cyst healing time, reduced occurrence and size'
                }
            },
            {
                'name': 'Aloe Vera and Turmeric Compress',
                'ingredients': ['3 tbsp Fresh Aloe Vera Gel', '1/2 tsp Turmeric', 'Clean cloth for compress'],
                'preparation': 'Mix aloe vera and turmeric. Apply to affected areas, cover with a warm clean cloth for 15 minutes.',
                'frequency': 'Twice daily',
                'benefits': 'Reduces inflammation, pain, and redness associated with cystic acne.',
                'expected_results': {
                    'week1': 'Immediate pain relief, slight reduction in inflammation',
                    'week2': 'Decreased size of cysts, reduced tenderness',
                    'week4': 'Significantly smaller cysts, faster healing time, less recurrence'
                }
            },
            {
                'name': 'Guggulu Supplement',
                'ingredients': ['Guggulu supplement (as directed)'],
                'preparation': 'Take guggulu supplement as directed by an Ayurvedic practitioner.',
                'frequency': 'As recommended by practitioner',
                'benefits': 'Traditional Ayurvedic herb known for treating cystic acne by reducing inflammation and purifying blood.',
                'expected_results': {
                    'week1': 'Initial purification effect, slight improvement in inflammation',
                    'week2': 'Reduced formation of new cysts, existing ones less painful',
                    'week4': 'Significant reduction in cyst occurrence, existing ones heal faster'
                }
            },
            {
                'name': 'Neem and Manjistha Tea',
                'ingredients': ['1 tsp Neem Powder', '1 tsp Manjistha Powder', '2 cups Water', 'Honey to taste'],
                'preparation': 'Boil powders in water for 10 minutes. Strain, add honey if desired. Drink warm and apply cooled tea to affected areas.',
                'frequency': 'Drink 2 cups daily, apply topically twice daily',
                'benefits': 'Manjistha purifies blood while neem provides antibacterial properties to fight cystic acne from inside and out.',
                'expected_results': {
                    'week1': 'Initial detoxification effect, possible slight purging',
                    'week2': 'Reduced inflammation of cysts, fewer new formations',
                    'week4': 'Significant improvement in skin clarity, reduced cyst size and number'
                }
            },
            {
                'name': 'Gotu Kola and Licorice Root Paste',
                'ingredients': ['1 tbsp Gotu Kola Powder', '1 tsp Licorice Root Powder', '1 tbsp Aloe Vera Gel'],
                'preparation': 'Mix powders with aloe vera gel. Apply to affected areas, leave for 30 minutes, then rinse off.',
                'frequency': 'Daily',
                'benefits': 'Gotu Kola promotes wound healing and reduces scarring while licorice root reduces inflammation and redness.',
                'expected_results': {
                    'week1': 'Initial soothing effect, slight reduction in redness',
                    'week2': 'Noticeable decrease in cyst size and pain, improved healing',
                    'week4': 'Significantly reduced cyst formation, less scarring, faster healing'
                }
            },
            {
                'name': 'Neem Oil and Tea Tree Hot Compress',
                'ingredients': ['5 drops Neem Oil', '3 drops Tea Tree Oil', '1 cup Hot Water', 'Clean washcloth'],
                'preparation': 'Add oils to hot water. Soak washcloth, wring out excess water, and apply as a hot compress to affected areas for 5-10 minutes.',
                'frequency': 'Twice daily',
                'benefits': 'Heat helps bring cysts to a head while oils provide powerful antibacterial benefits.',
                'expected_results': {
                    'week1': 'Immediate relief from pain, slight reduction in inflammation',
                    'week2': 'Cysts begin to drain or reduce in size, less painful',
                    'week4': 'Significant improvement in cyst healing time, reduced occurrence'
                }
            },
            {
                'name': 'Kutki and Neem Internal Cleanse',
                'ingredients': ['1/2 tsp Kutki Powder', '1/2 tsp Neem Powder', '1 cup Warm Water', '1 tsp Honey'],
                'preparation': 'Mix powders in warm water, add honey. Drink on an empty stomach in the morning.',
                'frequency': 'Daily',
                'benefits': 'Kutki helps detoxify the liver while neem purifies blood, both addressing root causes of cystic acne.',
                'expected_results': {
                    'week1': 'Initial detoxification effect, possible slight purging',
                    'week2': 'Reduced formation of new cysts, improved energy and digestion',
                    'week4': 'Significant improvement in skin clarity, fewer and less severe cysts'
                }
            },
            {
                'name': 'Holy Basil and Coriander Juice',
                'ingredients': ['Handful of Holy Basil Leaves', 'Handful of Coriander Leaves', '1/2 cup Water'],
                'preparation': 'Blend leaves with water and strain to extract juice. Drink 2 tablespoons and apply remainder to affected areas.',
                'frequency': 'Daily',
                'benefits': 'Both herbs have blood-purifying and anti-inflammatory properties that help reduce severity of cystic acne.',
                'expected_results': {
                    'week1': 'Mild improvement in inflammation, slight reduction in cyst pain',
                    'week2': 'Reduced redness and size of cysts, fewer new formations',
                    'week4': 'Significant improvement in cyst healing, prevention of new cysts'
                }
            },
            {
                'name': 'Ashwagandha and Shatavari Balance',
                'ingredients': ['1/2 tsp Ashwagandha Powder', '1/2 tsp Shatavari Powder', '1 cup Warm Milk', 'Honey to taste'],
                'preparation': 'Mix powders in warm milk, add honey. Drink 30 minutes before bedtime.',
                'frequency': 'Daily',
                'benefits': 'Ashwagandha reduces stress (a trigger for cystic acne) while Shatavari balances hormones that contribute to cystic breakouts.',
                'expected_results': {
                    'week1': 'Initial stress reduction, improved sleep quality',
                    'week2': 'Gradual balancing of hormones, fewer new cystic breakouts',
                    'week4': 'Significant reduction in stress-triggered cysts, improved overall skin'
                }
            },
            {
                'name': 'Calendula and Turmeric Poultice',
                'ingredients': ['2 tbsp Calendula Flowers or 1 tsp Extract', '1/4 tsp Turmeric Powder', '1 tbsp Ground Flaxseed', 'Hot Water (as needed)'],
                'preparation': 'Mix ingredients with enough hot water to form a paste. Allow to cool until warm but not hot. Apply to cysts for 20 minutes.',
                'frequency': 'Twice daily',
                'benefits': 'Creates a drawing effect that helps bring cysts to a head while reducing inflammation and pain.',
                'expected_results': {
                    'week1': 'Immediate relief from pain, beginning to draw cysts to surface',
                    'week2': 'Cysts begin to drain or reduce in size, faster healing',
                    'week4': 'Significantly reduced healing time, fewer new cystic breakouts'
                }
            }
        ],
        'Hormonal Acne': [
            {
                'name': 'Spearmint Tea',
                'ingredients': ['1 tbsp Dried Spearmint Leaves', '1 cup Hot Water', 'Honey (optional)'],
                'preparation': 'Steep spearmint leaves in hot water for 5-10 minutes. Strain and drink. Can add honey to taste.',
                'frequency': '2-3 cups daily',
                'benefits': 'Spearmint tea helps regulate hormones, particularly reducing androgen levels that contribute to hormonal acne.',
                'expected_results': {
                    'week1': 'Slight improvement in new breakout formation',
                    'week2': 'Reduced oil production, fewer new hormonal breakouts',
                    'week4': 'Significant improvement in hormonal balance, fewer cyclical breakouts'
                }
            },
            {
                'name': 'Shatavari and Aloe Vera Juice',
                'ingredients': ['1 tsp Shatavari Powder', '2 tbsp Aloe Vera Juice', '1 cup Water'],
                'preparation': 'Mix shatavari powder and aloe vera juice in water. Drink on an empty stomach.',
                'frequency': 'Daily in the morning',
                'benefits': 'Shatavari helps balance hormones, particularly beneficial for women with hormonal acne.',
                'expected_results': {
                    'week1': 'Initial hormone balancing effect, slight improvement in skin',
                    'week2': 'Reduced premenstrual breakouts, improved skin clarity',
                    'week4': 'Significant improvement in hormonal acne cycles, more balanced skin throughout month'
                }
            },
            {
                'name': 'Neem and Tulsi Tea',
                'ingredients': ['5-7 Neem Leaves', '10-12 Tulsi Leaves', '1 cup Water', 'Honey (optional)'],
                'preparation': 'Boil neem and tulsi leaves in water for 10 minutes. Strain, add honey if desired, and drink.',
                'frequency': '1-2 cups daily',
                'benefits': 'Both neem and tulsi help purify blood and balance hormones, reducing hormonal acne.',
                'expected_results': {
                    'week1': 'Mild detoxification effect, slight improvement in skin clarity',
                    'week2': 'Reduced inflammation of existing breakouts, fewer new formations',
                    'week4': 'Significant balancing of hormonal fluctuations, more even skin throughout month'
                }
            },
            {
                'name': 'Licorice Root and Dandelion Tea',
                'ingredients': ['1 tsp Licorice Root', '1 tsp Dandelion Root', '1.5 cups Water', 'Lemon (optional)'],
                'preparation': 'Boil roots in water for 10 minutes. Strain, add lemon if desired. Drink twice daily.',
                'frequency': 'Twice daily',
                'benefits': 'Licorice helps regulate adrenal hormones while dandelion supports liver detoxification, both helping balance hormones.',
                'expected_results': {
                    'week1': 'Initial liver detoxification effect, improved digestion',
                    'week2': 'Reduced hormone-related inflammation, fewer cyclical breakouts',
                    'week4': 'Significant improvement in hormonal balance, clearer skin throughout cycle'
                }
            },
            {
                'name': 'Ashwagandha and Cinnamon Moon Milk',
                'ingredients': ['1/2 tsp Ashwagandha Powder', '1/4 tsp Cinnamon Powder', '1 cup Warm Milk (or Almond Milk)', '1 tsp Honey'],
                'preparation': 'Mix powders into warm milk, add honey. Drink before bedtime.',
                'frequency': 'Nightly',
                'benefits': 'Ashwagandha helps reduce stress hormones while cinnamon helps regulate insulin levels, both factors in hormonal acne.',
                'expected_results': {
                    'week1': 'Improved sleep quality, slight reduction in stress',
                    'week2': 'Balanced stress hormones, fewer stress-triggered breakouts',
                    'week4': 'Significant hormone regulation, reduced cyclical breakouts, improved skin quality'
                }
            },
            {
                'name': 'Triphala and Guggulu Tablets',
                'ingredients': ['Triphala tablet', 'Guggulu tablet'],
                'preparation': 'Take as directed by an Ayurvedic practitioner, typically with warm water before bed.',
                'frequency': 'Daily (as directed)',
                'benefits': 'Triphala detoxifies the digestive system while guggulu purifies blood and balances hormones.',
                'expected_results': {
                    'week1': 'Initial detoxification effect, improved digestion',
                    'week2': 'Reduced formation of new hormonal breakouts, less inflammation',
                    'week4': 'Significant improvement in hormonal balance, fewer cyclical breakouts'
                }
            },
            {
                'name': 'Saw Palmetto and Fenugreek Blend',
                'ingredients': ['1/2 tsp Saw Palmetto Powder', '1/2 tsp Fenugreek Powder', '1 cup Water', 'Honey to taste'],
                'preparation': 'Mix powders in hot water, steep for 10 minutes. Strain, add honey if desired.',
                'frequency': 'Daily',
                'benefits': 'Saw palmetto helps block DHT (a hormone that increases oil production) while fenugreek helps balance other hormones.',
                'expected_results': {
                    'week1': 'Initial reduction in oil production, slight hormone balancing',
                    'week2': 'Fewer new cyclical breakouts, decreased oil production',
                    'week4': 'Significant improvement in hormonal acne patterns, more balanced skin'
                }
            },
            {
                'name': 'Evening Primrose and Manjistha Capsules',
                'ingredients': ['Evening Primrose Oil capsule', 'Manjistha capsule'],
                'preparation': 'Take as directed by an Ayurvedic practitioner, typically with warm water after a meal.',
                'frequency': 'Daily (as directed)',
                'benefits': 'Evening primrose oil contains GLA that helps balance hormones while manjistha purifies blood.',
                'expected_results': {
                    'week1': 'Initial blood purification, slight hormone balancing',
                    'week2': 'Reduced inflammation of hormonal breakouts, improved skin texture',
                    'week4': 'Significant reduction in hormonal acne, more balanced oil production'
                }
            },
            {
                'name': 'Chaste Tree Berry and Shatavari Tincture',
                'ingredients': ['15 drops Chaste Tree Berry Tincture', '15 drops Shatavari Tincture', '1/4 cup Water'],
                'preparation': 'Mix tinctures in water and take first thing in the morning.',
                'frequency': 'Daily',
                'benefits': 'Chaste tree berry helps regulate progesterone and prolactin levels while shatavari balances estrogen.',
                'expected_results': {
                    'week1': 'Initial hormone stabilizing effect, slight improvement',
                    'week2': 'More balanced hormonal cycles, reduced premenstrual breakouts',
                    'week4': 'Significant improvement in hormonal balance, fewer cyclical breakouts'
                }
            },
            {
                'name': 'Neem and Tea Tree Spot Treatment',
                'ingredients': ['5 drops Neem Oil', '3 drops Tea Tree Oil', '1 tbsp Aloe Vera Gel'],
                'preparation': 'Mix oils with aloe vera gel. Apply directly to hormonal breakouts as a spot treatment.',
                'frequency': 'Twice daily',
                'benefits': 'Provides topical relief for hormonal breakouts with powerful antibacterial and anti-inflammatory properties.',
                'expected_results': {
                    'week1': 'Immediate reduction in redness and inflammation of active breakouts',
                    'week2': 'Faster healing of hormonal breakouts, reduced inflammation',
                    'week4': 'Significantly reduced healing time, less scarring from hormonal breakouts'
                }
            }
        ],
        'Adult Acne': [
            {
                'name': 'Manjistha and Neem Face Pack',
                'ingredients': ['1 tbsp Manjistha Powder', '1 tbsp Neem Powder', 'Rose Water (as needed)'],
                'preparation': 'Mix powders with rose water to form a paste. Apply to face, leave for 20 minutes, then rinse off.',
                'frequency': '2 times per week',
                'benefits': 'Manjistha is known for blood purification, while neem fights bacteria. Together they help clear adult acne while addressing aging concerns.',
                'expected_results': {
                    'week1': 'Initial purifying effect, slight reduction in inflammation',
                    'week2': 'Reduced acne inflammation, improved skin clarity',
                    'week4': 'Significant improvement in acne lesions, more even skin tone'
                }
            },
            {
                'name': 'Kumkumadi Tailam Application',
                'ingredients': ['Few drops of Kumkumadi Tailam (Ayurvedic oil)'],
                'preparation': 'Apply a few drops to cleansed face and gently massage. Leave overnight.',
                'frequency': 'Nightly',
                'benefits': 'Traditional Ayurvedic formulation that helps with both acne and anti-aging concerns like fine lines and hyperpigmentation.',
                'expected_results': {
                    'week1': 'Initial brightening effect, slight improvement in skin texture',
                    'week2': 'Reduced acne inflammation, fading of pigmentation marks',
                    'week4': 'Significant improvement in acne, reduction in fine lines, more radiant skin'
                }
            },
            {
                'name': 'Amla Juice',
                'ingredients': ['2 tbsp Fresh Amla Juice', '1 cup Water', 'Honey (optional)'],
                'preparation': 'Mix amla juice in water. Add honey to taste if desired. Drink on an empty stomach.',
                'frequency': 'Daily in the morning',
                'benefits': 'Amla is rich in vitamin C and antioxidants, helping to clear skin from within while addressing aging concerns.',
                'expected_results': {
                    'week1': 'Initial antioxidant boost, slight improvement in skin tone',
                    'week2': 'Brighter complexion, reduced inflammation of acne',
                    'week4': 'Significant improvement in skin clarity, reduced acne, improved elasticity'
                }
            },
            {
                'name': 'Triphala and Turmeric Internal Cleanse',
                'ingredients': ['1 tsp Triphala Powder', '1/4 tsp Turmeric Powder', '1 cup Warm Water', '1 tsp Honey'],
                'preparation': 'Mix powders in warm water, add honey. Drink before bedtime.',
                'frequency': 'Daily',
                'benefits': 'Triphala cleanses the digestive system while turmeric reduces inflammation, addressing adult acne from within.',
                'expected_results': {
                    'week1': 'Initial detoxification effect, improved digestion',
                    'week2': 'Reduced inflammation of acne, fewer new breakouts',
                    'week4': 'Significant improvement in skin clarity, more balanced complexion'
                }
            },
            {
                'name': 'Brahmi and Gotu Kola Anti-Aging Acne Mask',
                'ingredients': ['1 tbsp Brahmi Powder', '1 tbsp Gotu Kola Powder', '1 tsp Raw Honey', 'Rose Water (as needed)'],
                'preparation': 'Mix powders with honey and enough rose water to form a paste. Apply to face, leave for 20 minutes, then rinse off.',
                'frequency': '2 times per week',
                'benefits': 'Both herbs have powerful antioxidant properties that address aging while reducing acne inflammation.',
                'expected_results': {
                    'week1': 'Immediate skin softening, slight reduction in redness',
                    'week2': 'Improved skin texture, reduced acne inflammation',
                    'week4': 'Significant improvement in fine lines and acne, more radiant complexion'
                }
            },
            {
                'name': 'Guggulu and Neem Supplement',
                'ingredients': ['Guggulu supplement', 'Neem supplement'],
                'preparation': 'Take as directed by an Ayurvedic practitioner, typically with warm water after meals.',
                'frequency': 'Daily (as directed)',
                'benefits': 'Guggulu helps purify blood and reduce inflammation while neem provides antibacterial benefits for adult acne.',
                'expected_results': {
                    'week1': 'Initial blood purification effect, improved digestion',
                    'week2': 'Reduced formation of new acne, existing breakouts heal faster',
                    'week4': 'Significant improvement in adult acne, more balanced skin overall'
                }
            },
            {
                'name': 'Saffron and Raw Milk Face Pack',
                'ingredients': ['5-6 Saffron Strands', '2 tbsp Raw Milk', '1 tsp Sandalwood Powder'],
                'preparation': 'Soak saffron in milk for 20 minutes. Add sandalwood powder and mix. Apply to face, leave for 20 minutes, then rinse off.',
                'frequency': '2 times per week',
                'benefits': 'Saffron brightens skin and reduces hyperpigmentation while sandalwood soothes acne inflammation.',
                'expected_results': {
                    'week1': 'Initial brightening effect, slight improvement in acne redness',
                    'week2': 'Fading of acne marks, reduced inflammation of active breakouts',
                    'week4': 'Significant improvement in skin tone, texture, and clarity'
                }
            },
            {
                'name': 'Licorice and Rose Petal Toner',
                'ingredients': ['1 tbsp Licorice Root', '1 tbsp Dried Rose Petals', '1 cup Water', '1 tsp Vegetable Glycerin (optional)'],
                'preparation': 'Boil licorice and rose petals in water for 10 minutes. Strain, cool, and add glycerin if using. Apply with cotton pad after cleansing.',
                'frequency': 'Twice daily',
                'benefits': 'Licorice helps fade dark spots from acne while rose soothes inflammation and balances skin.',
                'expected_results': {
                    'week1': 'Immediate soothing effect, temporary pore tightening',
                    'week2': 'Gradual fading of acne marks, reduced redness',
                    'week4': 'Significant improvement in post-acne marks, more even skin tone'
                }
            },
            {
                'name': 'Aloe Vera and Basil Oil Night Treatment',
                'ingredients': ['2 tbsp Fresh Aloe Vera Gel', '3 drops Holy Basil (Tulsi) Oil', '2 drops Frankincense Essential Oil'],
                'preparation': 'Mix all ingredients. Apply a thin layer to cleansed face before bedtime.',
                'frequency': 'Nightly',
                'benefits': 'Aloe soothes acne inflammation while basil oil fights bacteria and frankincense addresses aging concerns.',
                'expected_results': {
                    'week1': 'Initial calming effect, reduced redness overnight',
                    'week2': 'Improved healing of acne, reduced formation of new breakouts',
                    'week4': 'Significant improvement in acne, reduction in fine lines, more radiant skin'
                }
            },
            {
                'name': 'Ashwagandha and Turmeric Golden Milk',
                'ingredients': ['1/2 tsp Ashwagandha Powder', '1/4 tsp Turmeric Powder', '1 cup Milk (or Almond Milk)', 'Pinch of Black Pepper', 'Honey to taste'],
                'preparation': 'Heat milk, add powders and pepper, simmer for 5 minutes. Add honey to taste.',
                'frequency': 'Daily (evening)',
                'benefits': 'Ashwagandha reduces stress hormones that trigger adult acne while turmeric reduces inflammation.',
                'expected_results': {
                    'week1': 'Improved sleep quality, slight reduction in inflammation',
                    'week2': 'Reduced stress-related breakouts, improved skin clarity',
                    'week4': 'Significant improvement in hormone balance, fewer acne breakouts, more radiant skin'
                }
            }
        ]
    }
    
    # Return remedies for the specified concern, or empty list if not found
    return all_remedies.get(acne_concern, [])