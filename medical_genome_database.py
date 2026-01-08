#!/usr/bin/env python3
"""
Comprehensive Medical Genome Database
WHO Priority Pathogens 2024 + Detailed Medical Information
"""

import json
import requests
from datetime import datetime

# WHO 2024 Priority Pathogens List with comprehensive medical data
WHO_PRIORITY_PATHOGENS_2024 = {
    "critical": {
        "Acinetobacter baumannii": {
            "scientific_name": "Acinetobacter baumannii",
            "genome_size": "3.8-4.1 Mb",
            "gram_stain": "Negative",
            "shape": "Rod (coccobacilli)",
            "oxygen_requirement": "Aerobic",
            "pathogenicity": "Hospital-acquired infections, ventilator-associated pneumonia, wound infections, bloodstream infections",
            "antibiotic_resistance": ["Carbapenems", "Fluoroquinolones", "Aminoglycosides", "Polymyxins"],
            "symptoms": ["Fever", "Cough", "Chest pain", "Confusion", "Wound drainage", "Low blood pressure"],
            "risk_factors": ["ICU admission", "Mechanical ventilation", "Invasive devices", "Prolonged hospital stay"],
            "mortality_rate": "20-60% in bloodstream infections",
            "treatment": "Combination therapy, Polymyxins, Tigecycline, Sulbactam",
            "prevention": "Hand hygiene, Contact precautions, Environmental cleaning, Antibiotic stewardship",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Variable (1-5)",
                "gc_content": "39-41%",
                "genes": "~3800 protein-coding genes",
                "virulence_factors": ["Biofilm formation", "Capsule", "Outer membrane proteins"]
            },
            "dummy_explanation": {
                "what_it_is": "A tough bacteria that loves hospitals and is super hard to kill with antibiotics",
                "why_dangerous": "It's like a superhero villain that has learned to fight all our antibiotic weapons",
                "where_found": "ICUs, on ventilators, in wounds, and medical equipment",
                "simple_treatment": "Doctors need to use multiple antibiotics together like a special cocktail"
            }
        },
        "Pseudomonas aeruginosa": {
            "scientific_name": "Pseudomonas aeruginosa",
            "genome_size": "6.0-7.0 Mb",
            "gram_stain": "Negative",
            "shape": "Rod",
            "oxygen_requirement": "Aerobic",
            "pathogenicity": "Hospital-acquired infections, cystic fibrosis lung infections, burn wound infections",
            "antibiotic_resistance": ["Carbapenems", "Fluoroquinolones", "Cephalosporins", "Penicillins"],
            "symptoms": ["Fever", "Chills", "Cough with colored sputum", "Fatigue", "Wound pain", "Blue-green pus"],
            "risk_factors": ["Cystic fibrosis", "Burns", "Catheters", "Immunocompromised", "Prolonged hospitalization"],
            "mortality_rate": "18-61% in bloodstream infections",
            "treatment": "Anti-pseudomonal beta-lactams, Aminoglycosides, Fluoroquinolones, Ceftolozane-tazobactam",
            "prevention": "Water system maintenance, Equipment sterilization, Contact precautions",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Variable",
                "gc_content": "65-67%",
                "genes": "~5570 protein-coding genes",
                "virulence_factors": ["Pyocyanin", "Elastase", "Biofilm", "Type III secretion system"]
            },
            "dummy_explanation": {
                "what_it_is": "A colorful bacteria that creates blue-green slime and loves water",
                "why_dangerous": "It's like a water-loving ninja that can hide in hospital pipes and equipment",
                "where_found": "Lungs of cystic fibrosis patients, burn units, water systems",
                "simple_treatment": "Special antibiotics that can penetrate its slimy defenses"
            }
        },
        "Enterobacterales": {
            "subcategories": {
                "Klebsiella pneumoniae": {
                    "scientific_name": "Klebsiella pneumoniae",
                    "genome_size": "5.3-5.8 Mb",
                    "gram_stain": "Negative",
                    "shape": "Rod (encapsulated)",
                    "oxygen_requirement": "Facultative anaerobic",
                    "pathogenicity": "Pneumonia, bloodstream infections, urinary tract infections, liver abscess",
                    "antibiotic_resistance": ["Carbapenems", "Cephalosporins", "Fluoroquinolones", "Aminoglycosides"],
                    "symptoms": ["High fever", "Cough with bloody sputum", "Chest pain", "Shortness of breath", "Painful urination"],
                    "risk_factors": ["Alcoholism", "Diabetes", "Cancer", "Mechanical ventilation", "Surgery"],
                    "mortality_rate": "20-50% in carbapenem-resistant infections",
                    "treatment": "Carbapenems (if susceptible), Ceftazidime-avibactam, Meropenem-vaborbactam",
                    "prevention": "Hand hygiene, Device care, Antibiotic stewardship",
                    "genome_info": {
                        "chromosomes": 1,
                        "plasmids": "Variable (carbapenemase genes often plasmid-borne)",
                        "gc_content": "57-58%",
                        "genes": "~5400 protein-coding genes",
                        "virulence_factors": ["Capsule polysaccharide", "Siderophores", "Fimbriae", "Lipopolysaccharide"]
                    },
                    "dummy_explanation": {
                        "what_it_is": "A bacteria with a thick sugar coat that protects it like armor",
                        "why_dangerous": "It's like a knight in armor that antibiotics can't penetrate",
                        "where_found": "Lungs, blood, urinary tract, especially in sick patients",
                        "simple_treatment": "New super-antibiotics that can break through its armor"
                    }
                },
                "Escherichia coli": {
                    "scientific_name": "Escherichia coli",
                    "genome_size": "4.6-5.5 Mb",
                    "gram_stain": "Negative",
                    "shape": "Rod",
                    "oxygen_requirement": "Facultative anaerobic",
                    "pathogenicity": "UTIs, bloodstream infections, neonatal meningitis, food poisoning",
                    "antibiotic_resistance": ["Fluoroquinolones", "Cephalosporins", "Carbapenems", "TMP-SMX"],
                    "symptoms": ["Painful urination", "Abdominal cramps", "Diarrhea (often bloody)", "Fever", "Vomiting"],
                    "risk_factors": ["Female anatomy", "Catheters", "Recent antibiotics", "Travel", "Contaminated food"],
                    "mortality_rate": "5-20% in invasive infections",
                    "treatment": "Varies by resistance pattern, Nitrofurantoin for UTIs, Carbapenems for ESBL producers",
                    "prevention": "Food safety, Hand hygiene, Proper catheter care, Safe water",
                    "genome_info": {
                        "chromosomes": 1,
                        "plasmids": "Variable",
                        "gc_content": "50-51%",
                        "genes": "~4400 protein-coding genes",
                        "virulence_factors": ["Fimbriae", "Toxins", "Capsules", "Iron acquisition systems"]
                    },
                    "dummy_explanation": {
                        "what_it_is": "A common gut bacteria that sometimes goes rogue and causes trouble",
                        "why_dangerous": "Like a neighbor that's usually friendly but sometimes throws wild parties",
                        "where_found": "Gut, urinary tract, contaminated food, water",
                        "simple_treatment": "Different antibiotics depending on which weapons it has"
                    }
                }
            }
        }
    },
    "high": {
        "Enterococcus faecium": {
            "scientific_name": "Enterococcus faecium",
            "genome_size": "2.7-3.2 Mb",
            "gram_stain": "Positive",
            "shape": "Cocci (in pairs/chains)",
            "oxygen_requirement": "Facultative anaerobic",
            "pathogenicity": "Endocarditis, bloodstream infections, urinary tract infections, wound infections",
            "antibiotic_resistance": ["Vancomycin", "Ampicillin", "Aminoglycosides", "Linezolid"],
            "symptoms": ["Fever", "Chills", "Heart murmur", "Fatigue", "Painful urination", "Wound drainage"],
            "risk_factors": ["Organ transplantation", "Cancer chemotherapy", "Long hospital stays", "Catheters"],
            "mortality_rate": "20-50% in VRE bloodstream infections",
            "treatment": "Linezolid, Daptomycin, Tigecycline, Quinupristin-dalfopristin",
            "prevention": "Hand hygiene, Contact precautions, Antibiotic cycling",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Variable (vancomycin resistance genes often plasmid)",
                "gc_content": "37-38%",
                "genes": "~2600 protein-coding genes",
                "virulence_factors": ["Biofilm formation", "Surface proteins", "Extracellular enzymes"]
            },
            "dummy_explanation": {
                "what_it_is": "A tough round bacteria that can survive harsh conditions",
                "why_dangerous": "Like a cockroach - hard to kill and can live anywhere",
                "where_found": "Blood, heart valves, wounds, urinary tract",
                "simple_treatment": "Special antibiotics that work even when the bacteria is in survival mode"
            }
        },
        "Staphylococcus aureus": {
            "scientific_name": "Staphylococcus aureus",
            "genome_size": "2.8-3.0 Mb",
            "gram_stain": "Positive",
            "shape": "Cocci (in clusters)",
            "oxygen_requirement": "Facultative anaerobic",
            "pathogenicity": "Skin infections, pneumonia, sepsis, endocarditis, osteomyelitis",
            "antibiotic_resistance": ["Methicillin", "Vancomycin (intermediate)", "Linezolid", "Daptomycin"],
            "symptoms": ["Skin abscesses", "Fever", "Chills", "Chest pain", "Joint pain", "Confusion"],
            "risk_factors": ["Skin breaks", "Surgery", "Catheters", "Crowded living conditions", "Athletic equipment"],
            "mortality_rate": "10-30% in MRSA bloodstream infections",
            "treatment": "Vancomycin, Daptomycin, Ceftaroline, Linezolid",
            "prevention": "Hand hygiene, Wound care, Decolonization, Environmental cleaning",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Variable",
                "gc_content": "32-33%",
                "genes": "~2600 protein-coding genes",
                "virulence_factors": ["Protein A", "Coagulase", "Toxins", "Biofilm"]
            },
            "dummy_explanation": {
                "what_it_is": "A bacteria that forms clusters like grapes and causes skin infections",
                "why_dangerous": "Like a bully that can cause everything from pimples to deadly infections",
                "where_found": "Skin, nose, wounds, medical devices",
                "simple_treatment": "Antibiotics that can break through its grape-like clusters"
            }
        }
    },
    "medium": {
        "Streptococcus pneumoniae": {
            "scientific_name": "Streptococcus pneumoniae",
            "genome_size": "2.0-2.2 Mb",
            "gram_stain": "Positive",
            "shape": "Cocci (lancet-shaped, in pairs/chains)",
            "oxygen_requirement": "Facultative anaerobic",
            "pathogenicity": "Pneumonia, meningitis, otitis media, sinusitis, bacteremia",
            "antibiotic_resistance": ["Penicillin", "Macrolides", "Fluoroquinolones", "Cephalosporins"],
            "symptoms": ["High fever", "Chest pain", "Headache", "Stiff neck", "Ear pain", "Confusion"],
            "risk_factors": ["Age extremes", "Smoking", "Alcoholism", "HIV", "Splenectomy", "Viral infections"],
            "mortality_rate": "10-20% in invasive disease",
            "treatment": "Penicillin (if susceptible), Cephalosporins, Vancomycin, Fluoroquinolones",
            "prevention": "Vaccination, Smoking cessation, Hand hygiene",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Rare",
                "gc_content": "39-40%",
                "genes": "~2000 protein-coding genes",
                "virulence_factors": ["Capsule polysaccharide", "Pneumolysin", "Surface proteins"]
            },
            "dummy_explanation": {
                "what_it_is": "A bacteria that looks like tiny lancets and causes lung infections",
                "why_dangerous": "Like a tiny warrior with spears that can pierce lung tissue",
                "where_found": "Lungs, blood, brain, ears, sinuses",
                "simple_treatment": "Penicillin family antibiotics, but some strains have learned to resist"
            }
        },
        "Neisseria gonorrhoeae": {
            "scientific_name": "Neisseria gonorrhoeae",
            "genome_size": "2.2-2.3 Mb",
            "gram_stain": "Negative",
            "shape": "Diplococci (kidney-shaped pairs)",
            "oxygen_requirement": "Aerobic",
            "pathogenicity": "Gonorrhea, pelvic inflammatory disease, disseminated gonococcal infection",
            "antibiotic_resistance": ["Penicillin", "Tetracycline", "Fluoroquinolones", "Azithromycin", "Ceftriaxone (emerging)"],
            "symptoms": ["Painful urination", "Genital discharge", "Pelvic pain", "Sore throat", "Joint pain", "Rash"],
            "risk_factors": ["Unprotected sex", "Multiple partners", "Previous STIs", "Sex work"],
            "mortality_rate": "Low but can cause infertility, ectopic pregnancy",
            "treatment": "Ceftriaxone + Azithromycin (dual therapy), monitoring for resistance",
            "prevention": "Safe sex practices, Condom use, Regular testing, Partner notification",
            "genome_info": {
                "chromosomes": 1,
                "plasmids": "Variable (penicillinase plasmids common)",
                "gc_content": "52-53%",
                "genes": "~2100 protein-coding genes",
                "virulence_factors": ["Pili", "Opacity proteins", "Porins", "IgA protease"]
            },
            "dummy_explanation": {
                "what_it_is": "A sexually transmitted bacteria that looks like kidney beans under microscope",
                "why_dangerous": "Like a sneaky bacteria that spreads through sexual contact and keeps evolving resistance",
                "where_found": "Genital tract, throat, rectum, joints, blood",
                "simple_treatment": "Two-antibiotic combo to outsmart its resistance tricks"
            }
        }
    }
}

