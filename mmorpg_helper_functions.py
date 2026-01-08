#!/usr/bin/env python3
"""
MMORPG Helper Functions for Advanced Medical Genome Viewer
Educational gaming-style DNA rating and immunology functions
"""

def get_mmorpg_rating_details(rating):
    """Get detailed MMORPG rating information"""
    rating_details = {
        "SSS+": {
            "description": "🌟 LEGENDARY - God-tier immune system",
            "color": "#FFD700",
            "special_abilities": ["Immune Overlord", "Viral Annihilator", "Bacterial Destroyer"],
            "rarity": "0.001% of population",
            "power_level": "9999",
            "class": "Immune God"
        },
        "SSS": {
            "description": "🔥 EPIC - Master immune system",
            "color": "#FF6B35",
            "special_abilities": ["Immune Master", "Viral Hunter", "Bacterial Slayer"],
            "rarity": "0.01% of population",
            "power_level": "8000",
            "class": "Immune Master"
        },
        "SS": {
            "description": "⚡ SUPERIOR - Elite immune system",
            "color": "#FF1744",
            "special_abilities": ["Immune Elite", "Viral Resistant", "Bacterial Fighter"],
            "rarity": "0.1% of population",
            "power_level": "6000",
            "class": "Immune Elite"
        },
        "S+": {
            "description": "🛡️ EXCELLENT - Advanced immune system",
            "color": "#D500F9",
            "special_abilities": ["Immune Advanced", "Viral Defense", "Bacterial Resistance"],
            "rarity": "1% of population",
            "power_level": "4000",
            "class": "Immune Advanced"
        },
        "S": {
            "description": "💪 GREAT - Strong immune system",
            "color": "#651FFF",
            "special_abilities": ["Immune Strong", "Viral Partial", "Bacterial Good"],
            "rarity": "5% of population",
            "power_level": "3000",
            "class": "Immune Strong"
        },
        "A+": {
            "description": "🌟 VERY GOOD - Enhanced immune system",
            "color": "#00E676",
            "special_abilities": ["Immune Enhanced", "Viral Basic", "Bacterial Normal"],
            "rarity": "15% of population",
            "power_level": "2000",
            "class": "Immune Enhanced"
        },
        "A": {
            "description": "✅ GOOD - Normal immune system",
            "color": "#00BFA5",
            "special_abilities": ["Immune Normal", "Viral Standard", "Bacterial Standard"],
            "rarity": "30% of population",
            "power_level": "1500",
            "class": "Immune Normal"
        },
        "B+": {
            "description": "📊 AVERAGE - Standard immune system",
            "color": "#FFC107",
            "special_abilities": ["Immune Standard", "Viral Weak", "Bacterial Below"],
            "rarity": "25% of population",
            "power_level": "1000",
            "class": "Immune Standard"
        },
        "B": {
            "description": "⚠️ BELOW AVERAGE - Weakened immune system",
            "color": "#FF9800",
            "special_abilities": ["Immune Weak", "Viral Poor", "Bacterial Weak"],
            "rarity": "15% of population",
            "power_level": "500",
            "class": "Immune Weak"
        },
        "C": {
            "description": "❌ POOR - Compromised immune system",
            "color": "#F44336",
            "special_abilities": ["Immune Compromised", "Viral Very Poor", "Bacterial Very Weak"],
            "rarity": "3% of population",
            "power_level": "100",
            "class": "Immune Compromised"
        }
    }
    
    details = rating_details.get(rating, rating_details["C"])
    return f"""
{details['description']}
🎮 Power Level: {details['power_level']}
👥 Character Class: {details['class']}
🎯 Rarity: {details['rarity']}
⚔️ Special Abilities: {', '.join(details['special_abilities'])}
"""

def calculate_level(score):
    """Calculate MMORPG level based on score"""
    if score >= 95:
        return "100"
    elif score >= 90:
        return "90"
    elif score >= 85:
        return "80"
    elif score >= 80:
        return "70"
    elif score >= 75:
        return "60"
    elif score >= 70:
        return "50"
    elif score >= 65:
        return "40"
    elif score >= 60:
        return "30"
    elif score >= 55:
        return "20"
    else:
        return "10"

def calculate_hp(score):
    """Calculate HP based on score"""
    return score * 10

