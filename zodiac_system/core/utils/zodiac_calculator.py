from datetime import datetime

def get_zodiac_sign(month, day):
    """
    Calculate zodiac sign based on month and day
    """
    zodiac_dates = [
        (1, 20, "Capricorn"), (2, 18, "Aquarius"), (3, 20, "Pisces"),
        (4, 19, "Aries"), (5, 20, "Taurus"), (6, 20, "Gemini"),
        (7, 22, "Cancer"), (8, 22, "Leo"), (9, 22, "Virgo"),
        (10, 22, "Libra"), (11, 21, "Scorpio"), (12, 21, "Sagittarius")
    ]
    
    for i, (m, d, sign) in enumerate(zodiac_dates):
        if (month == m and day <= d) or (month == (m % 12) + 1 and day > d):
            return sign
    
    return "Capricorn"  # Default fallback

def get_zodiac_info(sign):
    """
    Get zodiac sign information and characteristics
    """
    zodiac_data = {
        "Aries": {
            "element": "Fire",
            "quality": "Cardinal",
            "ruling_planet": "Mars",
            "symbol": "♈",
            "dates": "March 21 - April 19",
            "traits": ["Bold", "Adventurous", "Energetic", "Confident", "Impulsive"],
            "description": "Aries are natural-born leaders with a pioneering spirit and boundless energy."
        },
        "Taurus": {
            "element": "Earth",
            "quality": "Fixed",
            "ruling_planet": "Venus",
            "symbol": "♉",
            "dates": "April 20 - May 20",
            "traits": ["Reliable", "Patient", "Practical", "Devoted", "Stubborn"],
            "description": "Taurus individuals are known for their stability, determination, and appreciation for life's pleasures."
        },
        "Gemini": {
            "element": "Air",
            "quality": "Mutable",
            "ruling_planet": "Mercury",
            "symbol": "♊",
            "dates": "May 21 - June 20",
            "traits": ["Versatile", "Expressive", "Curious", "Adaptable", "Nervous"],
            "description": "Geminis are quick-witted, curious, and excellent communicators with a dual nature."
        },
        "Cancer": {
            "element": "Water",
            "quality": "Cardinal",
            "ruling_planet": "Moon",
            "symbol": "♋",
            "dates": "June 21 - July 22",
            "traits": ["Intuitive", "Sentimental", "Compassionate", "Protective", "Moody"],
            "description": "Cancer individuals are deeply emotional, intuitive, and fiercely protective of their loved ones."
        },
        "Leo": {
            "element": "Fire",
            "quality": "Fixed",
            "ruling_planet": "Sun",
            "symbol": "♌",
            "dates": "July 23 - August 22",
            "traits": ["Creative", "Passionate", "Generous", "Warm-hearted", "Arrogant"],
            "description": "Leos are natural performers with big hearts and a desire to be the center of attention."
        },
        "Virgo": {
            "element": "Earth",
            "quality": "Mutable",
            "ruling_planet": "Mercury",
            "symbol": "♍",
            "dates": "August 23 - September 22",
            "traits": ["Loyal", "Analytical", "Hardworking", "Practical", "Overly critical"],
            "description": "Virgos are perfectionists with a keen eye for detail and a strong sense of duty."
        },
        "Libra": {
            "element": "Air",
            "quality": "Cardinal",
            "ruling_planet": "Venus",
            "symbol": "♎",
            "dates": "September 23 - October 22",
            "traits": ["Cooperative", "Diplomatic", "Gracious", "Fair-minded", "Indecisive"],
            "description": "Libras seek balance and harmony in all aspects of life, valuing justice and beauty."
        },
        "Scorpio": {
            "element": "Water",
            "quality": "Fixed",
            "ruling_planet": "Pluto",
            "symbol": "♏",
            "dates": "October 23 - November 21",
            "traits": ["Brave", "Passionate", "Stubborn", "True", "Distrusting"],
            "description": "Scorpios are intense, mysterious, and possess incredible emotional depth and resilience."
        },
        "Sagittarius": {
            "element": "Fire",
            "quality": "Mutable",
            "ruling_planet": "Jupiter",
            "symbol": "♐",
            "dates": "November 22 - December 21",
            "traits": ["Generous", "Idealistic", "Great sense of humor", "Adventurous", "Impatient"],
            "description": "Sagittarians are free-spirited adventurers with a love for travel and philosophical discussions."
        },
        "Capricorn": {
            "element": "Earth",
            "quality": "Cardinal",
            "ruling_planet": "Saturn",
            "symbol": "♑",
            "dates": "December 22 - January 19",
            "traits": ["Responsible", "Disciplined", "Self-control", "Good managers", "Pessimistic"],
            "description": "Capricorns are ambitious, practical, and have a strong sense of responsibility and tradition."
        },
        "Aquarius": {
            "element": "Air",
            "quality": "Fixed",
            "ruling_planet": "Uranus",
            "symbol": "♒",
            "dates": "January 20 - February 18",
            "traits": ["Progressive", "Independent", "Humanitarian", "Inventive", "Unpredictable"],
            "description": "Aquarians are forward-thinking individuals who value freedom and humanitarian causes."
        },
        "Pisces": {
            "element": "Water",
            "quality": "Mutable",
            "ruling_planet": "Neptune",
            "symbol": "♓",
            "dates": "February 19 - March 20",
            "traits": ["Compassionate", "Artistic", "Intuitive", "Gentle", "Escapist"],
            "description": "Pisces are deeply intuitive, compassionate, and often have a strong connection to the arts and spirituality."
        }
    }
    
    return zodiac_data.get(sign, zodiac_data["Aries"])

def get_zodiac_compatibility(sign1, sign2):
    """
    Get compatibility between two zodiac signs
    """
    compatibility_matrix = {
        "Aries": ["Leo", "Sagittarius", "Gemini", "Aquarius"],
        "Taurus": ["Virgo", "Capricorn", "Cancer", "Pisces"],
        "Gemini": ["Libra", "Aquarius", "Aries", "Leo"],
        "Cancer": ["Scorpio", "Pisces", "Taurus", "Virgo"],
        "Leo": ["Aries", "Sagittarius", "Gemini", "Libra"],
        "Virgo": ["Taurus", "Capricorn", "Cancer", "Scorpio"],
        "Libra": ["Gemini", "Aquarius", "Leo", "Sagittarius"],
        "Scorpio": ["Cancer", "Pisces", "Virgo", "Capricorn"],
        "Sagittarius": ["Aries", "Leo", "Libra", "Aquarius"],
        "Capricorn": ["Taurus", "Virgo", "Scorpio", "Pisces"],
        "Aquarius": ["Gemini", "Libra", "Aries", "Sagittarius"],
        "Pisces": ["Cancer", "Scorpio", "Taurus", "Capricorn"]
    }
    
    compatible_signs = compatibility_matrix.get(sign1, [])
    return sign2 in compatible_signs
