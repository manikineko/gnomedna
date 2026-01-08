#!/usr/bin/env python3
"""
Test script for Advanced Genome Viewer
"""

import sys
import os
sys.path.insert(0, '/home/linux/DNA')

from advanced_genome_viewer import AdvancedGenomeViewer
import customtkinter as ctk

def test_functionality():
    """Test the main functionality without GUI"""
    print("🧬 Testing Advanced Genome Viewer Functionality")
    print("=" * 50)
    
    # Create test sequence
    test_sequence = "ATCGATCGATCGATCGATCGATCGATCG"
    
    # Initialize viewer (without showing GUI)
    app = AdvancedGenomeViewer()
    
    # Test sequence analysis
    app.current_sequence = test_sequence
    
    # Test base composition
    composition = app._get_base_composition()
    print(f"✅ Base Composition: {composition}")
    
    # Test GC content calculation
    gc_content = app._calculate_gc_content()
    print(f"✅ GC Content: {gc_content:.1f}%")
    
    # Test sequence parsing
    parsed = app.parse_sequence_fast(test_sequence)
    print(f"✅ Sequence Parsing: {parsed[:20]}...")
    
    # Test complement function
    complement = app.complement('A')
    print(f"✅ Complement Function: A -> {complement}")
    
    # Test export formats
    try:
        fasta = app._generate_fasta()
        print(f"✅ FASTA Export: {len(fasta)} characters")
    except Exception as e:
        print(f"❌ FASTA Export Error: {e}")
    
    try:
        csv = app._generate_csv()
        print(f"✅ CSV Export: {len(csv)} characters")
    except Exception as e:
        print(f"❌ CSV Export Error: {e}")
    
    # Test cache functionality
    try:
        cache_key = app.cache.get_cache_key("test")
        print(f"✅ Cache Key Generation: {cache_key}")
    except Exception as e:
        print(f"❌ Cache Error: {e}")
    
    print("\n🎉 All core functionality tests completed!")
    print("🚨 Note: This is educational software only - NOT for medical use!")

if __name__ == "__main__":
    test_functionality()