def calculate_defense(score):
    """Calculate defense based on score"""
    return int(score * 0.8)

def calculate_attack(score):
    """Calculate attack based on score"""
    return int(score * 0.7)

def calculate_intelligence(score):
    """Calculate intelligence based on score"""
    return int(score * 0.9)

def calculate_agility(score):
    """Calculate agility based on score"""
    return int(score * 0.6)

def calculate_luck(score):
    """Calculate luck based on score"""
    return int(score * 0.5)

def get_special_abilities(rating):
    """Get special abilities based on rating"""
    abilities = {
        "SSS+": ["Immune Overlord", "Viral Annihilator", "Bacterial Destroyer", "Genetic Master"],
        "SSS": ["Immune Master", "Viral Hunter", "Bacterial Slayer", "Genetic Expert"],
        "SS": ["Immune Elite", "Viral Resistant", "Bacterial Fighter", "Genetic Warrior"],
        "S+": ["Immune Advanced", "Viral Defense", "Bacterial Resistance", "Genetic Defender"],
        "S": ["Immune Strong", "Viral Partial", "Bacterial Good", "Genetic Protector"],
        "A+": ["Immune Enhanced", "Viral Basic", "Bacterial Normal", "Genetic Guardian"],
        "A": ["Immune Normal", "Viral Standard", "Bacterial Standard", "Genetic Watcher"],
        "B+": ["Immune Standard", "Viral Weak", "Bacterial Below", "Genetic Novice"],
        "B": ["Immune Weak", "Viral Poor", "Bacterial Weak", "Genetic Trainee"],
        "C": ["Immune Compromised", "Viral Very Poor", "Bacterial Very Weak", "Genetic Beginner"]
    }
    return ', '.join(abilities.get(rating, abilities["C"]))

def get_character_class(rating):
    """Get character class based on rating"""
    classes = {
        "SSS+": "Immune God",
        "SSS": "Immune Master",
        "SS": "Immune Elite",
        "S+": "Immune Advanced",
        "S": "Immune Strong",
        "A+": "Immune Enhanced",
        "A": "Immune Normal",
        "B+": "Immune Standard",
        "B": "Immune Weak",
        "C": "Immune Compromised"
    }
    return classes.get(rating, "Immune Unknown")

def get_vulnerability_level(rating):
    """Get vulnerability level based on rating"""
    levels = {
        "SSS+": "Legendary - Nearly Invulnerable",
        "SSS": "Epic - Highly Resistant",
        "SS": "Superior - Strong Defense",
        "S+": "Excellent - Good Defense",
        "S": "Great - Moderate Defense",
        "A+": "Very Good - Normal Defense",
        "A": "Good - Standard Defense",
        "B+": "Average - Some Vulnerability",
        "B": "Below Average - High Vulnerability",
        "C": "Poor - Critical Vulnerability"
    }
    return levels.get(rating, "Unknown")

def calculate_defense_level(rating):
    """Calculate defense level based on rating"""
    levels = {
        "SSS+": 100,
        "SSS": 90,
        "SS": 80,
        "S+": 70,
        "S": 60,
        "A+": 50,
        "A": 40,
        "B+": 30,
        "B": 20,
        "C": 10
    }
    return levels.get(rating, 0)

def calculate_resistance(rating):
    """Calculate resistance based on rating"""
    levels = {
        "SSS+": 95,
        "SSS": 85,
        "SS": 75,
        "S+": 65,
        "S": 55,
        "A+": 45,
        "A": 35,
        "B+": 25,
        "B": 15,
        "C": 5
    }
    return levels.get(rating, 0)

def calculate_recovery_speed(rating):
    """Calculate recovery speed based on rating"""
    speeds = {
        "SSS+": "Instant",
        "SSS": "Very Fast",
        "SS": "Fast",
        "S+": "Quick",
        "S": "Normal",
        "A+": "Average",
        "A": "Slow",
        "B+": "Very Slow",
        "B": "Extremely Slow",
        "C": "Critical"
    }
    return speeds.get(rating, "Unknown")

def get_special_defense(rating):
    """Get special defense based on rating"""
    defenses = {
        "SSS+": "Divine Protection",
        "SSS": "Master Shield",
        "SS": "Elite Guard",
        "S+": "Advanced Barrier",
        "S": "Strong Wall",
        "A+": "Enhanced Shield",
        "A": "Normal Armor",
        "B+": "Basic Protection",
        "B": "Weak Defense",
        "C": "No Defense"
    }
    return defenses.get(rating, "Unknown")

