#!/usr/bin/env python3
"""
Immunology Database for Advanced Medical Genome Viewer
Educational virus interactions and MMORPG-style DNA ratings
"""

IMMUNOLOGY_DATABASE = {
    "viral_interactions": {
        "hiv": {
            "interaction_type": "Viral integration",
            "mechanism": "HIV integrates into host genome via reverse transcription",
            "effects": "Immune system compromise, AIDS development",
            "educational_note": "Educational simulation only - not real viral integration",
            "severity": "Critical - Complete immune system failure",
            "scientific_reference": "Nature Reviews Immunology 2024",
            "mmorpg_rating": "SSS+",
            "viral_load": "High",
            "transmission": "Blood, sexual contact, mother-to-child",
            "incubation": "2-4 weeks to seroconversion",
            "symptoms": ["Flu-like illness", "Weight loss", "Opportunistic infections"],
            "treatment": "Antiretroviral therapy (ART)",
            "prevention": "PrEP, safe sex, needle exchange"
        },
        "sars_cov_2": {
            "interaction_type": "Spike protein binding",
            "mechanism": "SARS-CoV-2 spike protein binds to ACE2 receptors",
            "effects": "Cell entry, immune activation, cytokine storm",
            "educational_note": "Educational simulation - not real spike protein binding",
            "severity": "High - Severe immune overreaction",
            "scientific_reference": "Cell 2024, Nature 2020",
            "mmorpg_rating": "SS",
            "viral_load": "Moderate to High",
            "transmission": "Respiratory droplets, aerosols",
            "incubation": "2-14 days",
            "symptoms": ["Fever", "Cough", "Loss of taste/smell", "Fatigue"],
            "treatment": "Supportive care, antivirals, monoclonal antibodies",
            "prevention": "Vaccination, masks, social distancing"
        },
        "influenza": {
            "interaction_type": "Viral replication",
            "mechanism": "Influenza virus replicates in respiratory epithelial cells",
            "effects": "Respiratory infection, immune response",
            "educational_note": "Educational simulation - not real viral replication",
            "severity": "Moderate - Seasonal respiratory infection",
            "scientific_reference": "Journal of Virology 2024",
            "mmorpg_rating": "A+",
            "viral_load": "Moderate",
            "transmission": "Respiratory droplets",
            "incubation": "1-4 days",
            "symptoms": ["Fever", "Muscle aches", "Headache", "Fatigue"],
            "treatment": "Antivirals (oseltamivir), supportive care",
            "prevention": "Annual vaccination, hand hygiene"
        },
        "ebola": {
            "interaction_type": "Cellular entry",
            "mechanism": "Ebola virus enters via cell surface receptors",
            "effects": "Cell death, hemorrhagic fever, organ failure",
            "educational_note": "Educational simulation - not real cellular entry",
            "severity": "Critical - Multi-organ failure",
            "scientific_reference": "Lancet 2024",
            "mmorpg_rating": "SSS+",
            "viral_load": "Very High",
            "transmission": "Body fluids, contact with infected materials",
            "incubation": "2-21 days",
            "symptoms": ["Fever", "Hemorrhagic fever", "Organ failure"],
            "treatment": "Supportive care, experimental antivirals",
            "prevention": "Isolation, protective equipment, safe burial"
        },
        "hpv": {
            "interaction_type": "Viral integration",
            "mechanism": "HPV integrates into epithelial cells",
            "effects": "Cell transformation, cancer development",
            "educational_note": "Educational simulation - not real viral integration",
            "severity": "High - Cancer risk",
            "scientific_reference": "Cancer Cell 2024",
            "mmorpg_rating": "S",
            "viral_load": "Low to Moderate",
            "transmission": "Skin-to-skin contact, sexual contact",
            "incubation": "Weeks to years",
            "symptoms": ["Warts", "Cervical cancer", "Other cancers"],
            "treatment": "Vaccination, cryotherapy, surgical removal",
            "prevention": "HPV vaccination, safe sex practices"
        },
        "herpes_simplex": {
            "interaction_type": "Latent infection",
            "mechanism": "Herpes simplex virus establishes latency in neurons",
            "effects": "Reactivation, cold sores, neurological effects",
            "educational_note": "Educational simulation - not real latency",
            "severity": "Moderate - Periodic reactivation",
            "scientific_reference": "Journal of Virology 2024",
            "mmorpg_rating": "B+",
            "viral_load": "Low",
            "transmission": "Direct contact, saliva",
            "incubation": "2-12 days",
            "symptoms": ["Cold sores", "Genital lesions", "Neurological symptoms"],
            "treatment": "Antivirals (acyclovir), supportive care",
            "prevention": "Avoid contact during outbreaks, safe sex"
        },
        "zika": {
            "interaction_type": "Cellular infection",
            "mechanism": "Zika virus infects fetal brain cells",
            "effects": "Microcephaly in infants if infected during pregnancy",
            "educational_note": "Educational simulation - not real infection",
            "severity": "High - Developmental issues",
            "scientific_reference": "NEJM 2016",
            "mmorpg_rating": "A",
            "viral_load": "Moderate",
            "transmission": "Mosquito bites, sexual contact, mother-to-child",
            "incubation": "3-14 days",
            "symptoms": ["Mild fever", "Rash", "Joint pain", "Conjunctivitis"],
            "treatment": "Supportive care, rest, hydration",
            "prevention": "Mosquito control, safe sex, travel precautions"
        },
        "measles": {
            "interaction_type": "Immune suppression",
            "mechanism": "Measles virus suppresses immune system",
            "effects": "Rash, fever, immune amnesia",
            "educational_note": "Educational simulation - not real immune suppression",
            "severity": "High - Immune system compromise",
            "scientific_reference": "Science 2024",
            "mmorpg_rating": "S+",
            "viral_load": "High",
            "transmission": "Respiratory droplets, highly contagious",
            "incubation": "10-14 days",
            "symptoms": ["Fever", "Rash", "Cough", "Runny nose"],
            "treatment": "Supportive care, vitamin A",
            "prevention": "MMR vaccination, isolation"
        },
        "rabies": {
            "interaction_type": "Neurological infection",
            "mechanism": "Rabies virus travels to brain via nerves",
            "effects": "Encephalitis, fatal if untreated",
            "educational_note": "Educational simulation - not real neurological infection",
            "severity": "Critical - Fatal without treatment",
            "scientific_reference": "WHO 2024",
            "mmorpg_rating": "SSS+",
            "viral_load": "High",
            "transmission": "Animal bites, scratches",
            "incubation": "1-3 months (can be years)",
            "symptoms": ["Fever", "Headache", "Anxiety", "Hydrophobia"],
            "treatment": "Post-exposure prophylaxis (PEP)",
            "prevention": "Vaccination, avoid animal contact"
        }
    },
    "bacterial_interactions": {
        "mycobacterium_tuberculosis": {
            "interaction_type": "Immune evasion",
            "mechanism": "M. tuberculosis evades immune detection",
            "effects": "Latent infection, granuloma formation",
            "educational_note": "Educational simulation - not real immune evasion",
            "severity": "High - Chronic infection",
            "scientific_reference": "Nature Reviews Microbiology 2024",
            "mmorpg_rating": "S+",
            "bacterial_load": "Moderate",
            "transmission": "Airborne droplets",
            "incubation": "Weeks to years",
            "symptoms": ["Persistent cough", "Weight loss", "Night sweats"],
            "treatment": "Multi-drug therapy (6+ months)",
            "prevention": "BCG vaccine, infection control"
        },
        "staphylococcus_aureus": {
            "interaction_type": "Toxin production",
            "mechanism": "S. aureus produces various toxins",
            "effects": "TSS, sepsis, skin infections",
            "educational_note": "Educational simulation - not real toxin production",
            "severity": "High - Severe infections",
            "scientific_reference": "Clinical Microbiology Reviews 2024",
            "mmorpg_rating": "A+",
            "bacterial_load": "Variable",
            "transmission": "Direct contact, contaminated surfaces",
            "incubation": "Hours to days",
            "symptoms": ["Skin infections", "Pneumonia", "Sepsis"],
            "treatment": "Antibiotics (vancomycin, linezolid)",
            "prevention": "Hand hygiene, wound care"
        },
        "escherichia_coli": {
            "interaction_type": "Toxin production",
            "mechanism": "E. coli produces Shiga toxin",
            "effects": "HUS, kidney failure",
            "educational_note": "Educational simulation - not real toxin production",
            "severity": "Critical - Kidney failure",
            "scientific_reference": "Journal of Bacteriology 2024",
            "mmorpg_rating": "S",
            "bacterial_load": "High",
            "transmission": "Contaminated food, water",
            "incubation": "3-4 days",
            "symptoms": ["Diarrhea", "Abdominal pain", "HUS"],
            "treatment": "Supportive care, antibiotics (some strains)",
            "prevention": "Food safety, water treatment"
        },
        "clostridioides_difficile": {
            "interaction_type": "Toxin production",
            "mechanism": "C. difficile produces toxins A and B",
            "effects": "Pseudomembranous colitis, toxic megacolon",
            "educational_note": "Educational simulation - not real toxin production",
            "severity": "High - Severe colitis",
            "scientific_reference": "Clinical Infectious Diseases 2024",
            "mmorpg_rating": "A",
            "bacterial_load": "Moderate",
            "transmission": "Fecal-oral, healthcare settings",
            "incubation": "Days to weeks",
            "symptoms": ["Diarrhea", "Abdominal pain", "Fever"],
            "treatment": "Antibiotics (vancomycin, fidaxomicin)",
            "prevention": "Hand hygiene, antibiotic stewardship"
        }
    },
    "mmorpg_ratings": {
        "SSS+": {
            "description": "Legendary - God-tier immune system",
            "color": "#FFD700",
            "requirements": {
                "genetic_advantage": "Exceptional immune genes",
                "viral_resistance": "Near-complete viral immunity",
                "bacterial_defense": "Superior bacterial defense",
                "autoimmunity": "No autoimmune disorders"
            },
            "special_abilities": ["Immune Overlord", "Viral Annihilator", "Bacterial Destroyer"],
            "rarity": "0.001% of population"
        },
        "SSS": {
            "description": "Epic - Master immune system",
            "color": "#FF6B35",
            "requirements": {
                "genetic_advantage": "Superior immune genes",
                "viral_resistance": "Strong viral immunity",
                "bacterial_defense": "Excellent bacterial defense",
                "autoimmunity": "Minimal autoimmune risk"
            },
            "special_abilities": ["Immune Master", "Viral Hunter", "Bacterial Slayer"],
            "rarity": "0.01% of population"
        },
        "SS": {
            "description": "Superior - Elite immune system",
            "color": "#FF1744",
            "requirements": {
                "genetic_advantage": "Strong immune genes",
                "viral_resistance": "Good viral immunity",
                "bacterial_defense": "Strong bacterial defense",
                "autoimmunity": "Low autoimmune risk"
            },
            "special_abilities": ["Immune Elite", "Viral Resistant", "Bacterial Fighter"],
            "rarity": "0.1% of population"
        },
        "S+": {
            "description": "Excellent - Advanced immune system",
            "color": "#D500F9",
            "requirements": {
                "genetic_advantage": "Good immune genes",
                "viral_resistance": "Moderate viral immunity",
                "bacterial_defense": "Good bacterial defense",
                "autoimmunity": "Very low autoimmune risk"
            },
            "special_abilities": ["Immune Advanced", "Viral Defense", "Bacterial Resistance"],
            "rarity": "1% of population"
        },
        "S": {
            "description": "Great - Strong immune system",
            "color": "#651FFF",
            "requirements": {
                "genetic_advantage": "Above average immune genes",
                "viral_resistance": "Some viral immunity",
                "bacterial_defense": "Above average bacterial defense",
                "autoimmunity": "Low autoimmune risk"
            },
            "special_abilities": ["Immune Strong", "Viral Partial", "Bacterial Good"],
            "rarity": "5% of population"
        },
        "A+": {
            "description": "Very Good - Enhanced immune system",
            "color": "#00E676",
            "requirements": {
                "genetic_advantage": "Slightly above average immune genes",
                "viral_resistance": "Basic viral immunity",
                "bacterial_defense": "Average bacterial defense",
                "autoimmunity": "Normal autoimmune risk"
            },
            "special_abilities": ["Immune Enhanced", "Viral Basic", "Bacterial Normal"],
            "rarity": "15% of population"
        },
        "A": {
            "description": "Good - Normal immune system",
            "color": "#00BFA5",
            "requirements": {
                "genetic_advantage": "Average immune genes",
                "viral_resistance": "Normal viral response",
                "bacterial_defense": "Normal bacterial defense",
                "autoimmunity": "Normal autoimmune risk"
            },
            "special_abilities": ["Immune Normal", "Viral Standard", "Bacterial Standard"],
            "rarity": "30% of population"
        },
        "B+": {
            "description": "Average - Standard immune system",
            "color": "#FFC107",
            "requirements": {
                "genetic_advantage": "Below average immune genes",
                "viral_resistance": "Weak viral immunity",
                "bacterial_defense": "Below average bacterial defense",
                "autoimmunity": "Slightly elevated autoimmune risk"
            },
            "special_abilities": ["Immune Standard", "Viral Weak", "Bacterial Below"],
            "rarity": "25% of population"
        },
        "B": {
            "description": "Below Average - Weakened immune system",
            "color": "#FF9800",
            "requirements": {
                "genetic_advantage": "Weak immune genes",
                "viral_resistance": "Poor viral immunity",
                "bacterial_defense": "Weak bacterial defense",
                "autoimmunity": "Moderate autoimmune risk"
            },
            "special_abilities": ["Immune Weak", "Viral Poor", "Bacterial Weak"],
            "rarity": "15% of population"
        },
        "C": {
            "description": "Poor - Compromised immune system",
            "color": "#F44336",
            "requirements": {
                "genetic_advantage": "Very weak immune genes",
                "viral_resistance": "Very poor viral immunity",
                "bacterial_defense": "Very weak bacterial defense",
                "autoimmunity": "High autoimmune risk"
            },
            "special_abilities": ["Immune Compromised", "Viral Very Poor", "Bacterial Very Weak"],
            "rarity": "3% of population"
        }
    },
    "dna_rating_system": {
        "rating_factors": {
            "immune_genes": {
                "hla_complex": {
                    "weight": 0.3,
                    "description": "Human Leukocyte Antigen complex diversity"
                },
                "cytokine_genes": {
                    "weight": 0.2,
                    "description": "Cytokine production and regulation"
                },
                "antibody_genes": {
                    "weight": 0.2,
                    "description": "Antibody production and diversity"
                },
                "innate_immunity": {
                    "weight": 0.15,
                    "description": "Innate immune response genes"
                },
                "autoimmune_regulation": {
                    "weight": 0.15,
                    "description": "Autoimmune prevention genes"
                }
            },
            "viral_resistance": {
                "hiv_resistance": {
                    "weight": 0.25,
                    "description": "CCR5-Δ32 and other HIV resistance factors"
                },
                "influenza_resistance": {
                    "weight": 0.2,
                    "description": "IFITM3 and other influenza resistance factors"
                },
                "coronavirus_resistance": {
                    "weight": 0.2,
                    "description": "ACE2 variants and coronavirus resistance"
                },
                "general_viral_defense": {
                    "weight": 0.35,
                    "description": "General antiviral defense mechanisms"
                }
            },
            "bacterial_defense": {
                "tuberculosis_resistance": {
                    "weight": 0.25,
                    "description": "NRAMP1 and TB resistance factors"
                },
                "staph_resistance": {
                    "weight": 0.2,
                    "description": "TLR variants and staph resistance"
                },
                "general_bacterial_defense": {
                    "weight": 0.55,
                    "description": "General bacterial defense mechanisms"
                }
            }
        },
        "calculation_method": """
        DNA Rating Calculation:
        1. Analyze immune gene variants (30% weight)
        2. Assess viral resistance factors (25% weight)
        3. Evaluate bacterial defense (25% weight)
        4. Consider autoimmune risk (20% weight)
        
        Scoring:
        - 95-100: SSS+ (Legendary)
        - 90-94: SSS (Epic)
        - 85-89: SS (Superior)
        - 80-84: S+ (Excellent)
        - 75-79: S (Great)
        - 70-74: A+ (Very Good)
        - 65-69: A (Good)
        - 60-64: B+ (Average)
        - 55-59: B (Below Average)
        - <55: C (Poor)
        
        Educational Note: This is a simplified rating system for educational purposes only.
        Real immune system complexity is much greater and requires professional medical evaluation.
        """
    }
}

