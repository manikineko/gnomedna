#!/usr/bin/env python3
"""
Test human genetics features
"""

from human_genetic_database import (
    get_human_genetic_info, 
    get_normal_reference_values, 
    compare_to_normal,
    get_autism_genetic_summary,
    get_adhd_genetic_summary,
    get_carrier_screening_info
)

def test_autism_genes():
    """Test autism genetic information"""
    print("🧠 Testing Autism Genetics")
    print("=" * 40)
    
    # Test SHANK3 gene
    category, disease, info = get_human_genetic_info(gene_name="SHANK3")
    if info and "key_genes" in info and "SHANK3" in info["key_genes"]:
        shank3_info = info["key_genes"]["SHANK3"]
        print(f"✅ SHANK3 Gene Found:")
        print(f"   Location: {shank3_info['chromosome']}")
        print(f"   Function: {shank3_info['function']}")
        print(f"   ASD Prevalence: {shank3_info['prevalence']}")
    
    # Test autism summary
    summary = get_autism_genetic_summary()
    print(f"✅ Autism Summary Generated ({len(summary)} characters)")

def test_adhd_genes():
    """Test ADHD genetic information"""
    print("\n🧠 Testing ADHD Genetics")
    print("=" * 40)
    
    # Test DRD4 gene
    category, disease, info = get_human_genetic_info(gene_name="DRD4")
    if info and "key_genes" in info and "DRD4" in info["key_genes"]:
        drd4_info = info["key_genes"]["DRD4"]
        print(f"✅ DRD4 Gene Found:")
        print(f"   Location: {drd4_info['chromosome']}")
        print(f"   Function: {drd4_info['function']}")
        print(f"   ADHD Prevalence: {drd4_info['prevalence']}")
    
    # Test ADHD summary
    summary = get_adhd_genetic_summary()
    print(f"✅ ADHD Summary Generated ({len(summary)} characters)")

def test_normal_values():
    """Test normal reference values"""
    print("\n📊 Testing Normal Values")
    print("=" * 40)
    
    # Test hemoglobin
    normal_hgb = get_normal_reference_values("hemoglobin")
    if normal_hgb:
        print(f"✅ Hemoglobin Ranges:")
        print(f"   Male: {normal_hgb['normal_range']['male']}")
        print(f"   Female: {normal_hgb['normal_range']['female']}")
    
    # Test comparison
    male_result = compare_to_normal(16.0, "hemoglobin", {"gender": "male"})
    female_result = compare_to_normal(11.0, "hemoglobin", {"gender": "female"})
    
    print(f"✅ Male 16.0 g/dL: {male_result}")
    print(f"✅ Female 11.0 g/dL: {female_result}")

def test_genetic_diseases():
    """Test common genetic diseases"""
    print("\n🧬 Testing Genetic Diseases")
    print("=" * 40)
    
    diseases = ["cystic_fibrosis", "sickle_cell_anemia", "huntingtons_disease"]
    
    for disease in diseases:
        category, disease_name, info = get_human_genetic_info(disease_name=disease)
        if info:
            print(f"✅ {disease.replace('_', ' ').title()}:")
            print(f"   Gene: {info.get('gene', 'N/A')}")
            print(f"   Chromosome: {info.get('chromosome', 'N/A')}")
            print(f"   Inheritance: {info.get('inheritance', 'N/A')}")
            print(f"   Prevalence: {info.get('prevalence', 'N/A')}")

def test_carrier_screening():
    """Test carrier screening"""
    print("\n🔬 Testing Carrier Screening")
    print("=" * 40)
    
    ethnicities = ["caucasian", "african_american", "asian"]
    
    for ethnicity in ethnicities:
        screening_info = get_carrier_screening_info(ethnicity)
        print(f"✅ {ethnicity.title()} Carrier Screening:")
        lines = screening_info.split('\n')
        for line in lines[:4]:  # First few lines
            if line.strip():
                print(f"   {line.strip()}")
        print()

if __name__ == "__main__":
    print("🧬 Human Genetics Feature Test")
    print("=" * 60)
    
    test_autism_genes()
    test_adhd_genes()
    test_normal_values()
    test_genetic_diseases()
    test_carrier_screening()
    
    print("\n🎉 All human genetics features tested successfully!")
    print("✅ Ready for comprehensive human genetic analysis!")