def get_educational_recommendations(rating):
    """Get educational recommendations based on rating"""
    recommendations = {
        "SSS+": [
            "Your immune system is exceptionally strong!",
            "Continue healthy lifestyle practices",
            "Regular medical check-ups recommended",
            "Consider donating blood to help others"
        ],
        "SSS": [
            "Your immune system is very strong!",
            "Maintain healthy habits",
            "Regular exercise and nutrition",
            "Annual health screenings"
        ],
        "SS": [
            "Your immune system is strong!",
            "Focus on balanced nutrition",
            "Regular physical activity",
            "Adequate sleep and stress management"
        ],
        "S+": [
            "Your immune system is good!",
            "Eat a balanced diet",
            "Get regular exercise",
            "Maintain good hygiene"
        ],
        "S": [
            "Your immune system is normal",
            "Basic healthy lifestyle",
            "Regular check-ups",
            "Proper nutrition"
        ],
        "A+": [
            "Your immune system needs attention",
            "Improve nutrition",
            "Get more exercise",
            "Reduce stress"
        ],
        "A": [
            "Your immune system could be better",
            "Focus on health improvements",
            "Consult healthcare provider",
            "Lifestyle changes recommended"
        ],
        "B+": [
            "Your immune system is weakened",
            "Seek medical advice",
            "Significant lifestyle changes",
            "Consider supplements"
        ],
        "B": [
            "Your immune system is compromised",
            "Medical consultation required",
            "Comprehensive health plan",
            "Professional guidance needed"
        ],
        "C": [
            "Your immune system is severely compromised",
            "Immediate medical attention required",
            "Comprehensive treatment plan",
            "Specialist consultation essential"
        ]
    }
    return '\n'.join(recommendations.get(rating, recommendations["C"]))

def calculate_viral_resistance(score):
    """Calculate viral resistance based on score"""
    if score >= 90:
        return "Legendary"
    elif score >= 80:
        return "Epic"
    elif score >= 70:
        return "Superior"
    elif score >= 60:
        return "Excellent"
    elif score >= 50:
        return "Good"
    elif score >= 40:
        return "Average"
    elif score >= 30:
        return "Poor"
    else:
        return "Very Poor"

def calculate_bacterial_defense(score):
    """Calculate bacterial defense based on score"""
    if score >= 90:
        return "Master"
    elif score >= 80:
        return "Expert"
    elif score >= 70:
        return "Advanced"
    elif score >= 60:
        return "Proficient"
    elif score >= 50:
        return "Competent"
    elif score >= 40:
        return "Basic"
    elif score >= 30:
        return "Novice"
    else:
        return "Beginner"

def calculate_autoimmune_protection(score):
    """Calculate autoimmune protection based on score"""
    if score >= 90:
        return "Perfect Balance"
    elif score >= 80:
        return "Excellent Regulation"
    elif score >= 70:
        return "Good Control"
    elif score >= 60:
        return "Moderate Protection"
    elif score >= 50:
        return "Basic Protection"
    elif score >= 40:
        return "Minimal Protection"
    elif score >= 30:
        return "Poor Regulation"
    else:
        return "No Protection"

def get_dna_shield(rating):
    """Get DNA shield based on rating"""
    shields = {
        "SSS+": "Divine DNA Shield",
        "SSS": "Master DNA Shield",
        "SS": "Elite DNA Shield",
        "S+": "Advanced DNA Shield",
        "S": "Strong DNA Shield",
        "A+": "Enhanced DNA Shield",
        "A": "Normal DNA Shield",
        "B+": "Basic DNA Shield",
        "B": "Weak DNA Shield",
        "C": "Broken DNA Shield"
    }
    return shields.get(rating, "Unknown Shield")

def get_immune_armor(rating):
    """Get immune armor based on rating"""
    armors = {
        "SSS+": "Divine Immune Armor",
        "SSS": "Master Immune Armor",
        "SS": "Elite Immune Armor",
        "S+": "Advanced Immune Armor",
        "S": "Strong Immune Armor",
        "A+": "Enhanced Immune Armor",
        "A": "Normal Immune Armor",
        "B+": "Basic Immune Armor",
        "B": "Weak Immune Armor",
        "C": "Broken Immune Armor"
    }
    return armors.get(rating, "Unknown Armor")