def get_medical_database():
    """Get comprehensive medical genome database"""
    return WHO_PRIORITY_PATHOGENS_2024

def search_pathogen(search_term):
    """Search for pathogen by name or characteristic"""
    results = []
    search_term = search_term.lower()
    
    for priority_category, pathogens in WHO_PRIORITY_PATHOGENS_2024.items():
        if isinstance(pathogens, dict):
            for pathogen_name, pathogen_data in pathogens.items():
                if pathogen_name.lower().find(search_term) != -1:
                    results.append((priority_category, pathogen_name, pathogen_data))
                elif "subcategories" in pathogen_data:
                    for sub_name, sub_data in pathogen_data["subcategories"].items():
                        if sub_name.lower().find(search_term) != -1:
                            results.append((priority_category, sub_name, sub_data))
    
    return results

def get_dummy_explanation(pathogen_name):
    """Get dummy-friendly explanation for pathogen"""
    search_results = search_pathogen(pathogen_name)
    if search_results:
        _, _, pathogen_data = search_results[0]
        return pathogen_data.get("dummy_explanation", {})
    return {}

def generate_medical_summary(pathogen_name):
    """Generate comprehensive medical summary"""
    search_results = search_pathogen(pathogen_name)
    if not search_results:
        return "Pathogen not found in database"
    
    priority, name, data = search_results[0]
    
    summary = f"""
MEDICAL PATHOGEN SUMMARY
========================

Pathogen: {name}
Priority Level: {priority.upper()}
Scientific Name: {data['scientific_name']}

BASIC CHARACTERISTICS:
- Genome Size: {data['genome_size']}
- Gram Stain: {data['gram_stain']}
- Shape: {data['shape']}
- Oxygen Requirement: {data['oxygen_requirement']}

PATHOGENICITY:
{data['pathogenicity']}

ANTIBIOTIC RESISTANCE:
{', '.join(data['antibiotic_resistance'])}

COMMON SYMPTOMS:
{', '.join(data['symptoms'])}

RISK FACTORS:
{', '.join(data['risk_factors'])}

MORTALITY RATE:
{data['mortality_rate']}

TREATMENT OPTIONS:
{data['treatment']}

PREVENTION:
{data['prevention']}

GENOMIC INFORMATION:
- Chromosomes: {data['genome_info']['chromosomes']}
- Plasmids: {data['genome_info']['plasmids']}
- GC Content: {data['genome_info']['gc_content']}
- Genes: {data['genome_info']['genes']}
- Virulence Factors: {', '.join(data['genome_info']['virulence_factors'])}

DUMMY-FRIENDLY EXPLANATION:
What it is: {data['dummy_explanation']['what_it_is']}
Why dangerous: {data['dummy_explanation']['why_dangerous']}
Where found: {data['dummy_explanation']['where_found']}
Simple treatment: {data['dummy_explanation']['simple_treatment']}
"""
    
    return summary

if __name__ == "__main__":
    print("🧬 WHO 2024 Priority Pathogens Database")
    print("=" * 50)
    
    # Test search
    results = search_pathogen("E.coli")
    if results:
        priority, name, data = results[0]
        print(f"Found: {name} ({priority} priority)")
        print(f"Dummy explanation: {data['dummy_explanation']['what_it_is']}")
    
    print("✅ Medical database loaded!")
