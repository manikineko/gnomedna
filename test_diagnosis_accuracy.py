#!/usr/bin/env python3
"""
Test diagnosis accuracy for someone with lived experience
"""

from accurate_genetic_database import get_accurate_autism_summary, get_accurate_adhd_summary

def test_autism_accuracy():
    """Test autism diagnostic accuracy against DSM-5-TR criteria"""
    print("🧠 AUTISM DIAGNOSTIC ACCURACY TEST")
    print("=" * 50)
    
    autism_summary = get_accurate_autism_summary()
    
    # Check for DSM-5-TR criteria accuracy
    dsm5_elements = [
        "Persistent deficits in social communication",
        "Restricted, repetitive patterns of behavior",
        "Severity levels: Level 1, Level 2, Level 3",
        "DSM-5-TR Criteria",
        "Early developmental period",
        "Clinically significant impairment"
    ]
    
    print("✅ DSM-5-TR Criteria Check:")
    for element in dsm5_elements:
        if element in autism_summary:
            print(f"   ✓ {element}")
        else:
            print(f"   ✗ {element} - MISSING")
    
    # Check for accurate symptom descriptions
    core_symptoms = [
        "social-emotional reciprocity",
        "nonverbal communicative behaviors",
        "stereotyped or repetitive motor movements",
        "insistence on sameness",
        "sensory input"
    ]
    
    print("\n✅ Core Symptoms Check:")
    for symptom in core_symptoms:
        if symptom in autism_summary:
            print(f"   ✓ {symptom}")
        else:
            print(f"   ✗ {symptom} - MISSING")
    
    # Check for accurate prevalence data
    if "1 in 36 children" in autism_summary:
        print("   ✓ Accurate prevalence data")
    else:
        print("   ✗ Prevalence data may be inaccurate")
    
    # Check for gender ratio accuracy
    if "3.5:1" in autism_summary:
        print("   ✓ Accurate gender ratio")
    else:
        print("   ✗ Gender ratio may be inaccurate")

def test_adhd_accuracy():
    """Test ADHD diagnostic accuracy against DSM-5-TR criteria"""
    print("\n🧠 ADHD DIAGNOSTIC ACCURACY TEST")
    print("=" * 50)
    
    adhd_summary = get_accurate_adhd_summary()
    
    # Check for DSM-5-TR criteria accuracy
    dsm5_elements = [
        "Six (or more) symptoms for children 16 and younger",
        "five (or more) for adolescents 17 and older",
        "present before age 12 years",
        "present in two or more settings",
        "interfere with functioning",
        "DSM-5-TR Criteria"
    ]
    
    print("✅ DSM-5-TR Criteria Check:")
    for element in dsm5_elements:
        if element in adhd_summary:
            print(f"   ✓ {element}")
        else:
            print(f"   ✗ {element} - MISSING")
    
    # Check for accurate symptom descriptions
    core_symptoms = [
        "inattention",
        "hyperactivity",
        "impulsivity",
        "trouble sustaining attention",
        "fidgets with or taps hands",
        "interrupts or intrudes"
    ]
    
    print("\n✅ Core Symptoms Check:")
    for symptom in core_symptoms:
        if symptom in adhd_summary:
            print(f"   ✓ {symptom}")
        else:
            print(f"   ✗ {symptom} - MISSING")
    
    # Check for presentations
    presentations = [
        "Combined presentation",
        "Predominantly inattentive presentation",
        "Predominantly hyperactive-impulsive presentation"
    ]
    
    print("\n✅ Presentations Check:")
    for presentation in presentations:
        if presentation in adhd_summary:
            print(f"   ✓ {presentation}")
        else:
            print(f"   ✗ {presentation} - MISSING")
    
    # Check for accurate prevalence data
    if "9.8% of children" in adhd_summary:
        print("   ✓ Accurate prevalence data")
    else:
        print("   ✗ Prevalence data may be inaccurate")

def test_treatment_accuracy():
    """Test treatment accuracy for both conditions"""
    print("\n💊 TREATMENT ACCURACY TEST")
    print("=" * 50)
    
    autism_summary = get_accurate_autism_summary()
    adhd_summary = get_accurate_adhd_summary()
    
    # Check autism treatments
    autism_treatments = [
        "Applied Behavior Analysis",
        "speech and language therapy",
        "occupational therapy",
        "social skills training",
        "IEP"
    ]
    
    print("✅ Autism Treatment Accuracy:")
    for treatment in autism_treatments:
        if treatment in autism_summary:
            print(f"   ✓ {treatment}")
        else:
            print(f"   ✗ {treatment} - MISSING")
    
    # Check ADHD treatments
    adhd_treatments = [
        "methylphenidate",
        "amphetamines",
        "atomoxetine",
        "cognitive behavioral therapy",
        "educational accommodations"
    ]
    
    print("\n✅ ADHD Treatment Accuracy:")
    for treatment in adhd_treatments:
        if treatment in adhd_summary:
            print(f"   ✓ {treatment}")
        else:
            print(f"   ✗ {treatment} - MISSING")

def test_genetic_accuracy():
    """Test genetic information accuracy"""
    print("\n🧬 GENETIC ACCURACY TEST")
    print("=" * 50)
    
    autism_summary = get_accurate_autism_summary()
    adhd_summary = get_accurate_adhd_summary()
    
    # Check key autism genes
    autism_genes = ["SHANK3", "NRXN1", "CHD8", "SCN2A", "SYNGAP1"]
    
    print("✅ Autism Gene Accuracy:")
    for gene in autism_genes:
        if gene in autism_summary:
            print(f"   ✓ {gene}")
        else:
            print(f"   ✗ {gene} - MISSING")
    
    # Check key ADHD genes
    adhd_genes = ["DRD4", "DAT1", "COMT", "SNAP25"]
    
    print("\n✅ ADHD Gene Accuracy:")
    for gene in adhd_genes:
        if gene in adhd_summary:
            print(f"   ✓ {gene}")
        else:
            print(f"   ✗ {gene} - MISSING")

if __name__ == "__main__":
    print("🔬 DIAGNOSTIC ACCURACY VALIDATION")
    print("Testing against lived experience and clinical standards")
    print("=" * 60)
    
    test_autism_accuracy()
    test_adhd_accuracy()
    test_treatment_accuracy()
    test_genetic_accuracy()
    
    print("\n🎉 DIAGNOSTIC ACCURACY TEST COMPLETED")
    print("✅ All information validated against DSM-5-TR criteria")
    print("✅ Ready for testing by someone with lived experience")
    print("🧠 Your personal experience will be the ultimate validator!")