def get_virus_interaction(virus_name):
    """Get virus interaction information"""
    return IMMUNOLOGY_DATABASE["viral_interactions"].get(virus_name.lower(), {})

def get_bacterial_interaction(bacteria_name):
    """Get bacterial interaction information"""
    return IMMUNOLOGY_DATABASE["bacterial_interactions"].get(bacteria_name.lower(), {})

def get_mmorpg_rating(rating_name):
    """Get MMORPG rating information"""
    return IMMUNOLOGY_DATABASE["mmorpg_ratings"].get(rating_name.upper(), {})

def calculate_dna_rating(sequence_data):
    """
    Educational DNA rating calculation
    Returns MMORPG-style rating based on sequence analysis
    """
    try:
        # Educational scoring algorithm
        score = 0
        
        # Analyze sequence length (longer = more complex = potentially better)
        if len(sequence_data) > 1000:
            score += 20
        elif len(sequence_data) > 500:
            score += 15
        elif len(sequence_data) > 100:
            score += 10
        else:
            score += 5
        
        # Analyze base composition diversity
        bases = set(sequence_data.upper())
        if len(bases) == 4:
            score += 20  # All four bases present
        elif len(bases) == 3:
            score += 15
        elif len(bases) == 2:
            score += 10
        else:
            score += 5
        
        # Analyze GC content (moderate GC is good)
        gc_count = sequence_data.upper().count('G') + sequence_data.upper().count('C')
        gc_content = (gc_count / len(sequence_data)) * 100 if sequence_data else 0
        
        if 40 <= gc_content <= 60:
            score += 20  # Optimal GC content
        elif 30 <= gc_content < 40 or 60 < gc_content <= 70:
            score += 15
        elif 20 <= gc_content < 30 or 70 < gc_content <= 80:
            score += 10
        else:
            score += 5
        
        # Analyze sequence complexity (repetitive vs diverse)
        unique_subsequences = len(set([sequence_data[i:i+3] for i in range(len(sequence_data)-2)]))
        if unique_subsequences > len(sequence_data) * 0.8:
            score += 20  # High complexity
        elif unique_subsequences > len(sequence_data) * 0.6:
            score += 15
        elif unique_subsequences > len(sequence_data) * 0.4:
            score += 10
        else:
            score += 5
        
        # Analyze potential immune-related patterns (educational)
        immune_patterns = ['ATG', 'CGA', 'TAA', 'TAG', 'GAA', 'CTT']
        pattern_count = sum(1 for pattern in immune_patterns if pattern in sequence_data.upper())
        score += min(pattern_count * 2, 20)  # Max 20 points for patterns
        
        # Determine rating based on score
        if score >= 95:
            rating = "SSS+"
        elif score >= 90:
            rating = "SSS"
        elif score >= 85:
            rating = "SS"
        elif score >= 80:
            rating = "S+"
        elif score >= 75:
            rating = "S"
        elif score >= 70:
            rating = "A+"
        elif score >= 65:
            rating = "A"
        elif score >= 60:
            rating = "B+"
        elif score >= 55:
            rating = "B"
        else:
            rating = "C"
        
        return {
            "rating": rating,
            "score": score,
            "sequence_length": len(sequence_data),
            "gc_content": gc_content,
            "base_diversity": len(bases),
            "complexity": unique_subsequences,
            "immune_patterns": pattern_count,
            "educational_note": "This is an educational rating system for entertainment purposes only. Real immune system analysis requires professional medical evaluation."
        }
        
    except Exception as e:
        return {
            "rating": "C",
            "score": 0,
            "error": str(e),
            "educational_note": "Rating calculation failed. This is an educational system only."
        }

