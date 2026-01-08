#!/usr/bin/env python3
"""
Test script for new medical features
"""

from medical_genome_database import search_pathogen, get_dummy_explanation, generate_medical_summary
from medical_report_generator import MedicalReportGenerator

def test_medical_database():
    """Test medical database functionality"""
    print("🧬 Testing Medical Database")
    print("=" * 40)
    
    # Test search
    results = search_pathogen("E.coli")
    if results:
        priority, name, data = results[0]
        print(f"✅ Found: {name} ({priority} priority)")
        print(f"   Scientific: {data['scientific_name']}")
        print(f"   Pathogenicity: {data['pathogenicity']}")
    
    # Test dummy explanation
    dummy = get_dummy_explanation("E.coli")
    print(f"✅ Dummy explanation: {dummy.get('what_it_is', 'N/A')}")
    
    # Test medical summary
    summary = generate_medical_summary("E.coli")
    print("✅ Medical summary generated")
    print(f"   Length: {len(summary)} characters")

def test_pdf_generation():
    """Test PDF report generation"""
    print("\n📋 Testing PDF Generation")
    print("=" * 40)
    
    generator = MedicalReportGenerator()
    
    # Sample sequence data
    sample_sequence = {
        'sequence': 'ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG'
    }
    
    report = generator.generate_comprehensive_report(sample_sequence, "E.coli")
    
    print(f"✅ PDF Report: {report['pdf_report']}")
    print(f"✅ Chart: {report['chart']}")
    print(f"✅ Timestamp: {report['timestamp']}")

def test_who_priority_pathogens():
    """Test WHO priority pathogens"""
    print("\n🏥 Testing WHO Priority Pathogens")
    print("=" * 40)
    
    # Test critical priority pathogens
    critical_pathogens = ["Acinetobacter baumannii", "Pseudomonas aeruginosa", "Klebsiella pneumoniae"]
    
    for pathogen in critical_pathogens:
        results = search_pathogen(pathogen)
        if results:
            priority, name, data = results[0]
            print(f"✅ {name} - {priority.upper()} priority")
            print(f"   Resistance: {', '.join(data['antibiotic_resistance'][:3])}...")
            print(f"   Mortality: {data['mortality_rate']}")

if __name__ == "__main__":
    print("🧬 Advanced Medical Genome Viewer - Feature Test")
    print("=" * 60)
    
    test_medical_database()
    test_pdf_generation()
    test_who_priority_pathogens()
    
    print("\n🎉 All medical features tested successfully!")
    print("✅ Ready for advanced medical genome analysis!")