def get_genetic_weapon(rating):
    """Get genetic weapon based on rating"""
    weapons = {
        "SSS+": "Divine Genetic Weapon",
        "SSS": "Master Genetic Weapon",
        "SS": "Elite Genetic Weapon",
        "S+": "Advanced Genetic Weapon",
        "S": "Strong Genetic Weapon",
        "A+": "Enhanced Genetic Weapon",
        "A": "Normal Genetic Weapon",
        "B+": "Basic Genetic Weapon",
        "B": "Weak Genetic Weapon",
        "C": "Broken Genetic Weapon"
    }
    return weapons.get(rating, "Unknown Weapon")

def get_available_quests(rating):
    """Get available quests based on rating"""
    quests = {
        "SSS+": [
            "Divine Quest: Defeat God-tier Virus",
            "Legendary Quest: Cure All Diseases",
            "Epic Quest: Achieve Immortality",
            "Master Quest: Perfect Health"
        ],
        "SSS": [
            "Epic Quest: Defeat Epic Virus",
            "Master Quest: Cure Rare Disease",
            "Advanced Quest: Achieve Perfect Health"
        ],
        "SS": [
            "Advanced Quest: Defeat Strong Virus",
            "Expert Quest: Cure Common Disease",
            "Master Quest: Achieve Excellent Health"
        ],
        "S+": [
            "Expert Quest: Defeat Moderate Virus",
            "Advanced Quest: Cure Mild Disease",
            "Expert Quest: Achieve Good Health"
        ],
        "S": [
            "Basic Quest: Defeat Weak Virus",
            "Intermediate Quest: Manage Symptoms",
            "Advanced Quest: Maintain Health"
        ],
        "A+": [
            "Beginner Quest: Learn About Immunity",
            "Basic Quest: Understand Symptoms",
            "Intermediate Quest: Basic Health"
        ],
        "A": [
            "Tutorial Quest: Basic Immunity",
            "Beginner Quest: Simple Health",
            "Tutorial Quest: Basic Knowledge"
        ],
        "B+": [
            "Training Quest: Immune Basics",
            "Tutorial Quest: Health Awareness",
            "Beginner Quest: Simple Knowledge"
        ],
        "B": [
            "Tutorial Quest: Immune Introduction",
            "Training Quest: Health Basics",
            "Tutorial Quest: Basic Awareness"
        ],
        "C": [
            "Tutorial Quest: Health Education",
            "Training Quest: Immune Education",
            "Tutorial Quest: Basic Education"
        ]
    }
    return '\n'.join(quests.get(rating, quests["C"]))

def analyze_virus_interactions(sequence_data):
    """Educational virus interaction analysis"""
    # Educational simulation of virus interactions
    interactions = {}
    
    # Simulate HIV interaction
    if len(sequence_data) > 1000:
        interactions["HIV"] = "Educational: Long sequence may contain integration sites"
    else:
        interactions["HIV"] = "Educational: Short sequence - low integration risk"
    
    # Simulate SARS-CoV-2 interaction
    gc_content = (sequence_data.upper().count('G') + sequence_data.upper().count('C')) / len(sequence_data) * 100 if sequence_data else 0
    if 40 <= gc_content <= 60:
        interactions["SARS-CoV-2"] = "Educational: Optimal GC content for spike protein binding simulation"
    else:
        interactions["SARS-CoV-2"] = "Educational: Non-optimal GC content - lower binding simulation"
    
    # Simulate Influenza interaction
    if 'ATG' in sequence_data.upper():
        interactions["Influenza"] = "Educational: Contains start codon - potential replication site"
    else:
        interactions["Influenza"] = "Educational: No start codon - limited replication simulation"
    
    # Simulate HPV interaction
    if 'CGA' in sequence_data.upper():
        interactions["HPV"] = "Educational: Contains CGA codon - potential integration site"
    else:
        interactions["HPV"] = "Educational: No CGA codon - lower integration risk"
    
    # Simulate Ebola interaction
    if len(sequence_data) > 500:
        interactions["Ebola"] = "Educational: Long sequence - potential for complex interactions"
    else:
        interactions["Ebola"] = "Educational: Short sequence - limited interaction simulation"
    
    return interactions