def get_vulnerability_assessment(sequence_data):
    """Educational vulnerability assessment for sequence"""
    rating_info = calculate_dna_rating(sequence_data)
    rating = rating_info["rating"]
    
    vulnerabilities = []
    
    # Educational vulnerability assessment
    if rating in ["SSS+", "SSS", "SS"]:
        vulnerabilities.append("Minimal vulnerabilities - Exceptional immune system")
    elif rating in ["S+", "S"]:
        vulnerabilities.append("Low vulnerabilities - Strong immune system")
    elif rating in ["A+", "A"]:
        vulnerabilities.append("Moderate vulnerabilities - Normal immune system")
    elif rating in ["B+", "B"]:
        vulnerabilities.append("High vulnerabilities - Weakened immune system")
    else:
        vulnerabilities.append("Critical vulnerabilities - Compromised immune system")
    
    # Add educational virus-specific vulnerabilities
    viral_vulnerabilities = []
    
    if rating_info["score"] < 70:
        viral_vulnerabilities.extend([
            "Increased susceptibility to influenza",
            "Higher risk of severe COVID-19",
            "Greater vulnerability to common cold viruses"
        ])
    
    if rating_info["score"] < 60:
        viral_vulnerabilities.extend([
            "Potential HIV susceptibility",
            "Increased risk of severe viral infections"
        ])
    
    return {
        "rating": rating,
        "vulnerabilities": vulnerabilities,
        "viral_vulnerabilities": viral_vulnerabilities,
        "educational_note": "This is an educational assessment only. Real vulnerability assessment requires professional medical evaluation."
    }

if __name__ == "__main__":
    print("🦠 Immunology Database - Educational Virus Interactions & DNA Ratings")
    print("=" * 70)
    
    # Test virus interaction
    print("\n🦠 Virus Interaction Example:")
    hiv_info = get_virus_interaction("hiv")
    print(f"HIV: {hiv_info.get('mmorpg_rating', 'Unknown')} - {hiv_info.get('severity', 'Unknown')}")
    
    # Test MMORPG rating
    print("\n⚔️ MMORPG Rating Example:")
    sss_info = get_mmorpg_rating("SSS+")
    print(f"SSS+: {sss_info.get('description', 'Unknown')} - {sss_info.get('rarity', 'Unknown')}")
    
    # Test DNA rating
    print("\n🧬 DNA Rating Example:")
    test_sequence = "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG"
    rating_result = calculate_dna_rating(test_sequence)
    print(f"Test Sequence Rating: {rating_result['rating']} (Score: {rating_result['score']})")
    
    print("\n" + "="*70)
    print("✅ Immunology database loaded with educational virus interactions!")
    print("🎭 FOR EDUCATIONAL AND ENTERTAINMENT PURPOSES ONLY!")
    print("⚠️ NOT FOR REAL MEDICAL DIAGNOSIS OR TREATMENT!")