def analyze_viral_defense(sequence_data):
    """Educational viral defense analysis"""
    # Educational defense calculation
    defense_score = 0
    
    # Base score from sequence length
    if len(sequence_data) > 1000:
        defense_score += 30
    elif len(sequence_data) > 500:
        defense_score += 20
    elif len(sequence_data) > 100:
        defense_score += 10
    else:
        defense_score += 5
    
    # GC content bonus
    gc_content = (sequence_data.upper().count('G') + sequence_data.upper().count('C')) / len(sequence_data) * 100 if sequence_data else 0
    if 40 <= gc_content <= 60:
        defense_score += 30
    elif 30 <= gc_content < 40 or 60 < gc_content <= 70:
        defense_score += 20
    elif 20 <= gc_content < 30 or 70 < gc_content <= 80:
        defense_score += 10
    else:
        defense_score += 5
    
    # Base diversity bonus
    bases = set(sequence_data.upper())
    if len(bases) == 4:
        defense_score += 20
    elif len(bases) == 3:
        defense_score += 15
    elif len(bases) == 2:
        defense_score += 10
    else:
        defense_score += 5
    
    # Complexity bonus
    unique_subsequences = len(set([sequence_data[i:i+3] for i in range(len(sequence_data)-2)]))
    if unique_subsequences > len(sequence_data) * 0.8:
        defense_score += 20
    elif unique_subsequences > len(sequence_data) * 0.6:
        defense_score += 15
    elif unique_subsequences > len(sequence_data) * 0.4:
        defense_score += 10
    else:
        defense_score += 5
    
    # Educational defense analysis
    defenses = {
        "HIV": f"Defense Score: {min(defense_score, 95)}/100",
        "SARS-CoV-2": f"Defense Score: {min(defense_score + 5, 95)}/100",
        "Influenza": f"Defense Score: {min(defense_score + 10, 95)}/100",
        "HPV": f"Defense Score: {min(defense_score - 5, 95)}/100",
        "Ebola": f"Defense Score: {min(defense_score - 10, 95)}/100"
    }
    
    mechanisms = [
        "Educational: Adaptive immune response simulation",
        "Educational: Innate immune response simulation",
        "Educational: Memory cell formation simulation",
        "Educational: Antibody production simulation"
    ]
    
    viral_resistance = "Strong" if defense_score >= 70 else "Moderate" if defense_score >= 50 else "Weak"
    immune_response = "Excellent" if defense_score >= 80 else "Good" if defense_score >= 60 else "Fair"
    recovery_speed = "Fast" if defense_score >= 70 else "Normal" if defense_score >= 50 else "Slow"
    special_defense = "Advanced" if defense_score >= 80 else "Basic" if defense_score >= 60 else "Minimal"
    
    recommendations = [
        "Educational: Maintain healthy lifestyle",
        "Educational: Regular exercise and nutrition",
        "Educational: Adequate sleep and stress management",
        "Educational: Regular medical check-ups"
    ]
    
    return {
        "defense_score": defense_score,
        "defenses": defenses,
        "mechanisms": mechanisms,
        "viral_resistance": viral_resistance,
        "immune_response": immune_response,
        "recovery_speed": recovery_speed,
        "special_defense": special_defense,
        "recommendations": recommendations
    }

if __name__ == "__main__":
    print("🎮 MMORPG Helper Functions - Educational DNA Rating System")
    print("=" * 60)
    
    # Test rating details
    print("\n⚔️ Rating Details Test:")
    print(get_mmorpg_rating_details("SSS+"))
    
    # Test level calculation
    print("\n📊 Level Calculation Test:")
    print(f"Score 95 -> Level {calculate_level(95)}")
    print(f"Score 85 -> Level {calculate_level(85)}")
    print(f"Score 75 -> Level {calculate_level(75)}")
    
    # Test virus interaction analysis
    print("\n🦠 Virus Interaction Test:")
    test_sequence = "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG"
    interactions = analyze_virus_interactions(test_sequence)
    for virus, interaction in interactions.items():
        print(f"{virus}: {interaction}")
    
    print("\n" + "="*60)
    print("✅ MMORPG helper functions loaded for educational use!")
    print("🎭 FOR FUN & LEARNING - NOT FOR REAL MEDICAL USE!")
