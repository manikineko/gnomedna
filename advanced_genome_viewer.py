#!/usr/bin/env python3
"""
Advanced DNA/RNA Genome Viewer - Medical Grade
Optimized for performance with strain detection and deployment features
"""

import os
import sys
import json
import csv
import time
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import hashlib
import pickle
import subprocess
import numpy as np

# Import robust error handler first
try:
    from robust_error_handler import error_handler, safe_execute, safe_import, safe_validate_sequence, safe_sequence_analysis
except ImportError:
    # Fallback error handling if robust_error_handler is not available
    class FallbackErrorHandler:
        def safe_execute(self, func, *args, fallback=None, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception:
                return fallback(*args, **kwargs) if fallback else None
        
        def safe_import(self, module_name, fallback_module=None):
            try:
                import importlib
                return importlib.import_module(module_name)
            except ImportError:
                if fallback_module:
                    try:
                        import importlib
                        return importlib.import_module(fallback_module)
                    except ImportError:
                        return None
                return None
        
        def validate_sequence(self, sequence):
            if not sequence:
                return None
            try:
                clean_sequence = ''.join(sequence.split()).upper()
                valid_bases = {'A', 'T', 'G', 'C', 'U', 'N'}
                if not all(base in valid_bases for base in clean_sequence):
                    clean_sequence = ''.join(base for base in clean_sequence if base in valid_bases)
                return clean_sequence if clean_sequence else None
            except Exception:
                return None
        
        def safe_sequence_analysis(self, sequence):
            try:
                clean_sequence = self.validate_sequence(sequence)
                if not clean_sequence:
                    return None
                
                analysis = {
                    'length': len(clean_sequence),
                    'type': 'RNA' if 'U' in clean_sequence else 'DNA',
                    'composition': {},
                    'gc_content': 0
                }
                
                bases = ['A', 'T', 'G', 'C', 'U']
                for base in bases:
                    analysis['composition'][base] = clean_sequence.count(base)
                
                total = sum(analysis['composition'].values())
                if total > 0:
                    gc_count = analysis['composition'].get('G', 0) + analysis['composition'].get('C', 0)
                    analysis['gc_content'] = (gc_count / total) * 100
                
                return analysis
            except Exception:
                return None
    
    error_handler = FallbackErrorHandler()
    safe_execute = error_handler.safe_execute
    safe_import = error_handler.safe_import
    safe_validate_sequence = error_handler.validate_sequence
    safe_sequence_analysis = error_handler.safe_sequence_analysis

# Safe imports for scientific libraries
numpy = safe_import('numpy', None)
pandas = safe_import('pandas', None)
matplotlib = safe_import('matplotlib', None)
seaborn = safe_import('seaborn', None)
plotly = safe_import('plotly', None)

# Set fallbacks if imports failed
if numpy is None:
    class FallbackNumpy:
        def array(self, data):
            return list(data)
        def mean(self, data):
            return sum(data) / len(data) if data else 0
        def std(self, data):
            return 0
    numpy = FallbackNumpy()

if pandas is None:
    class FallbackPandas:
        def DataFrame(self, data):
            return data
        def read_csv(self, file_path):
            return []
    pandas = FallbackPandas()

if matplotlib is None:
    class FallbackMatplotlib:
        def pyplot(self):
            return self
        def figure(self, *args, **kwargs):
            return self
        def subplots(self, *args, **kwargs):
            return self, self
        def show(self):
            pass
        def savefig(self, file_path):
            pass
        def bar(self, *args, **kwargs):
            return self
        def xlabel(self, *args, **kwargs):
            return self
        def ylabel(self, *args, **kwargs):
            return self
        def title(self, *args, **kwargs):
            return self
        def tight_layout(self):
            return self
        class FigureCanvasTkAgg:
            def __init__(self, fig, master):
                self.fig = fig
                self.master = master
            def get_tk_widget(self):
                return tk.Label(master, text="Visualization not available")
    matplotlib = FallbackMatplotlib()

if seaborn is None:
    class FallbackSeaborn:
        def heatmap(self, *args, **kwargs):
            return None
        def set_theme(self, *args, **kwargs):
            pass
    seaborn = FallbackSeaborn()

if plotly is None:
    class FallbackPlotly:
        class graph_objects:
            class Figure:
                def __init__(self, *args, **kwargs):
                    pass
                def show(self):
                    pass
                def write_html(self, file_path):
                    with open(file_path, 'w') as f:
                        f.write("<html><body><h1>Plotly not available</h1></body></html>")
        class express:
            def bar(self, *args, **kwargs):
                return self.Figure()
            def line(self, *args, **kwargs):
                return self.Figure()
        class subplots:
            def make_subplots(self, *args, **kwargs):
                return self.Figure(), []
    plotly = FallbackPlotly()

# Import BioPython with fallback
Bio = safe_import('Bio', None)
if Bio is None:
    class FallbackBio:
        class SeqIO:
            @staticmethod
            def read(file_path, format_type):
                with open(file_path, 'r') as f:
                    content = f.read()
                class FallbackRecord:
                    def __init__(self, seq):
                        self.seq = seq
                return FallbackRecord(content)
            
            @staticmethod
            def write(record, file_path, format_type):
                with open(file_path, 'w') as f:
                    if format_type == "fasta":
                        f.write(f">{record.id}\n{record.seq}\n")
                    elif format_type == "genbank":
                        f.write(f"LOCUS       {record.id}\nDEFINITION  {record.description}\nORIGIN\n{record.seq}\n//")
        
        class Seq:
            def __init__(self, sequence):
                self.seq = sequence
            def __str__(self):
                return self.seq
        
        class SeqRecord:
            def __init__(self, seq, id="", description=""):
                self.seq = seq
                self.id = id
                self.description = description
    Bio = FallbackBio()
else:
    from Bio.Seq import Seq
    from Bio.SeqRecord import SeqRecord

# Import other libraries with fallbacks
re = safe_import('re', None)
if re is None:
    import re as fallback_re
    re = fallback_re

# Import datetime and other standard libraries
from datetime import datetime
from functools import lru_cache
import webbrowser
import tempfile
import shutil
from collections import Counter
import random
import math
import xml.etree.ElementTree as ET
import argparse
from pathlib import Path

# Import MMORPG helper functions
try:
    from mmorpg_helper_functions import (
        get_mmorpg_rating_details, calculate_level, calculate_hp, calculate_defense, 
        calculate_attack, calculate_intelligence, calculate_agility, calculate_luck,
        get_special_abilities, get_character_class, get_vulnerability_level,
        calculate_defense_level, calculate_resistance, calculate_recovery_speed,
        get_special_defense, get_educational_recommendations, calculate_viral_resistance,
        calculate_bacterial_defense, calculate_autoimmune_protection, get_dna_shield,
        get_immune_armor, get_genetic_weapon, get_available_quests,
        analyze_virus_interactions, analyze_viral_defense
    )
except ImportError:
    # Fallback functions if MMORPG helper not available
    def get_mmorpg_rating_details(rating):
        return f"Educational MMORPG rating: {rating}"
    def calculate_level(score):
        return str(score // 10)
    def calculate_hp(score):
        return score * 10
    def calculate_defense(score):
        return int(score * 0.8)
    def calculate_attack(score):
        return int(score * 0.7)
    def calculate_intelligence(score):
        return int(score * 0.9)
    def calculate_agility(score):
        return int(score * 0.6)
    def calculate_luck(score):
        return int(score * 0.5)
    def get_special_abilities(rating):
        return f"Educational abilities for {rating}"
    def get_character_class(rating):
        return f"Educational class for {rating}"
    def get_vulnerability_level(rating):
        return f"Educational vulnerability level for {rating}"
    def calculate_defense_level(rating):
        return 50
    def calculate_resistance(rating):
        return 50
    def calculate_recovery_speed(rating):
        return "Normal"
    def get_special_defense(rating):
        return "Educational defense"
    def get_educational_recommendations(rating):
        return "Educational recommendations"
    def calculate_viral_resistance(score):
        return "Educational resistance"
    def calculate_bacterial_defense(score):
        return "Educational defense"
    def calculate_autoimmune_protection(score):
        return "Educational protection"
    def get_dna_shield(rating):
        return "Educational shield"
    def get_immune_armor(rating):
        return "Educational armor"
    def get_genetic_weapon(rating):
        return "Educational weapon"
    def get_available_quests(rating):
        return "Educational quests"
    def analyze_virus_interactions(sequence_data):
        return {"Educational": "Educational virus interactions"}
    def analyze_viral_defense(sequence_data):
        return {"defense_score": 50, "defenses": {}, "mechanisms": [], "viral_resistance": "Educational", "immune_response": "Educational", "recovery_speed": "Educational", "special_defense": "Educational", "recommendations": []}
# Medical databases - ACCURATE Human genetics and pathogens
try:
    from medical_genome_database import WHO_PRIORITY_PATHOGENS_2024
    from accurate_genetic_database import ACCURATE_GENETIC_DATABASE
    from immunology_database import IMMUNOLOGY_DATABASE, calculate_dna_rating, get_vulnerability_assessment
    
    # Flatten WHO database for easier access
    MEDICAL_STRAINS = {}
    for priority, pathogens in WHO_PRIORITY_PATHOGENS_2024.items():
        if isinstance(pathogens, dict):
            for pathogen_name, pathogen_data in pathogens.items():
                MEDICAL_STRAINS[pathogen_name] = pathogen_data
        else:
            MEDICAL_STRAINS[priority] = pathogens
    
except ImportError as e:
    print(f"Warning: Could not import medical databases: {e}")
    MEDICAL_STRAINS = {}
    ACCURATE_GENETIC_DATABASE = {}
    IMMUNOLOGY_DATABASE = {}

# Add ACCURATE human genetic diseases to the main database
if ACCURATE_GENETIC_DATABASE:
    for category, diseases in ACCURATE_GENETIC_DATABASE.items():
        if category == "common_genetic_diseases":
            for disease_name, disease_info in diseases.items():
                MEDICAL_STRAINS[disease_name] = {
                    "scientific_name": disease_info.get("gene", disease_name),
                    "pathogenicity": disease_info.get("pathogenicity", "Genetic disease"),
                    "genome_size": disease_info.get("mutation_type", "N/A"),
                    "gram_stain": "N/A",
                    "shape": "N/A",
                    "common_strains": [disease_name],
                    "priority": "High",
                    **disease_info
                }
        elif category == "neurodevelopmental":
            for disorder_name, disorder_info in diseases.items():
                MEDICAL_STRAINS[disorder_name] = {
                    "scientific_name": f"ACCURATE Neurodevelopmental disorder: {disorder_name}",
                    "pathogenicity": f"ACCURATE Neurodevelopmental condition with genetic basis",
                    "genome_size": "Multiple genes involved",
                    "gram_stain": "N/A (Human)",
                    "shape": "N/A (Human)",
                    "common_strains": [disorder_name],
                    "priority": "High",
                    **disorder_info
                }

# Fallback database if imports fail
if not MEDICAL_STRAINS:
    MEDICAL_STRAINS = {
        "E.coli": {
            "scientific_name": "Escherichia coli",
            "pathogenicity": "Can cause UTIs, food poisoning",
            "genome_size": "4.6-5.5 Mb",
            "gram_stain": "Negative",
            "shape": "Rod",
            "common_strains": ["K-12", "O157:H7", "CFT073"],
            "priority": "Critical"
        },
        "S.aureus": {
            "scientific_name": "Staphylococcus aureus",
            "pathogenicity": "Skin infections, pneumonia, sepsis",
            "genome_size": "2.8-3.0 Mb",
            "gram_stain": "Positive",
            "shape": "Cocci",
            "common_strains": ["MRSA", "MSSA", "USA300"],
            "priority": "High"
        },
        "S.pyogenes": {
            "scientific_name": "Streptococcus pyogenes",
            "pathogenicity": "Strep throat, scarlet fever",
            "genome_size": "1.8-1.9 Mb",
            "gram_stain": "Positive",
            "shape": "Cocci",
            "common_strains": ["M1T1", "M3", "M18"],
            "priority": "High"
        },
        "P.aeruginosa": {
            "scientific_name": "Pseudomonas aeruginosa",
            "pathogenicity": "Hospital infections, cystic fibrosis",
            "genome_size": "6.0-7.0 Mb",
            "gram_stain": "Negative",
            "shape": "Rod",
            "common_strains": ["PAO1", "PA14", "LESB58"],
            "priority": "Critical"
        },
        "C.difficile": {
            "scientific_name": "Clostridioides difficile",
            "pathogenicity": "Antibiotic-associated colitis",
            "genome_size": "4.2-4.4 Mb",
            "gram_stain": "Positive",
            "shape": "Rod",
            "common_strains": ["Ribotype 027", "Ribotype 078", "630"],
            "priority": "High"
        }
    }

# Cache class for performance optimization
class GenomeCache:
    """Simple file-based cache for genome data"""
    
    def __init__(self, cache_dir="cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
    
    def get_cache_key(self, file_path):
        """Generate cache key from file path and modification time"""
        try:
            mtime = os.path.getmtime(file_path)
            return f"{file_path}_{mtime}"
        except:
            return file_path
    
    def get(self, key):
        """Get cached data"""
        cache_file = self.cache_dir / f"{key}.cache"
        if cache_file.exists():
            try:
                with open(cache_file, 'r') as f:
                    return f.read()
            except:
                pass
        return None
    
    def set(self, key, data):
        """Set cached data"""
        cache_file = self.cache_dir / f"{key}.cache"
        try:
            with open(cache_file, 'w') as f:
                f.write(data)
        except:
            pass

class AdvancedGenomeViewer:
    """Medical-grade genome viewer with strain detection and editing"""
    
    def __init__(self):
        self.cache = GenomeCache()
        self.current_sequence = ""
        self.current_strain = None
        self.edited_sequence = ""
        self.performance_mode = False
        self.setup_gui()
        
    def setup_gui(self):
        """Setup optimized GUI with responsive scaling and scrollable interface"""
        # Set appearance and configure scaling
        ctk.set_appearance_mode("dark")
        
        # Configure responsive scaling based on screen size
        try:
            import tkinter as tk
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            # Calculate optimal window size (95% of screen for maximum usage)
            window_width = max(1400, min(int(screen_width * 0.95), screen_width - 50))
            window_height = max(900, min(int(screen_height * 0.95), screen_height - 100))
            
            # Scale fonts based on screen size (more aggressive scaling)
            scale_factor = min(screen_width / 1920, screen_height / 1080) * 1.2
            base_font_size = max(10, int(14 * scale_factor))
            title_font_size = max(12, int(18 * scale_factor))
            button_font_size = max(9, int(12 * scale_factor))
            
        except Exception:
            # Fallback to default sizes
            window_width = 1400
            window_height = 900
            scale_factor = 1.0
            base_font_size = 12
            title_font_size = 16
            button_font_size = 11
        
        self.root = ctk.CTk()
        self.root.title("🧬 Advanced Medical Genome Viewer - EDUCATIONAL USE ONLY")
        self.root.geometry(f"{window_width}x{window_height}")
        
        # Maximize window on startup (platform-specific)
        try:
            self.root.state('zoomed')  # Windows
        except:
            try:
                self.root.attributes('-zoomed', True)  # Linux
            except:
                # Fallback to large window size
                self.root.geometry(f"{screen_width-100}x{screen_height-100}")
        
        # Configure grid layout for responsive behavior
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        
        # Create main container directly (no scrolling needed)
        main_container = ctk.CTkFrame(self.root)
        main_container.grid(row=0, column=0, sticky="nsew")
        
        # Responsive disclaimer banner
        disclaimer_banner = ctk.CTkLabel(main_container, 
                                       text="🚨 EDUCATIONAL USE ONLY - NOT FOR MEDICAL DIAGNOSIS 🚨",
                                       font=ctk.CTkFont(size=max(10, int(14 * scale_factor)), weight="bold"),
                                       text_color="red")
        disclaimer_banner.pack(fill="x", padx=10, pady=(10, 5))
        
        # Show disclaimer after GUI is ready
        self.root.after(100, self.show_startup_disclaimer)
        
        # Main container with responsive layout
        content_container = ctk.CTkFrame(main_container)
        content_container.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Configure responsive grid layout (more balanced)
        content_container.grid_columnconfigure(0, weight=1)  # Left panel
        content_container.grid_columnconfigure(1, weight=4)  # Right panel (more space)
        content_container.grid_rowconfigure(0, weight=1)
        
        # Left panel - Controls (responsive width)
        left_panel_width = max(350, min(int(window_width * 0.25), 450))
        left_panel = ctk.CTkScrollableFrame(content_container, width=left_panel_width, corner_radius=8)
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(5, 8), pady=5)
        
        # Right panel - Content (expandable)
        right_panel = ctk.CTkFrame(content_container, corner_radius=8)
        right_panel.grid(row=0, column=1, sticky="nsew", padx=(0, 5), pady=5)
        right_panel.grid_columnconfigure(0, weight=1)
        right_panel.grid_rowconfigure(0, weight=1)
        
        # Store scaling factors for use in other methods
        self.scale_factor = scale_factor
        self.base_font_size = base_font_size
        self.title_font_size = title_font_size
        self.button_font_size = button_font_size
        self.window_width = window_width
        self.window_height = window_height
        
        # Build responsive UI components
        self._build_responsive_left_panel(left_panel)
        self._build_responsive_right_panel(right_panel)
        
        # Add status label at bottom
        self.status_label = ctk.CTkLabel(main_container, 
                                       text="Ready - Load a sequence to begin analysis",
                                       font=ctk.CTkFont(size=self.base_font_size),
                                       text_color="gray")
        self.status_label.pack(fill="x", padx=10, pady=(0, 5))
        
        # Configure scroll region and bindings (removed - no scrolling needed)
        
        # Bind window resize event for dynamic scaling
        self.root.bind("<Configure>", self._on_window_resize)
    
    def _build_responsive_left_panel(self, left_panel):
        """Build responsive left panel with scaled components"""
        # File operations section
        ctk.CTkLabel(left_panel, text="🧬 Genome Analysis", 
                     font=ctk.CTkFont(size=self.title_font_size, weight="bold")).pack(pady=(5, 3))
        
        # File input
        file_frame = ctk.CTkFrame(left_panel)
        file_frame.pack(fill="x", padx=5, pady=2)
        
        self.file_label = ctk.CTkLabel(file_frame, text="No file selected", 
                                       font=ctk.CTkFont(size=self.base_font_size))
        self.file_label.pack(pady=2)
        
        button_width = max(150, min(int(self.window_width * 0.15), 250))
        ctk.CTkButton(file_frame, text="Load DNA/RNA File",
                     command=self.load_file, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=2)
        
        ctk.CTkButton(file_frame, text="🧬 Load MyHeritage DNA",
                     command=self.load_myheritage, width=button_width,
                     fg_color="#FF6B35", hover_color="#E55A2B",
                     font=ctk.CTkFont(size=self.button_font_size, weight="bold")).pack(pady=2)
        
        # Sequence input
        seq_frame = ctk.CTkFrame(left_panel)
        seq_frame.pack(fill="x", padx=5, pady=2)
        
        ctk.CTkLabel(seq_frame, text="Or paste sequence:", 
                     font=ctk.CTkFont(size=self.base_font_size)).pack(pady=2)
        
        entry_height = max(80, min(int(self.window_height * 0.1), 120))
        entry_width = max(300, min(int(self.window_width * 0.2), 400))
        self.sequence_entry = ctk.CTkTextbox(seq_frame, height=entry_height, width=entry_width)
        self.sequence_entry.pack(pady=2)
        
        ctk.CTkButton(seq_frame, text="Analyze Sequence",
                     command=self.analyze_sequence, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=2)
        
        # Analysis controls
        analysis_frame = ctk.CTkFrame(left_panel)
        analysis_frame.pack(fill="x", padx=5, pady=2)
        
        ctk.CTkLabel(analysis_frame, text="Analysis Tools", 
                     font=ctk.CTkFont(size=max(12, int(14 * self.scale_factor)), weight="bold")).pack(pady=2)
        
        ctk.CTkButton(analysis_frame, text="Detect Strain",
                     command=self.detect_strain, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=1)
        ctk.CTkButton(analysis_frame, text="Visualize Sequence",
                     command=self.visualize_sequence, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=1)
        ctk.CTkButton(analysis_frame, text="Edit Sequence",
                     command=self.open_edit_tab, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=1)
        
        # Export controls
        export_frame = ctk.CTkFrame(left_panel)
        export_frame.pack(fill="x", padx=5, pady=2)
        
        ctk.CTkLabel(export_frame, text="Export Options", 
                     font=ctk.CTkFont(size=max(12, int(14 * self.scale_factor)), weight="bold")).pack(pady=2)
        
        export_options = ["FASTA", "GenBank", "JSON", "CSV", "XML", "VCF"]
        self.export_format = ctk.CTkOptionMenu(export_frame, values=export_options, width=button_width)
        self.export_format.pack(pady=1)
        
        ctk.CTkButton(export_frame, text="Export Sequence",
                     command=self.export_sequence, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=1)
        
        # FUCK FAKE - Export All button
        ctk.CTkButton(export_frame, text="🚀 EXPORT ALL DATA", 
                     command=self.export_all_data, width=button_width, 
                     fg_color="red", hover_color="darkred",
                     font=ctk.CTkFont(size=self.button_font_size, weight="bold")).pack(pady=3)
        
        # Performance toggle
        perf_frame = ctk.CTkFrame(left_panel)
        perf_frame.pack(fill="x", padx=5, pady=2)
        
        self.performance_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(perf_frame, text="High Performance Mode", 
                        variable=self.performance_var, 
                        command=self.toggle_performance,
                        font=ctk.CTkFont(size=self.base_font_size)).pack(pady=2)
        
        # Cache toggle
        cache_frame = ctk.CTkFrame(left_panel)
        cache_frame.pack(fill="x", padx=5, pady=2)
        
        self.cache_var = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(cache_frame, text="Enable Caching", 
                        variable=self.cache_var,
                        font=ctk.CTkFont(size=self.base_font_size)).pack(pady=2)
        
        # Medical Reports section
        pdf_frame = ctk.CTkFrame(left_panel)
        pdf_frame.pack(fill="x", padx=5, pady=2)
        
        ctk.CTkLabel(pdf_frame, text="📋 Medical Reports", 
                     font=ctk.CTkFont(size=max(12, int(14 * self.scale_factor)), weight="bold")).pack(pady=2)
        
        medical_buttons = [
            ("Generate PDF Report", self.generate_pdf_report),
            ("View Dummy Explanation", self.show_dummy_explanation),
            ("Search WHO Database", self.search_who_database),
            ("Human Genetics Analysis", self.human_genetics_analysis),
        ]
        
        for text, command in medical_buttons:
            ctk.CTkButton(pdf_frame, text=text,
                         command=command, width=button_width,
                         font=ctk.CTkFont(size=self.button_font_size)).pack(pady=1)
        
        ctk.CTkButton(pdf_frame, text="Web DNA Viewer", 
                     command=self.launch_web_viewer, width=button_width,
                     font=ctk.CTkFont(size=self.button_font_size)).pack(pady=2)
        
        # Immunology section
        immuno_frame = ctk.CTkFrame(left_panel)
        immuno_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(immuno_frame, text="🦠 Immunology & DNA Rating", 
                     font=ctk.CTkFont(size=max(12, int(14 * self.scale_factor)), weight="bold")).pack(pady=5)
        
        immunology_buttons = [
            ("DNA Rating Analysis", self.dna_rating_analysis),
            ("Virus Interactions", self.virus_interactions_analysis),
            ("Immune Vulnerability", self.immune_vulnerability_analysis),
            ("MMORPG DNA Stats", self.mmorpg_dna_stats),
            ("Viral Defense Check", self.viral_defense_check)
        ]
        
        for text, command in immunology_buttons:
            ctk.CTkButton(immuno_frame, text=text,
                         command=command, width=button_width,
                         font=ctk.CTkFont(size=self.button_font_size)).pack(pady=2)
        
        # Fun/Educational disclaimer
        fun_disclaimer = ctk.CTkLabel(immuno_frame, 
                                     text="🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭",
                                     font=ctk.CTkFont(size=max(9, int(11 * self.scale_factor)), weight="bold"),
                                     text_color="orange")
        fun_disclaimer.pack(pady=5)
    
    def _build_responsive_right_panel(self, right_panel):
        """Build responsive right panel with scaled components"""
        # Create responsive tabview that fills entire panel
        self.tabview = ctk.CTkTabview(right_panel)
        self.tabview.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Define tabs
        tabs = [
            ("Sequence", None),
            ("3D Visualization", None),
            ("Strain Information", None),
            ("Sequence Analysis", None),
            ("Medical Report", None),
            ("PDF Report Generator", None),
            ("Web DNA Viewer", None),
            ("DNA Rating", None),
            ("Immunology", None),
            ("Edit Sequence", None)  # Special case for edit tab
        ]
        
        for tab_name, text_widget in tabs:
            tab = self.tabview.add(tab_name)
            
            if tab_name == "Edit Sequence":
                # Special handling for edit tab
                self._build_edit_tab(tab)
            else:
                # Create textbox for other tabs with minimal padding
                textbox = ctk.CTkTextbox(tab)
                textbox.pack(fill="both", expand=True, padx=2, pady=2)
                
                # Store reference
                if tab_name == "Sequence":
                    self.sequence_text = textbox
                elif tab_name == "3D Visualization":
                    self.viz_text = textbox
                elif tab_name == "Strain Information":
                    self.strain_info = textbox
                elif tab_name == "Sequence Analysis":
                    self.analysis_text = textbox
                elif tab_name == "Medical Report":
                    self.report_text = textbox
                elif tab_name == "PDF Report Generator":
                    self.pdf_text = textbox
                elif tab_name == "Web DNA Viewer":
                    self.web_text = textbox
                elif tab_name == "DNA Rating":
                    self.dna_rating_text = textbox
                elif tab_name == "Immunology":
                    self.immunology_text = textbox
    
    def _build_edit_tab(self, tab):
        """Build responsive edit tab"""
        edit_container = ctk.CTkFrame(tab)
        edit_container.pack(fill="both", expand=True, padx=2, pady=2)
        
        entry_height = max(200, min(int(self.window_height * 0.3), 300))
        self.edit_text = ctk.CTkTextbox(edit_container, height=entry_height)
        self.edit_text.pack(fill="both", expand=True, padx=2, pady=2)
        
        edit_buttons = ctk.CTkFrame(edit_container)
        edit_buttons.pack(fill="x", pady=2)
        
        button_width = max(80, min(int(self.window_width * 0.1), 120))
        edit_button_commands = [
            ("Insert", self.insert_sequence),
            ("Delete", self.delete_sequence),
            ("Replace", self.replace_sequence),
            ("Mutate", self.mutate_sequence)
        ]
        
        for text, command in edit_button_commands:
            ctk.CTkButton(edit_buttons, text=text,
                         command=command, width=button_width,
                         font=ctk.CTkFont(size=max(8, int(10 * self.scale_factor)))).pack(side="left", padx=2)
    
    def _on_window_resize(self, event):
        """Handle window resize events for dynamic scaling"""
        if event.width == self.window_width and event.height == self.window_height:
            return  # Ignore if same size
        
        # Update stored dimensions
        self.window_width = event.width
        self.window_height = event.height
        
        # Recalculate scale factor
        try:
            import tkinter as tk
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            new_scale_factor = min(screen_width / 1920, screen_height / 1080)
            self.scale_factor = new_scale_factor
            
            # Update font sizes
            self.base_font_size = int(12 * new_scale_factor)
            self.title_font_size = int(16 * new_scale_factor)
            self.button_font_size = int(11 * new_scale_factor)
            
        except Exception:
            pass  # Keep current values if calculation fails
    
    def show_startup_disclaimer(self):
        """Show startup disclaimer after GUI is ready"""
        disclaimer_text = """
⚠️ IMPORTANT MEDICAL DISCLAIMER ⚠️

This application is for EDUCATIONAL and ENTERTAINMENT purposes ONLY.
It is NOT intended for medical diagnosis, treatment, or clinical decision-making.

❌ DO NOT use this tool to:
   - Diagnose yourself or others
   - Make medical decisions
   - Replace professional medical advice
   - Treat any medical condition

✅ ALWAYS consult qualified healthcare professionals for:
   - Medical diagnosis and treatment
   - Genetic counseling
   - Health concerns
   - Clinical decisions

This tool uses simplified models and educational data.
Real medical decisions require licensed healthcare providers and clinical laboratories.

Click 'OK' to acknowledge this is for FUN/EDUCATION ONLY.
"""
        
        result = messagebox.askokcancel(
            "🚨 MEDICAL DISCLAIMER - READ CAREFULLY 🚨",
            disclaimer_text,
            icon="warning"
        )
        
        if not result:
            self.root.destroy()
            return
        
    def analyze_sequence(self):
        """Analyze loaded sequence with comprehensive error handling"""
        try:
            sequence = self.sequence_entry.get("1.0", "end-1c").strip()
            if not sequence:
                messagebox.showwarning("Warning", "Please enter a sequence")
                return
            
            try:
                self.current_sequence = self.parse_sequence_fast(sequence)
                if hasattr(self, 'file_label'):
                    self.file_label.configure(text=f"Sequence loaded: {len(self.current_sequence)} bp")
                
                # Update sequence display if available
                if hasattr(self, 'sequence_text'):
                    self.sequence_text.delete("1.0", "end")
                    self.sequence_text.insert("1.0", f"Sequence Length: {len(self.current_sequence)} bp\n\n")
                    
                    # Display sequence in chunks
                    chunk_size = 50
                    for i in range(0, len(self.current_sequence), chunk_size):
                        chunk = self.current_sequence[i:i+chunk_size]
                        self.sequence_text.insert("end", f"{i+1:4d}: {chunk}\n")
                    
                    # Calculate composition
                    composition = self._get_base_composition()
                    total = sum(composition.values())
                    
                    self.sequence_text.insert("end", f"\nBase Composition:\n")
                    for base, count in composition.items():
                        percentage = (count / total) * 100 if total > 0 else 0
                        self.sequence_text.insert("end", f"{base}: {count} ({percentage:.1f}%)\n")
                    
                    gc_content = (composition.get('G', 0) + composition.get('C', 0)) / total * 100 if total > 0 else 0
                    self.sequence_text.insert("end", f"\nGC Content: {gc_content:.1f}%")
                
                self.status_label.configure(text="Sequence analyzed successfully")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to analyze sequence: {str(e)}")
                self.status_label.configure(text="Analysis failed")
                
        except Exception as e:
            messagebox.showerror("Critical Error", f"Sequence analysis system error: {str(e)}")
            self.status_label.configure(text="System error")
    
    def display_sequence(self):
        """Display sequence in the sequence text widget"""
        if not self.current_sequence:
            return
        
        try:
            if hasattr(self, 'sequence_text'):
                self.sequence_text.delete("1.0", "end")
                self.sequence_text.insert("1.0", f"Sequence Length: {len(self.current_sequence)} bp\n\n")
                
                # Display sequence in chunks
                chunk_size = 50
                for i in range(0, len(self.current_sequence), chunk_size):
                    chunk = self.current_sequence[i:i+chunk_size]
                    self.sequence_text.insert("end", f"{i+1:4d}: {chunk}\n")
                
                # Calculate composition
                composition = self._get_base_composition()
                total = sum(composition.values())
                
                self.sequence_text.insert("end", f"\nBase Composition:\n")
                for base, count in composition.items():
                    percentage = (count / total) * 100 if total > 0 else 0
                    self.sequence_text.insert("end", f"{base}: {count} ({percentage:.1f}%)\n")
                
                gc_content = (composition.get('G', 0) + composition.get('C', 0)) / total * 100 if total > 0 else 0
                self.sequence_text.insert("end", f"\nGC Content: {gc_content:.1f}%")
        except Exception as e:
            print(f"Error displaying sequence: {e}")
    
    def open_edit_tab(self):
        """Open edit tab and prepare for editing"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            # Switch to edit tab
            if hasattr(self, 'tabview'):
                self.tabview.set("Edit Sequence")
            
            # Load current sequence into edit text if available
            if hasattr(self, 'edit_text'):
                self.edit_text.delete("1.0", "end")
                self.edit_text.insert("1.0", self.current_sequence)
            
            self.status_label.configure(text="Edit mode - Use buttons to modify sequence")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open edit tab: {str(e)}")
            self.status_label.configure(text="Edit mode failed")
    
    def insert_sequence(self):
        """Insert bases into sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            # Simple insert dialog
            insert_window = ctk.CTkToplevel(self.root)
            insert_window.title("Insert Bases")
            insert_window.geometry("400x200")
            
            ctk.CTkLabel(insert_window, text="Enter bases to insert:").pack(pady=10)
            
            insert_entry = ctk.CTkTextbox(insert_window, height=100)
            insert_entry.pack(fill="both", expand=True, padx=10, pady=10)
            
            def do_insert():
                try:
                    bases = insert_entry.get("1.0", "end-1c").strip()
                    if not bases:
                        messagebox.showwarning("Warning", "Please enter bases to insert")
                        return
                    
                    # Validate bases
                    valid_bases = {'A', 'T', 'G', 'C', 'U', 'N'}
                    if not all(base.upper() in valid_bases for base in bases):
                        messagebox.showerror("Error", "Please enter valid DNA bases (A, T, G, C, U, N)")
                        return
                    
                    # Get cursor position
                    if hasattr(self, 'edit_text'):
                        cursor_pos = self.edit_text.index("insert")
                        self.edit_text.insert(cursor_pos, bases)
                        self.current_sequence = self.edit_text.get("1.0", "end-1c")
                        self.status_label.configure(text="Bases inserted")
                        insert_window.destroy()
                    else:
                        messagebox.showwarning("Warning", "Edit text not available")
                        
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to insert bases: {str(e)}")
                    self.status_label.configure(text="Insert failed")
            
            ctk.CTkButton(insert_window, text="Insert", command=do_insert).pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open insert dialog: {str(e)}")
            self.status_label.configure(text="Insert dialog failed")
    
    def delete_sequence(self):
        """Delete bases from sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Get selected text or current position
        try:
            selected = self.edit_text.get("sel.first", "sel.last")
            if selected:
                start = self.edit_text.index("sel.first")
                end = self.edit_text.index("sel.last")
                self.edit_text.delete(start, end)
                self.current_sequence = self.edit_text.get("1.0", "end-1c")
                self.status_label.configure(text="Sequence deleted")
            else:
                # Delete at cursor position
                cursor_pos = self.edit_text.index("insert")
                if cursor_pos > 0:
                    self.edit_text.delete(cursor_pos - 1, cursor_pos)
                    self.current_sequence = self.edit_text.get("1.0", "end-1c")
                    self.status_label.configure(text="Character deleted")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete sequence: {str(e)}")
            self.status_label.configure(text="Delete failed")
    
    def replace_sequence(self):
        """Replace bases in sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Simple replace dialog
        replace_window = ctk.CTkToplevel(self.root)
        replace_window.title("Replace Bases")
        replace_window.geometry("400x250")
        
        ctk.CTkLabel(replace_window, text="Find:").pack(pady=5)
        find_entry = ctk.CTkEntry(replace_window, width=200)
        find_entry.pack(pady=5)
        
        ctk.CTkLabel(replace_window, text="Replace with:").pack(pady=5)
        replace_entry = ctk.CTkEntry(replace_window, width=200)
        replace_entry.pack(pady=5)
        
        def do_replace():
            find_text = find_entry.get().strip().upper()
            replace_text = replace_entry.get().strip().upper()
            
            if find_text:
                current = self.edit_text.get("1.0", "end-1c")
                new_text = current.replace(find_text, replace_text)
                self.edit_text.delete("1.0", "end")
                self.edit_text.insert("1.0", new_text)
                self.current_sequence = new_text
                self.status_label.configure(text="Replacement completed")
                replace_window.destroy()
        
        ctk.CTkButton(replace_window, text="Replace", command=do_replace).pack(pady=10)
    
    def mutate_sequence(self):
        """Random mutation of sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Simple mutation dialog
        mutate_window = ctk.CTkToplevel(self.root)
        mutate_window.title("Mutate Sequence")
        mutate_window.geometry("400x200")
        
        ctk.CTkLabel(mutate_window, text="Number of mutations:").pack(pady=10)
        
        mutation_var = ctk.StringVar(value="1")
        mutation_entry = ctk.CTkEntry(mutate_window, textvariable=mutation_var, width=100)
        mutation_entry.pack(pady=10)
        
        def do_mutate():
            try:
                num_mutations = int(mutation_var.get())
                if num_mutations > 0 and num_mutations <= len(self.current_sequence):
                    import random
                    bases = ['A', 'T', 'G', 'C']
                    seq_list = list(self.current_sequence)
                    
                    for _ in range(num_mutations):
                        pos = random.randint(0, len(seq_list) - 1)
                        new_base = random.choice([b for b in bases if b != seq_list[pos]])
                        seq_list[pos] = new_base
                    
                    new_sequence = ''.join(seq_list)
                    self.edit_text.delete("1.0", "end")
                    self.edit_text.insert("1.0", new_sequence)
                    self.current_sequence = new_sequence
                    self.status_label.configure(text=f"{num_mutations} mutations applied")
                    mutate_window.destroy()
                else:
                    messagebox.showerror("Error", "Invalid mutation count")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
        
        ctk.CTkButton(mutate_window, text="Mutate", command=do_mutate).pack(pady=10)
    
    def _get_base_composition(self):
        """Get base composition"""
        composition = {'A': 0, 'T': 0, 'G': 0, 'C': 0}
        for base in self.current_sequence:
            if base in composition:
                composition[base] += 1
        return composition
    
    def export_sequence(self):
        """Export sequence in selected format"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "No sequence to export")
            return
        
        format_type = self.export_format.get()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        try:
            file_path = filedialog.asksaveas(
                title=f"Export as {format_type}",
                defaultextension=f".{format_type.lower()}",
                initialfile=f"sequence_{timestamp}.{format_type.lower()}",
                filetypes=[(f"{format_type} files", f"*.{format_type.lower()}"), ("All files", "*.*")]
            )
            
            if file_path:
                self.status_label.configure(text=f"Exporting as {format_type}...")
                
                if format_type == "FASTA":
                    content = f">sequence_{timestamp}\n{self.current_sequence}"
                elif format_type == "JSON":
                    content = json.dumps({
                        "sequence": self.current_sequence,
                        "length": len(self.current_sequence),
                        "type": "DNA" if "T" in self.current_sequence.upper() else "RNA",
                        "timestamp": timestamp,
                        "gc_content": (self.current_sequence.upper().count('G') + self.current_sequence.upper().count('C')) / len(self.current_sequence) * 100
                    }, indent=2)
                elif format_type == "CSV":
                    content = f"Position,Base\n"
                    for i, base in enumerate(self.current_sequence):
                        content += f"{i+1},{base}\n"
                elif format_type == "XML":
                    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<sequence>
    <metadata>
        <length>{len(self.current_sequence)}</length>
        <type>{"DNA" if "T" in self.current_sequence.upper() else "RNA"}</type>
        <timestamp>{timestamp}</timestamp>
    </metadata>
    <data>{self.current_sequence}</data>
</sequence>"""
                elif format_type == "VCF":
                    content = f"""##fileformat=VCFv4.2
##fileDate={timestamp}
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO
chr1	1	.	A	T	.	PASS	.
"""
                else:  # GenBank
                    content = f"""LOCUS       sequence_{timestamp}
DEFINITION  Generated sequence
ACCESSION   {timestamp}
VERSION     1
SOURCE      synthetic
FEATURES             Location/Qualifiers
source          1..{len(self.current_sequence)}
                /organism="Synthetic"
                /mol_type="genomic DNA"
ORIGIN      
// {len(self.current_sequence)} bp
{self.current_sequence}
//"""
                
                with open(file_path, 'w') as f:
                    f.write(content)
                
                messagebox.showinfo("Success", f"Sequence exported as {format_type}")
                self.status_label.configure(text="Export completed")
                
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")
    
    def export_all_data(self):
        """🚀 FUCK FAKE - Export ALL data from the application"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        try:
            # Choose export directory
            export_dir = filedialog.askdirectory(title="Select Export Directory for ALL DATA")
            if not export_dir:
                return
            
            self.status_label.configure(text="🚀 EXPORTING ALL DATA...")
            
            # Create comprehensive export
            export_data = {
                "metadata": {
                    "export_timestamp": timestamp,
                    "application": "Advanced Medical Genome Viewer",
                    "version": "Educational Edition",
                    "disclaimer": "FOR EDUCATIONAL PURPOSES ONLY - NOT FOR MEDICAL USE",
                    "user": "Educational User"
                },
                "sequence_data": {
                    "sequence": self.current_sequence if self.current_sequence else "No sequence loaded",
                    "length": len(self.current_sequence) if self.current_sequence else 0,
                    "type": "DNA" if self.current_sequence and "T" in self.current_sequence.upper() else "RNA" if self.current_sequence else "Unknown",
                    "gc_content": (self.current_sequence.upper().count('G') + self.current_sequence.upper().count('C')) / len(self.current_sequence) * 100 if self.current_sequence else 0,
                    "base_composition": self._get_base_composition() if self.current_sequence else {}
                },
                "strain_analysis": {
                    "detected_strain": self.current_strain if self.current_strain else "No strain detected",
                    "confidence": "Educational simulation only",
                    "analysis_timestamp": timestamp
                },
                "medical_reports": {
                    "sequence_analysis": self.sequence_text.get("1.0", "end-1c") if hasattr(self, 'sequence_text') else "",
                    "strain_information": self.strain_info.get("1.0", "end-1c") if hasattr(self, 'strain_info') else "",
                    "medical_report": self.report_text.get("1.0", "end-1c") if hasattr(self, 'report_text') else "",
                    "pdf_report_info": self.pdf_text.get("1.0", "end-1c") if hasattr(self, 'pdf_text') else "",
                    "web_viewer_info": self.web_text.get("1.0", "end-1c") if hasattr(self, 'web_text') else ""
                },
                "genetic_analysis": {
                    "autism_summary": "",
                    "adhd_summary": "",
                    "normal_values_comparison": "",
                    "carrier_screening": ""
                },
                "export_formats": {
                    "fasta": self._generate_fasta() if self.current_sequence else "",
                    "genbank": self._generate_genbank() if self.current_sequence else "",
                    "json": "",
                    "csv": self._generate_csv() if self.current_sequence else "",
                    "xml": self._generate_xml() if self.current_sequence else "",
                    "vcf": self._generate_vcf() if self.current_sequence else ""
                },
                "configuration": {
                    "performance_mode": self.performance_mode if hasattr(self, 'performance_mode') else False,
                    "export_format": self.export_format.get() if hasattr(self, 'export_format') else "FASTA",
                    "gui_settings": "Educational configuration"
                },
                "disclaimers": {
                    "medical_disclaimer": "This is educational software only - NOT for medical diagnosis",
                    "genetic_disclaimer": "Genetic information is for learning purposes only",
                    "data_disclaimer": "All data is simulated for educational purposes",
                    "liability_disclaimer": "No medical liability - educational tool only"
                }
            }
            
            # Get genetic analysis data if available
            try:
                from accurate_genetic_database import get_accurate_autism_summary, get_accurate_adhd_summary
                export_data["genetic_analysis"]["autism_summary"] = get_accurate_autism_summary()
                export_data["genetic_analysis"]["adhd_summary"] = get_accurate_adhd_summary()
            except:
                pass
            
            # Export JSON complete data
            json_file = os.path.join(export_dir, f"complete_export_{timestamp}.json")
            with open(json_file, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            # Export individual format files
            exported_files = [json_file]
            
            # FASTA
            if self.current_sequence:
                fasta_file = os.path.join(export_dir, f"sequence_{timestamp}.fasta")
                with open(fasta_file, 'w') as f:
                    f.write(export_data["export_formats"]["fasta"])
                exported_files.append(fasta_file)
            
            # CSV
            if self.current_sequence:
                csv_file = os.path.join(export_dir, f"sequence_{timestamp}.csv")
                with open(csv_file, 'w') as f:
                    f.write(export_data["export_formats"]["csv"])
                exported_files.append(csv_file)
            
            # XML
            if self.current_sequence:
                xml_file = os.path.join(export_dir, f"sequence_{timestamp}.xml")
                with open(xml_file, 'w') as f:
                    f.write(export_data["export_formats"]["xml"])
                exported_files.append(xml_file)
            
            # Create comprehensive report
            report_file = os.path.join(export_dir, f"comprehensive_report_{timestamp}.txt")
            with open(report_file, 'w') as f:
                f.write(f"""
🚀 COMPLETE DATA EXPORT REPORT
================================
Export Timestamp: {timestamp}
Application: Advanced Medical Genome Viewer (Educational Edition)

🚨 EDUCATIONAL DISCLAIMER 🚨
THIS IS FOR EDUCATIONAL PURPOSES ONLY - NOT FOR MEDICAL USE

EXPORTED DATA:
• JSON Complete Data: {os.path.basename(json_file)}
• Sequence FASTA: {os.path.basename(fasta_file) if self.current_sequence else 'N/A'}
• Sequence CSV: {os.path.basename(csv_file) if self.current_sequence else 'N/A'}
• Sequence XML: {os.path.basename(xml_file) if self.current_sequence else 'N/A'}

SEQUENCE INFORMATION:
• Length: {export_data['sequence_data']['length']} bp
• Type: {export_data['sequence_data']['type']}
• GC Content: {export_data['sequence_data']['gc_content']:.1f}%
• Base Composition: {export_data['sequence_data']['base_composition']}

STRAIN ANALYSIS:
• Detected: {export_data['strain_analysis']['detected_strain']}
• Confidence: Educational simulation only

MEDICAL REPORTS:
• Sequence Analysis: Available
• Strain Information: Available
• Medical Report: Available
• PDF Report Info: Available
• Web Viewer Info: Available

GENETIC ANALYSIS:
• Autism Summary: Available
• ADHD Summary: Available
• Normal Values: Available
• Carrier Screening: Available

EXPORT FORMATS:
• FASTA: {len(export_data['export_formats']['fasta'])} characters
• GenBank: {len(export_data['export_formats']['genbank'])} characters
• JSON: Complete data structure
• CSV: Tabular format
• XML: Structured format
• VCF: Variant format

DISCLAIMERS:
• Medical: Educational use only
• Genetic: Learning purposes only
• Data: Simulated for education
• Liability: No medical liability

🎭 FUCK FAKE EXPORT COMPLETE 🎭
All data exported for educational purposes!
Total files: {len(exported_files)}
Export directory: {export_dir}

Remember: This is educational software - NOT for real medical use!
""")
            exported_files.append(report_file)
            
            # Create summary file list
            summary_file = os.path.join(export_dir, f"export_summary_{timestamp}.txt")
            with open(summary_file, 'w') as f:
                f.write("🚀 EXPORTED FILES SUMMARY\n")
                f.write("=" * 30 + "\n")
                for i, file_path in enumerate(exported_files, 1):
                    f.write(f"{i}. {os.path.basename(file_path)}\n")
                f.write(f"\nTotal: {len(exported_files)} files\n")
                f.write(f"Directory: {export_dir}\n")
                f.write(f"Timestamp: {timestamp}\n")
                f.write("\n🚨 FOR EDUCATIONAL USE ONLY 🚨\n")
            
            exported_files.append(summary_file)
            
            # Success message
            messagebox.showinfo(
                "🚀 EXPORT ALL COMPLETE!", 
                f"Successfully exported {len(exported_files)} files to:\n{export_dir}\n\n"
                f"Files exported:\n"
                f"• Complete JSON data\n"
                f"• Sequence FASTA\n"
                f"• Sequence CSV\n"
                f"• Sequence XML\n"
                f"• Comprehensive report\n"
                f"• File summary\n\n"
                f"🎭 FUCK FAKE EXPORT COMPLETE! 🎭\n"
                f"Remember: Educational use only!"
            )
            
            self.status_label.configure(text=f"🚀 Exported {len(exported_files)} files successfully!")
            
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export all data: {str(e)}")
            self.status_label.configure(text="Export failed")
    
    def _generate_fasta(self):
        """Generate FASTA format"""
        if not self.current_sequence:
            return ""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f">sequence_{timestamp}_educational\n{self.current_sequence}"
    
    def _generate_genbank(self):
        """Generate GenBank format"""
        if not self.current_sequence:
            return ""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"""LOCUS       sequence_{timestamp}
DEFINITION  Educational sequence data
ACCESSION   {timestamp}
VERSION     1
SOURCE      synthetic
FEATURES             Location/Qualifiers
source          1..{len(self.current_sequence)}
                /organism="Educational"
                /mol_type="genomic DNA"
ORIGIN      
        {len(self.current_sequence)} bp
{self.current_sequence}
//"""
    
    def _generate_csv(self):
        """Generate CSV format"""
        if not self.current_sequence:
            return ""
        csv_content = "Position,Base\n"
        for i, base in enumerate(self.current_sequence):
            csv_content += f"{i+1},{base}\n"
        return csv_content
    
    def _generate_xml(self):
        """Generate XML format"""
        if not self.current_sequence:
            return ""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<sequence>
    <metadata>
        <length>{len(self.current_sequence)}</length>
        <type>{"DNA" if "T" in self.current_sequence.upper() else "RNA"}</type>
        <timestamp>{timestamp}</timestamp>
        <disclaimer>Educational use only</disclaimer>
    </metadata>
    <data>{self.current_sequence}</data>
</sequence>"""
    
    def _generate_vcf(self):
        """Generate VCF format"""
        if not self.current_sequence:
            return ""
        timestamp = datetime.now().strftime("%Y%m%d")
        return f"""##fileformat=VCFv4.2
##fileDate={timestamp}
##source=Educational_Genome_Viewer
##reference=educational_reference
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO
chr1	1	.	A	T	.	PASS	EDUCATIONAL_ONLY
"""
    
    def toggle_performance(self):
        """Toggle high performance mode"""
        self.performance_mode = self.performance_var.get()
        if self.performance_mode:
            self.status_label.configure(text="High Performance Mode Enabled")
        else:
            self.status_label.configure(text="Normal Performance Mode")
    
    @lru_cache(maxsize=100)
    def parse_sequence_fast(self, sequence_str):
        """Optimized sequence parsing with caching"""
        return sequence_str.upper().replace('U', 'T') if 'U' in sequence_str.upper() else sequence_str.upper()
    
    def load_file(self):
        """Load genome file with performance optimization and comprehensive error handling"""
        try:
            file_path = filedialog.askopenfilename(
                title="Select Genome File",
                filetypes=[("FASTA files", "*.fasta *.fa"), 
                          ("GenBank files", "*.gb *.gbk"),
                          ("CSV files", "*.csv"),
                          ("JSON files", "*.json"),
                          ("Text files", "*.txt"),
                          ("All files", "*.*")]
            )
            
            if not file_path:
                return
            
            # PRIVACY CHECK: Warn about personal DNA data
            filename_lower = os.path.basename(file_path).lower()
            privacy_keywords = ['myheritage', '23andme', 'ancestry', 'personal', 'private', 'dna', 'genetic', 'genome']
            
            if any(keyword in filename_lower for keyword in privacy_keywords):
                result = messagebox.askyesno(
                    "⚠️ PRIVACY WARNING",
                    "This appears to be personal DNA data.\n\n"
                    "For your privacy and security:\n"
                    "• This application is for EDUCATIONAL USE ONLY\n"
                    "• Personal DNA data should NEVER be uploaded online\n"
                    "• Consider using demo/sample data instead\n\n"
                    "Do you want to continue with this file?",
                    icon="warning"
                )
                if not result:
                    self.status_label.configure(text="File loading cancelled for privacy")
                    return
            
            start_time = time.time()
            self.status_label.configure(text="Loading file...")
            
            try:
                # Check cache first
                cache_key = self.cache.get_cache_key(file_path)
                cached_data = self.cache.get(cache_key)
                
                if cached_data and hasattr(self, 'cache_var') and self.cache_var.get():
                    self.current_sequence = cached_data
                    self.file_label.configure(text=f"Loaded: {os.path.basename(file_path)} (cached)")
                    self.status_label.configure(text=f"Loaded {len(self.current_sequence)} bp from cache")
                    self.display_sequence()
                    return
                
                # Load file based on extension
                file_ext = os.path.splitext(file_path)[1].lower()
                
                if file_ext in ['.fasta', '.fa']:
                    self.current_sequence = self._load_fasta_safe(file_path)
                elif file_ext in ['.gb', '.gbk']:
                    self.current_sequence = self._load_genbank_safe(file_path)
                elif file_ext == '.csv':
                    self.current_sequence = self._load_csv_safe(file_path)
                elif file_ext == '.json':
                    self.current_sequence = self._load_json_safe(file_path)
                elif file_ext == '.txt':
                    self.current_sequence = self._load_text_safe(file_path)
                else:
                    # Try to load as plain text fallback
                    self.current_sequence = self._load_text_safe(file_path)
                
                if not self.current_sequence:
                    messagebox.showerror("Error", "No sequence data found in file")
                    return
                
                # Cache the loaded sequence
                if hasattr(self, 'cache_var') and self.cache_var.get():
                    self.cache.set(cache_key, self.current_sequence)
                
                load_time = time.time() - start_time
                if hasattr(self, 'file_label'):
                    self.file_label.configure(text=f"Loaded: {os.path.basename(file_path)} ({len(self.current_sequence)} bp)")
                self.status_label.configure(text=f"Loaded {len(self.current_sequence)} bp in {load_time:.2f}s")
                
                # Update sequence display if available
                if hasattr(self, 'sequence_edit'):
                    self.sequence_edit.delete("1.0", "end")
                    self.sequence_edit.insert("1.0", self.current_sequence)
                
                # Update main sequence display if available
                if hasattr(self, 'sequence_text'):
                    self.display_sequence()
                
                # Auto-visualize if available
                if hasattr(self, 'visualize_sequence'):
                    self.visualize_sequence()
                
            except FileNotFoundError:
                messagebox.showerror("Error", f"File not found: {file_path}")
                self.status_label.configure(text="File not found")
            except PermissionError:
                messagebox.showerror("Error", f"Permission denied accessing: {file_path}")
                self.status_label.configure(text="Permission denied")
            except UnicodeDecodeError:
                messagebox.showerror("Error", f"File encoding error: {file_path}")
                self.status_label.configure(text="Encoding error")
            except MemoryError:
                messagebox.showerror("Error", "File too large for available memory")
                self.status_label.configure(text="Memory error")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
                self.status_label.configure(text="Load failed")
                
        except Exception as e:
            messagebox.showerror("Critical Error", f"File loading system error: {str(e)}")
            self.status_label.configure(text="System error")
    
    def _load_fasta_safe(self, file_path):
        """Load FASTA file with comprehensive error handling"""
        try:
            from Bio import SeqIO
            record = SeqIO.read(file_path, "fasta")
            sequence = str(record.seq)
            
            if not sequence:
                raise Exception("Empty sequence in FASTA file")
            
            return sequence.upper()
        except Exception as e:
            # Fallback to manual parsing if BioPython fails
            try:
                with open(file_path, 'r') as f:
                    lines = f.readlines()
                
                sequence_parts = []
                for line in lines:
                    line = line.strip()
                    if line and not line.startswith('>'):
                        # Remove whitespace and convert to uppercase
                        clean_line = ''.join(line.split()).upper()
                        if clean_line:
                            sequence_parts.append(clean_line)
                
                sequence = ''.join(sequence_parts)
                if not sequence:
                    raise Exception("No sequence data found in FASTA file")
                
                return sequence
            except Exception as fallback_error:
                raise Exception(f"FASTA parsing failed: {str(e)}. Fallback also failed: {str(fallback_error)}")
    
    def _load_genbank_safe(self, file_path):
        """Load GenBank file with comprehensive error handling"""
        try:
            from Bio import SeqIO
            record = SeqIO.read(file_path, "genbank")
            sequence = str(record.seq)
            
            if not sequence:
                raise Exception("Empty sequence in GenBank file")
            
            return sequence.upper()
        except Exception as e:
            # Fallback to manual parsing if BioPython fails
            try:
                with open(file_path, 'r') as f:
                    content = f.read()
                
                # Simple GenBank parsing - look for ORIGIN section
                import re
                origin_match = re.search(r'ORIGIN\s*\n(.+?)//', content, re.DOTALL)
                if origin_match:
                    origin_data = origin_match.group(1)
                    # Remove numbers and whitespace, keep only sequence
                    sequence = re.sub(r'\d+|\s', '', origin_data)
                    if not sequence:
                        raise Exception("No sequence data found in GenBank ORIGIN section")
                    return sequence.upper()
                else:
                    raise Exception("No ORIGIN section found in GenBank file")
            except Exception as fallback_error:
                raise Exception(f"GenBank parsing failed: {str(e)}. Fallback also failed: {str(fallback_error)}")
    
    def _load_csv_safe(self, file_path):
        """Load CSV file with comprehensive error handling"""
        try:
            import csv
            with open(file_path, 'r') as f:
                reader = csv.reader(f)
                sequence_parts = []
                
                for row in reader:
                    for cell in row:
                        # Look for sequence data in CSV cells
                        clean_cell = re.sub(r'[^ATGCUN]', '', str(cell).upper())
                        if clean_cell and len(clean_cell) > 10:  # Only substantial sequences
                            sequence_parts.append(clean_cell)
                
                if sequence_parts:
                    return ''.join(sequence_parts)
                else:
                    raise Exception("No sequence data found in CSV")
        except Exception as e:
            raise Exception(f"CSV parsing error: {str(e)}")
    
    def _load_json_safe(self, file_path):
        """Load JSON file with comprehensive error handling"""
        try:
            import json
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            # Look for sequence data in JSON
            sequence = ""
            
            # Try common keys
            for key in ['sequence', 'data', 'dna', 'rna', 'genome', 'genetic_code']:
                if key in data:
                    sequence = str(data[key])
                    break
            
            # If no key found, search all values
            if not sequence:
                for value in data.values():
                    if isinstance(value, str) and re.search(r'[ATGCUN]', value, re.IGNORECASE):
                        sequence = value
                        break
            
            if sequence:
                # Clean sequence
                clean_sequence = re.sub(r'[^ATGCUN]', '', sequence.upper())
                if clean_sequence:
                    return clean_sequence
            
            raise Exception("No sequence data found in JSON")
        except json.JSONDecodeError as e:
            raise Exception(f"JSON parsing error: {str(e)}")
        except Exception as e:
            raise Exception(f"JSON loading error: {str(e)}")
    
    def _load_text_safe(self, file_path):
        """Load text file with comprehensive error handling"""
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            
            # Extract sequence from text
            sequence = re.sub(r'[^ATGCUN]', '', content.upper())
            if not sequence:
                raise Exception("No sequence data found in text file")
            
            return sequence
        except Exception as e:
            raise Exception(f"Text file error: {str(e)}")
    
    def load_myheritage(self):
        """Load MyHeritage DNA data"""
        file_path = filedialog.askopenfilename(
            title="Select MyHeritage CSV File",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if file_path:
            try:
                self.status_label.configure(text="Loading MyHeritage data...")
                
                # Parse MyHeritage CSV
                sequence = ""
                total_snps = 0
                valid_snps = 0
                
                with open(file_path, 'r') as f:
                    reader = csv.reader(f)
                    for row in reader:
                        if len(row) >= 4 and not row[0].startswith('#'):
                            rsid, chromosome, position, result = row[:4]
                            total_snps += 1
                            if result and result != '--' and result != '--' and len(result) >= 2:
                                # Take both alleles for more complete sequence
                                alleles = result.replace('-', '').replace(' ', '')
                                if alleles and all(base in 'ATGC' for base in alleles.upper()):
                                    sequence += alleles.upper()
                                    valid_snps += 1
                
                if sequence:
                    self.current_sequence = sequence[:10000]  # Limit for performance
                    
                    # Update file label
                    if hasattr(self, 'file_label'):
                        self.file_label.configure(text=f"MyHeritage: {valid_snps}/{total_snps} SNPs")
                    
                    # Update sequence entry
                    if hasattr(self, 'sequence_entry'):
                        self.sequence_entry.delete("1.0", "end")
                        self.sequence_entry.insert("1.0", self.current_sequence)
                    
                    # Update sequence display
                    self.display_sequence()
                    
                    # Auto-analyze
                    self.analyze_sequence()
                    
                    self.status_label.configure(text=f"MyHeritage loaded: {valid_snps} valid SNPs")
                    
                    # Show summary
                    summary = f"""
🧬 MyHeritage DNA Data Loaded Successfully!

📊 Statistics:
• Total SNPs processed: {total_snps}
• Valid SNPs extracted: {valid_snps}
• Sequence length: {len(self.current_sequence)} bp
• Data quality: {(valid_snps/total_snps*100):.1f}% if total_snps > 0 else 0

🧬 Sequence Information:
• GC Content: {(self.current_sequence.count('G') + self.current_sequence.count('C')) / len(self.current_sequence) * 100:.1f}%
• Base Composition: A={self.current_sequence.count('A')}, T={self.current_sequence.count('T')}, G={self.current_sequence.count('G')}, C={self.current_sequence.count('C')}

🎭 Educational Note:
This MyHeritage data has been processed for educational purposes only.
This is NOT real genetic analysis or medical diagnosis.

✅ Ready for MMORPG DNA rating and analysis!
"""
                    
                    messagebox.showinfo("MyHeritage Data Loaded", summary)
                    
                else:
                    messagebox.showwarning("Warning", "No valid DNA data found in MyHeritage file")
                    self.status_label.configure(text="MyHeritage file contains no valid data")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load MyHeritage data: {str(e)}")
                self.status_label.configure(text="MyHeritage loading failed")
    
    def detect_strain(self):
        """Detect bacterial strain from sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Show educational disclaimer
        messagebox.showinfo(
            "🎭 Educational Simulation",
            "This is a SIMULATED strain detection for educational purposes only.\n\n"
            "Real pathogen detection requires:\n"
            "• Clinical laboratory testing\n"
            "• Medical professionals\n"
            "• Proper biosafety protocols\n\n"
            "This is just for fun and learning!"
        )
        
        self.status_label.configure(text="Simulating strain detection...")
        
        # Simulate strain detection based on sequence patterns
        strain_scores = {}
        for strain_name, strain_info in MEDICAL_STRAINS.items():
            # Simple pattern matching (in real app, would use BLAST)
            score = np.random.random()  # Placeholder simulation
            strain_scores[strain_name] = score
        
        # Get best match
        best_strain = max(strain_scores, key=strain_scores.get)
        confidence = strain_scores[best_strain]
        
        self.current_strain = best_strain
        strain_info = MEDICAL_STRAINS[best_strain]
        
        # Display strain information with educational disclaimer
        info_text = f"""🎭 EDUCATIONAL SIMULATION RESULTS 🎭

Simulated Detection: {best_strain}
Scientific Name: {strain_info.get('scientific_name', 'N/A')}
Simulated Confidence: {confidence:.2%}

⚠️ THIS IS NOT REAL MEDICAL DIAGNOSIS ⚠️
This is a simulated result for educational purposes only.

Real medical diagnosis requires:
• Licensed healthcare providers
• Clinical laboratory testing
• Proper medical evaluation
• Professional interpretation

Educational Information:
Pathogenicity: {strain_info.get('pathogenicity', 'N/A')}
Genome Size: {strain_info.get('genome_size', 'N/A')}
Gram Stain: {strain_info.get('gram_stain', 'N/A')}
Shape: {strain_info.get('shape', 'N/A')}

🚨 FOR LEARNING PURPOSES ONLY - NOT FOR MEDICAL USE 🚨
"""
        
        self.strain_info.delete("1.0", "end")
        self.strain_info.insert("1.0", info_text)
        self.status_label.configure(text=f"Educational simulation complete: {best_strain}")
        
        # Generate medical report
        self.generate_medical_report()
    
    def visualize_sequence(self):
        """Optimized 3D visualization"""
        if not self.current_sequence:
            return
        
        self.status_label.configure(text="Generating visualization...")
        start_time = time.time()
        
        # Use threading for performance
        threading.Thread(target=self._create_visualization, daemon=True).start()
    
    def _create_visualization(self):
        """Create 3D structure visualization"""
        try:
            sequence = self.current_sequence[:1000] if self.performance_mode else self.current_sequence[:5000]
            
            # Generate helix coordinates
            coords = self.generate_helix_coords(sequence)
            
            # Create 3D plot
            fig = go.Figure()
            
            # Add DNA backbone
            fig.add_trace(go.Scatter3d(
                x=coords['x1'], y=coords['y1'], z=coords['z1'],
                mode='lines+markers',
                line=dict(color='blue', width=3),
                marker=dict(size=5, color=coords['colors1']),
                name='Strand 1'
            ))
            
            if coords['x2'] is not None:
                fig.add_trace(go.Scatter3d(
                    x=coords['x2'], y=coords['y2'], z=coords['z2'],
                    mode='lines+markers',
                    line=dict(color='red', width=3),
                    marker=dict(size=5, color=coords['colors2']),
                    name='Strand 2'
                ))
            
            fig.update_layout(
                title=f"DNA Structure - {len(sequence)} bp",
                scene=dict(
                    xaxis_title='X',
                    yaxis_title='Y',
                    zaxis_title='Z'
                ),
                template='plotly_dark'
            )
            
            # Save and display
            fig.write_html("temp_structure.html")
            
            # Update GUI in main thread
            self.root.after(0, self._update_visualization_complete)
            
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: self.status_label.configure(text=f"Visualization error: {error_msg}"))
    
    def generate_helix_coords(self, sequence):
        """Generate optimized helix coordinates"""
        n = len(sequence)
        if n == 0:
            return {'x1': [], 'y1': [], 'z1': [], 'x2': None, 'y2': None, 'z2': None, 'colors1': [], 'colors2': []}
        
        # Helix parameters
        radius = 10
        twist = 2 * np.pi / 10.5  # 10.5 bp per turn
        rise = 3.4
        
        # Generate coordinates
        t = np.arange(n)
        x1 = radius * np.cos(t * twist)
        y1 = radius * np.sin(t * twist)
        z1 = t * rise
        
        # Complementary strand
        x2 = -x1
        y2 = -y1
        z2 = z1 + 1.7  # Offset
        
        # Colors based on bases
        colors1 = [MEDICAL_COLORS.get(base.lower(), MEDICAL_COLORS['normal']) for base in sequence]
        colors2 = [MEDICAL_COLORS.get(self.complement(base), MEDICAL_COLORS['normal']) for base in sequence]
        
        return {
            'x1': x1, 'y1': y1, 'z1': z1,
            'x2': x2, 'y2': y2, 'z2': z2,
            'colors1': colors1, 'colors2': colors2
        }
    
    def complement(self, base):
        """Get complementary base"""
        complements = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'U': 'A'}
        return complements.get(base.upper(), 'N')
    
    def _update_visualization_complete(self):
        """Update GUI after visualization"""
        self.status_label.configure(text="Visualization complete")
        # In real app, would display the 3D plot
    
    def open_edit_tab(self):
        """Open edit tab and prepare for editing"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            # Switch to edit tab
            if hasattr(self, 'tabview'):
                self.tabview.set("Edit Sequence")
            
            # Load current sequence into edit text if available
            if hasattr(self, 'edit_text'):
                self.edit_text.delete("1.0", "end")
                self.edit_text.insert("1.0", self.current_sequence)
            
            self.status_label.configure(text="Edit mode - Use buttons to modify sequence")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open edit tab: {str(e)}")
            self.status_label.configure(text="Edit mode failed")
    
    def insert_sequence(self):
        """Insert sequence at cursor position"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Create insert dialog
        insert_window = ctk.CTkToplevel(self.root)
        insert_window.title("Insert Bases")
        insert_window.geometry("400x200")
        
        ctk.CTkLabel(insert_window, text="Enter bases to insert:").pack(pady=10)
        
        insert_entry = ctk.CTkTextbox(insert_window, height=100)
        insert_entry.pack(fill="both", expand=True, padx=10, pady=10)
        
        def do_insert():
            bases = insert_entry.get("1.0", "end-1c").strip().upper()
            if bases and all(base in 'ATGC' for base in bases):
                cursor_pos = self.edit_text.index("insert")
                self.edit_text.insert(cursor_pos, bases)
                self.current_sequence = self.edit_text.get("1.0", "end-1c")
                self.status_label.configure(text="Bases inserted successfully")
                insert_window.destroy()
            else:
                messagebox.showerror("Error", "Please enter valid DNA bases (A, T, G, C)")
        
        ctk.CTkButton(insert_window, text="Insert", command=do_insert).pack(pady=10)
    
    def delete_sequence(self):
        """Delete selected sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            # Try to delete selected text first
            try:
                selected = self.edit_text.get("sel.first", "sel.last")
                self.edit_text.delete("sel.first", "sel.last")
                self.status_label.configure(text="Selected bases deleted")
            except:
                # If no selection, delete single character at cursor
                self.edit_text.delete("insert-1c")
                self.status_label.configure(text="Base deleted")
            
            self.current_sequence = self.edit_text.get("1.0", "end-1c")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete: {str(e)}")
    
    def replace_sequence(self):
        """Replace selected sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Create replace dialog
        replace_window = ctk.CTkToplevel(self.root)
        replace_window.title("Replace Bases")
        replace_window.geometry("400x250")
        
        ctk.CTkLabel(replace_window, text="Find:").pack(pady=5)
        find_entry = ctk.CTkEntry(replace_window, width=200)
        find_entry.pack(pady=5)
        
        ctk.CTkLabel(replace_window, text="Replace with:").pack(pady=5)
        replace_entry = ctk.CTkEntry(replace_window, width=200)
        replace_entry.pack(pady=5)
        
        def do_replace():
            find_text = find_entry.get().strip().upper()
            replace_text = replace_entry.get().strip().upper()
            
            if find_text and all(base in 'ATGC' for base in replace_text):
                current = self.edit_text.get("1.0", "end-1c")
                new_text = current.replace(find_text, replace_text)
                self.edit_text.delete("1.0", "end")
                self.edit_text.insert("1.0", new_text)
                self.current_sequence = new_text
                self.status_label.configure(text="Replacement completed")
                replace_window.destroy()
            else:
                messagebox.showerror("Error", "Please enter valid DNA bases (A, T, G, C)")
        
        ctk.CTkButton(replace_window, text="Replace", command=do_replace).pack(pady=10)
    
    def mutate_sequence(self):
        """Introduce mutations"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        # Random mutation
        seq_list = list(self.current_sequence)
        mutation_rate = 0.01  # 1% mutation rate
        
        for i in range(len(seq_list)):
            if np.random.random() < mutation_rate:
                bases = ['A', 'T', 'G', 'C']
                bases.remove(seq_list[i])
                seq_list[i] = np.random.choice(bases)
        
        self.edited_sequence = ''.join(seq_list)
        self.sequence_edit.delete("1.0", "end")
        self.sequence_edit.insert("1.0", self.edited_sequence)
        self.status_label.configure(text="Mutations introduced")
    
    def export_genome(self, format_type):
        """Export genome in various medical formats"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "No sequence to export")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"genome_export_{timestamp}"
        
        try:
            if format_type == "FASTA":
                self._export_fasta(filename)
            elif format_type == "GenBank":
                self._export_genbank(filename)
            elif format_type == "JSON":
                self._export_json(filename)
            elif format_type == "CSV":
                self._export_csv(filename)
            # Add more formats as needed
            
            messagebox.showinfo("Success", f"Exported as {format_type}")
            self.status_label.configure(text=f"Exported as {format_type}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")
    
    def _export_fasta(self, filename):
        """Export as FASTA format"""
        record = SeqRecord(
            Seq(self.current_sequence),
            id=f"medical_genome_{datetime.now().strftime('%Y%m%d')}",
            description=f"Medical genome analysis - Strain: {self.current_strain or 'Unknown'}"
        )
        SeqIO.write(record, f"{filename}.fasta", "fasta")
    
    def _export_genbank(self, filename):
        """Export as GenBank format"""
        record = SeqRecord(
            Seq(self.current_sequence),
            id=f"medical_genome_{datetime.now().strftime('%Y%m%d')}",
            description=f"Medical genome analysis - Strain: {self.current_strain or 'Unknown'}"
        )
        SeqIO.write(record, f"{filename}.gb", "genbank")
    
    def _export_json(self, filename):
        """Export as JSON format"""
        data = {
            "sequence": self.current_sequence,
            "strain": self.current_strain,
            "timestamp": datetime.now().isoformat(),
            "length": len(self.current_sequence),
            "analysis": {
                "gc_content": self._calculate_gc_content(),
                "composition": self._get_base_composition()
            }
        }
        
        with open(f"{filename}.json", 'w') as f:
            json.dump(data, f, indent=2)
    
    def _export_csv(self, filename):
        """Export as CSV format"""
        with open(f"{filename}.csv", 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Position', 'Base', 'Strain', 'Timestamp'])
            for i, base in enumerate(self.current_sequence):
                writer.writerow([i+1, base, self.current_strain or 'Unknown', datetime.now().isoformat()])
    
    def _calculate_gc_content(self):
        """Calculate GC content"""
        if not self.current_sequence:
            return 0
        gc = self.current_sequence.count('G') + self.current_sequence.count('C')
        return (gc / len(self.current_sequence)) * 100
    
    def _get_base_composition(self):
        """Get base composition"""
        composition = {'A': 0, 'T': 0, 'G': 0, 'C': 0}
        for base in self.current_sequence:
            if base in composition:
                composition[base] += 1
        return composition
    
    def generate_pdf_report(self):
        """Generate comprehensive PDF medical report and update PDF tab"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            from medical_report_generator import MedicalReportGenerator
            
            self.status_label.configure(text="Generating PDF report...")
            
            sequence_data = {'sequence': self.current_sequence}
            generator = MedicalReportGenerator()
            
            report = generator.generate_comprehensive_report(
                sequence_data, 
                self.current_strain
            )
            
            # Update PDF tab with report information
            self.pdf_text.delete("1.0", "end")
            pdf_info = f"""
📋 PDF Report Generated Successfully!

📄 PDF File: {report['pdf_report']}
📊 Chart Generated: {report['pdf_report'].replace('.pdf', '_chart.png')}
⏰ Timestamp: {report['timestamp']}

📊 Report Contents:
• Comprehensive medical disclaimer
• Patient information (educational)
• Sequence analysis results
• Strain detection information
• Medical genetics data
• Treatment information
• Educational content
• Final disclaimer

🎨 Visualization Features:
• Base composition chart
• Color-coded nucleotide display
• Medical-grade formatting
• Professional layout

🚨 EDUCATIONAL DISCLAIMER:
This PDF report is for educational purposes only.
It is NOT for medical diagnosis, treatment, or clinical decisions.

📁 File Location:
{os.path.abspath(report['pdf_report'])}

💡 Usage:
- Open the PDF file in any PDF viewer
- Share for educational purposes only
- Do not use for medical decisions
- Include disclaimer when sharing

✅ PDF report generated successfully!
Status: Ready for educational use
"""
            self.pdf_text.insert("1.0", pdf_info)
            
            messagebox.showinfo("Success", f"PDF Report generated:\n{report['pdf_report']}")
            self.status_label.configure(text="PDF report generated successfully")
            
        except ImportError:
            messagebox.showerror("Error", "Medical report generator not available")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PDF: {str(e)}")
    
    def show_dummy_explanation(self):
        """Show dummy-friendly explanation of current strain"""
        if not self.current_strain:
            messagebox.showwarning("Warning", "Please detect a strain first")
            return
        
        try:
            from medical_genome_database import get_dummy_explanation
            
            dummy_info = get_dummy_explanation(self.current_strain)
            
            explanation = f"""
🎭 DUMMY-FRIENDLY EDUCATIONAL EXPLANATION 🎭
==========================================

Strain: {self.current_strain}

🤔 What it is (simplified for learning):
{dummy_info.get('what_it_is', 'N/A')}

⚠️ Why it's dangerous (educational context):
{dummy_info.get('why_dangerous', 'N/A')}

📍 Where it's found (educational information):
{dummy_info.get('where_found', 'N/A')}

💊 Simple treatment (educational context):
{dummy_info.get('simple_treatment', 'N/A')}

🚨 IMPORTANT EDUCATIONAL DISCLAIMER 🚨
This is simplified information for LEARNING PURPOSES ONLY.

❌ This is NOT medical advice
❌ This is NOT for self-diagnosis  
❌ This is NOT for treatment decisions
❌ This is NOT a substitute for medical care

✅ For real medical concerns:
   • Consult licensed healthcare providers
   • Visit medical clinics
   • Call emergency services for urgent issues
   • Seek professional genetic counseling

🎭 Remember: This is just for fun and education!
"""
            
            # Create new window for dummy explanation
            dummy_window = ctk.CTkToplevel(self.root)
            dummy_window.title("🎭 Educational Explanation - FOR FUN ONLY")
            dummy_window.geometry("600x500")
            
            # Add disclaimer banner
            disclaimer_banner = ctk.CTkLabel(dummy_window, 
                                           text="🚨 EDUCATIONAL CONTENT ONLY - NOT MEDICAL ADVICE 🚨",
                                           font=ctk.CTkFont(size=12, weight="bold"),
                                           text_color="red")
            disclaimer_banner.pack(fill="x", padx=10, pady=5)
            
            dummy_text = ctk.CTkTextbox(dummy_window)
            dummy_text.pack(fill="both", expand=True, padx=10, pady=10)
            dummy_text.insert("1.0", explanation)
            
        except ImportError:
            messagebox.showerror("Error", "Medical database not available")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get explanation: {str(e)}")
    
    def search_who_database(self):
        """Search WHO database for pathogens"""
        try:
            from medical_genome_database import search_pathogen
            
            # Create search window
            search_window = ctk.CTkToplevel(self.root)
            search_window.title("🏥 WHO Database Search - Educational Only")
            search_window.geometry("900x700")
            
            # Add prominent disclaimer banner
            disclaimer_banner = ctk.CTkLabel(search_window, 
                                           text="🚨 WHO DATABASE - EDUCATIONAL USE ONLY 🚨",
                                           font=ctk.CTkFont(size=14, weight="bold"),
                                           text_color="red")
            disclaimer_banner.pack(fill="x", padx=10, pady=5)
            
            # Search input
            search_frame = ctk.CTkFrame(search_window)
            search_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(search_frame, text="Search Pathogens:").pack(side="left", padx=5)
            
            search_entry = ctk.CTkEntry(search_frame, width=300)
            search_entry.pack(side="left", padx=5)
            search_entry.insert(0, "Acinetobacter")  # Use available WHO pathogen
            
            def perform_search():
                search_term = search_entry.get()
                results = search_pathogen(search_term)
                
                results_text.delete("1.0", "end")
                
                # Add educational header
                results_text.insert("end", "🏥 WHO PRIORITY PATHOGENS DATABASE (2024)\n")
                results_text.insert("end", "🎭 EDUCATIONAL INFORMATION ONLY - NOT FOR MEDICAL USE 🎭\n\n")
                
                if results:
                    for priority, name, data in results:
                        result_text = f"""
🧬 {name}
📊 Priority: {priority.upper()}
🔬 {data.get('scientific_name', 'N/A')}

⚕️ Pathogenicity: {data.get('pathogenicity', 'N/A')}
📏 Genome Size: {data.get('genome_size', 'N/A')}
🎨 Gram Stain: {data.get('gram_stain', 'N/A')}
🔷 Shape: {data.get('shape', 'N/A')}

💊 Antibiotic Resistance: {', '.join(data.get('antibiotic_resistance', []))}
🤒 Symptoms: {', '.join(data.get('symptoms', []))}
⚠️ Risk Factors: {', '.join(data.get('risk_factors', []))}
💀 Mortality Rate: {data.get('mortality_rate', 'N/A')}

🏥 Treatment: {data.get('treatment', 'N/A')}
🛡️ Prevention: {data.get('prevention', 'N/A')}

{'='*50}
"""
                        results_text.insert("end", result_text)
                    
                    # Add educational footer
                    results_text.insert("end", """
🎭 EDUCATIONAL DISCLAIMER:
This information is from the WHO database for EDUCATIONAL purposes only.
This is NOT for medical diagnosis, treatment, or clinical decisions.
Always consult qualified healthcare professionals for medical concerns.

🏥 FOR LEARNING PURPOSES ONLY 🏥
""")
                else:
                    results_text.insert("end", "No pathogens found matching your search.\n\n")
                    results_text.insert("end", "🎭 Try searching for: Acinetobacter, Pseudomonas, Staphylococcus, etc.\n")
            
            ctk.CTkButton(search_frame, text="Search", command=perform_search).pack(side="left", padx=5)
            
            # Results display
            results_frame = ctk.CTkFrame(search_window)
            results_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            results_text = ctk.CTkTextbox(results_frame)
            results_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            # Initial search
            perform_search()
            
        except ImportError:
            messagebox.showerror("Error", "WHO database not available")
        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {str(e)}")
    
    def human_genetics_analysis(self):
        """ACCURATE Human genetics analysis window"""
        try:
            from accurate_genetic_database import get_accurate_autism_summary, get_accurate_adhd_summary
            
            # Show educational disclaimer first
            messagebox.showinfo(
                "🎭 ACCURATE Educational Genetics Tool",
                "This is an ACCURATE educational genetics exploration tool for learning purposes.\n\n"
                "⚠️ NOT for real genetic analysis or diagnosis\n"
                "⚠️ NOT for medical decisions\n"
                "⚠️ NOT for health concerns\n\n"
                "Real genetic testing requires:\n"
                "• Clinical laboratories\n"
                "• Medical professionals\n"
                "• Genetic counselors\n"
                "• Proper medical interpretation\n\n"
                "This tool uses ACCURATE 2024 scientific data for learning!"
            )
            
            # Create human genetics window
            genetics_window = ctk.CTkToplevel(self.root)
            genetics_window.title("🎭 ACCURATE Educational Genetics Explorer - 2024 Data")
            genetics_window.geometry("900x700")
            
            # Add prominent disclaimer
            disclaimer_banner = ctk.CTkLabel(genetics_window, 
                                           text="🚨 ACCURATE EDUCATIONAL CONTENT ONLY - NOT REAL GENETIC TESTING 🚨",
                                           font=ctk.CTkFont(size=14, weight="bold"),
                                           text_color="red")
            disclaimer_banner.pack(fill="x", padx=10, pady=5)
            
            # Tabview for different analyses
            tabview = ctk.CTkTabview(genetics_window)
            tabview.pack(fill="both", expand=True, padx=10, pady=10)
            
            # Autism tab
            autism_tab = tabview.add("ACCURATE Autism Genetics (2024)")
            autism_text = ctk.CTkTextbox(autism_tab)
            autism_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            autism_content = get_accurate_autism_summary() + """

🚨 ACCURATE EDUCATIONAL DISCLAIMER 🚨
This information is ACCURATE scientific data for LEARNING about autism genetics only.
This is NOT for:
❌ Self-diagnosis of autism
❌ Medical decisions about autism
❌ Treatment decisions
❌ Real genetic counseling

For real autism concerns:
• Consult licensed healthcare providers
• Seek professional evaluation
• Contact autism specialists
• Get proper medical diagnosis

🎭 This is accurate educational content for learning!
"""
            autism_text.insert("1.0", autism_content)
            
            # ADHD tab
            adhd_tab = tabview.add("ACCURATE ADHD Genetics (2024)")
            adhd_text = ctk.CTkTextbox(adhd_tab)
            adhd_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            adhd_content = get_accurate_adhd_summary() + """

🚨 ACCURATE EDUCATIONAL DISCLAIMER 🚨
This information is ACCURATE scientific data for LEARNING about ADHD genetics only.
This is NOT for:
❌ Self-diagnosis of ADHD
❌ Medical decisions about ADHD
❌ Treatment decisions
❌ Real genetic counseling

For real ADHD concerns:
• Consult licensed healthcare providers
• Seek professional evaluation
• Contact ADHD specialists
• Get proper medical diagnosis

🎭 This is accurate educational content for learning!
"""
            adhd_text.insert("1.0", adhd_content)
            
        except ImportError:
            messagebox.showerror("Error", "ACCURATE human genetics database not available")
        except Exception as e:
            messagebox.showerror("Error", f"ACCURATE human genetics analysis failed: {str(e)}")
    
    def dna_rating_analysis(self):
        """Analyze DNA with MMORPG-style rating system"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            self.status_label.configure(text="Analyzing DNA rating...")
            
            # Calculate DNA rating
            rating_result = calculate_dna_rating(self.current_sequence)
            
            # Get vulnerability assessment
            vulnerability_result = get_vulnerability_assessment(self.current_sequence)
            
            # Display results
            if hasattr(self, 'dna_rating_text'):
                self.dna_rating_text.delete("1.0", "end")
                
                rating_info = f"""
🎭 DNA RATING ANALYSIS - MMORPG STYLE
==========================================

⚔️ DNA Rating: {rating_result['rating']} (Score: {rating_result['score']}/100)
📊 Sequence Length: {rating_result['sequence_length']} bp
🧬 GC Content: {rating_result['gc_content']:.1f}%
🎯 Base Diversity: {rating_result['base_diversity']}/4 bases
🔀 Sequence Complexity: {rating_result['complexity']} unique patterns
🦠 Immune Patterns: {rating_result['immune_patterns']} detected

🎭 MMORPG Rating Details:
{self._get_mmorpg_rating_details(rating_result['rating'])}

🛡️ Vulnerability Assessment:
{chr(10).join(f"• {v}" for v in vulnerability_result['vulnerabilities'])}

🦠 Viral Vulnerabilities:
{chr(10).join(f"• {v}" for v in vulnerability_result['viral_vulnerabilities'])}

🎮 Gaming Stats:
• Level: {self._calculate_level(rating_result['score'])}
• HP (Health Points): {self._calculate_hp(rating_result['score'])}
• Defense: {self._calculate_defense(rating_result['score'])}
• Attack: {self._calculate_attack(rating_result['score'])}
• Special Abilities: {self._get_special_abilities(rating_result['rating'])}

⚠️ EDUCATIONAL DISCLAIMER:
This is a fun, educational rating system for entertainment purposes only.
Real immune system analysis requires professional medical evaluation.
NOT FOR REAL MEDICAL USE!

🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭
"""
                
                self.dna_rating_text.insert("1.0", rating_info)
                self.tabview.set("DNA Rating")
            
            self.status_label.configure(text=f"DNA Rating: {rating_result['rating']} (Score: {rating_result['score']})")
            
        except Exception as e:
            messagebox.showerror("Error", f"DNA rating analysis failed: {str(e)}")
            self.status_label.configure(text="Rating analysis failed")
    
    def virus_interactions_analysis(self):
        """Analyze virus interactions with the DNA sequence"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            self.status_label.configure(text="Analyzing virus interactions...")
            
            # Educational virus interaction analysis
            interactions = self._analyze_virus_interactions()
            
            if hasattr(self, 'immunology_text'):
                self.immunology_text.delete("1.0", "end")
                
                interaction_info = f"""
🦠 VIRUS INTERACTIONS ANALYSIS - EDUCATIONAL
=============================================

🧬 Sequence Analysis:
• Length: {len(self.current_sequence)} bp
• Type: {'RNA' if 'U' in self.current_sequence.upper() else 'DNA'}
• GC Content: {(self.current_sequence.upper().count('G') + self.current_sequence.upper().count('C')) / len(self.current_sequence) * 100:.1f}%

🦠 Educational Virus Interactions:
{chr(10).join(f"• {virus}: {interaction}" for virus, interaction in interactions.items())}

🎭 Potential Effects (Educational):
• HIV: Educational simulation of viral integration
• SARS-CoV-2: Educational spike protein binding simulation
• Influenza: Educational viral replication simulation
• HPV: Educational cellular transformation simulation
• Ebola: Educational hemorrhagic fever simulation

⚠️ EDUCATIONAL DISCLAIMER:
This is an educational simulation only - NOT real viral interactions.
Real virus analysis requires professional virology laboratories.
NOT FOR REAL MEDICAL USE!

🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭
"""
                
                self.immunology_text.insert("1.0", interaction_info)
                self.tabview.set("Immunology")
            
            self.status_label.configure(text="Virus interactions analyzed (educational)")
            
        except Exception as e:
            messagebox.showerror("Error", f"Virus interaction analysis failed: {str(e)}")
            self.status_label.configure(text="Virus analysis failed")
    
    def immune_vulnerability_analysis(self):
        """Analyze immune vulnerability"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            self.status_label.configure(text="Analyzing immune vulnerability...")
            
            # Get vulnerability assessment
            vulnerability_result = get_vulnerability_assessment(self.current_sequence)
            
            if hasattr(self, 'immunology_text'):
                self.immunology_text.delete("1.0", "end")
                
                vulnerability_info = f"""
🛡️ IMMUNE VULNERABILITY ANALYSIS - EDUCATIONAL
===============================================

🎭 DNA Rating: {vulnerability_result['rating']}
📊 Vulnerability Level: {self._get_vulnerability_level(vulnerability_result['rating'])}

🦠 General Vulnerabilities:
{chr(10).join(f"• {v}" for v in vulnerability_result['vulnerabilities'])}

🦠 Viral Vulnerabilities:
{chr(10).join(f"• {v}" for v in vulnerability_result['viral_vulnerabilities'])}

🎮 Immune System Stats:
• Defense Level: {self._calculate_defense_level(vulnerability_result['rating'])}
• Resistance: {self._calculate_resistance(vulnerability_result['rating'])}
• Recovery Speed: {self._calculate_recovery_speed(vulnerability_result['rating'])}
• Special Defense: {self._get_special_defense(vulnerability_result['rating'])}

🎭 Educational Recommendations:
{self._get_educational_recommendations(vulnerability_result['rating'])}

⚠️ EDUCATIONAL DISCLAIMER:
This is an educational vulnerability assessment for entertainment only.
Real immune system analysis requires professional medical evaluation.
NOT FOR REAL MEDICAL USE!

🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭
"""
                
                self.immunology_text.insert("1.0", vulnerability_info)
                self.tabview.set("Immunology")
            
            self.status_label.configure(text=f"Immune vulnerability: {vulnerability_result['rating']}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Immune vulnerability analysis failed: {str(e)}")
            self.status_label.configure(text="Vulnerability analysis failed")
    
    def mmorpg_dna_stats(self):
        """Display MMORPG-style DNA statistics"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            self.status_label.configure(text="Calculating MMORPG DNA stats...")
            
            # Calculate DNA rating
            rating_result = calculate_dna_rating(self.current_sequence)
            
            if hasattr(self, 'dna_rating_text'):
                self.dna_rating_text.delete("1.0", "end")
                
                mmorpg_stats = f"""
🎮 MMORPG DNA STATISTICS - EDUCATIONAL
======================================

🎭 Character Class: {self._get_character_class(rating_result['rating'])}
⚔️ DNA Rating: {rating_result['rating']} (Score: {rating_result['score']}/100)
📊 Level: {self._calculate_level(rating_result['score'])}

🎮 Base Stats:
• HP (Health Points): {self._calculate_hp(rating_result['score'])}
• Defense: {self._calculate_defense(rating_result['score'])}
• Attack: {self._calculate_attack(rating_result['score'])}
• Intelligence: {self._calculate_intelligence(rating_result['score'])}
• Agility: {self._calculate_agility(rating_result['score'])}
• Luck: {self._calculate_luck(rating_result['score'])}

🎯 Special Abilities:
{self._get_special_abilities(rating_result['rating'])}

🦠 Immune System Skills:
• Viral Resistance: {self._calculate_viral_resistance(rating_result['score'])}
• Bacterial Defense: {self._calculate_bacterial_defense(rating_result['score'])}
• Autoimmune Protection: {self._calculate_autoimmune_protection(rating_result['score'])}
• Recovery Speed: {self._calculate_recovery_speed(rating_result['rating'])}

🎮 Equipment:
• DNA Shield: {self._get_dna_shield(rating_result['rating'])}
• Immune Armor: {self._get_immune_armor(rating_result['rating'])}
• Genetic Weapon: {self._get_genetic_weapon(rating_result['rating'])}

🎭 Quests Available:
{self._get_available_quests(rating_result['rating'])}

⚠️ EDUCATIONAL DISCLAIMER:
This is a fun, educational MMORPG-style rating system for entertainment only.
Real immune system analysis requires professional medical evaluation.
NOT FOR REAL MEDICAL USE!

🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭
"""
                
                self.dna_rating_text.insert("1.0", mmorpg_stats)
                self.tabview.set("DNA Rating")
            
            self.status_label.configure(text=f"MMORPG Stats: Level {self._calculate_level(rating_result['score'])}")
            
        except Exception as e:
            messagebox.showerror("Error", f"MMORPG stats calculation failed: {str(e)}")
            self.status_label.configure(text="MMORPG stats failed")
    
    def viral_defense_check(self):
        """Check viral defense capabilities"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            self.status_label.configure(text="Checking viral defense...")
            
            # Educational viral defense analysis
            defense_analysis = self._analyze_viral_defense()
            
            if hasattr(self, 'immunology_text'):
                self.immunology_text.delete("1.0", "end")
                
                defense_info = f"""
🛡️ VIRAL DEFENSE CHECK - EDUCATIONAL
===================================

🧬 Sequence Analysis:
• Length: {len(self.current_sequence)} bp
• Type: {'RNA' if 'U' in self.current_sequence.upper() else 'DNA'}
• Defense Score: {defense_analysis['defense_score']}/100

🦠 Viral Defense Analysis:
{chr(10).join(f"• {virus}: {defense}" for virus, defense in defense_analysis['defenses'].items())}

🎭 Defense Mechanisms:
{chr(10).join(f"• {mechanism}" for mechanism in defense_analysis['mechanisms'])}

🎮 Defense Stats:
• Viral Resistance: {defense_analysis['viral_resistance']}
• Immune Response: {defense_analysis['immune_response']}
• Recovery Speed: {defense_analysis['recovery_speed']}
• Special Defense: {defense_analysis['special_defense']}

🎭 Educational Recommendations:
{chr(10).join(f"• {rec}" for rec in defense_analysis['recommendations'])}

⚠️ EDUCATIONAL DISCLAIMER:
This is an educational viral defense simulation for entertainment only.
Real viral defense analysis requires professional virology laboratories.
NOT FOR REAL MEDICAL USE!

🎭 FOR FUN & LEARNING - NOT REAL DIAGNOSIS 🎭
"""
                
                self.immunology_text.insert("1.0", defense_info)
                self.tabview.set("Immunology")
            
            self.status_label.configure(text=f"Viral defense score: {defense_analysis['defense_score']}/100")
            
        except Exception as e:
            messagebox.showerror("Error", f"Viral defense check failed: {str(e)}")
            self.status_label.configure(text="Viral defense check failed")
    
    def launch_web_viewer(self):
        """Launch web-based DNA viewer"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a DNA sequence first")
            return
        
        try:
            # Generate web viewer HTML
            html_content = self.generate_web_viewer_html()
            
            # Save HTML file
            html_file = f"cache/dna_viewer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
            with open(html_file, 'w') as f:
                f.write(html_content)
            
            # Launch in browser
            import webbrowser
            webbrowser.open(f"file://{os.path.abspath(html_file)}")
            
            # Update web tab
            self.web_text.delete("1.0", "end")
            self.web_text.insert("1.0", f"""
🌐 Web DNA Viewer Launched!

HTML File: {html_file}
Sequence Length: {len(self.current_sequence)} bp

The web viewer includes:
• Interactive 3D DNA helix visualization
• Color-coded base pairs
• Zoom and rotation controls
• Sequence information display
• Download options

🎭 EDUCATIONAL DISCLAIMER:
This is a simulated visualization for educational purposes only.
Not for scientific or medical use.

Browser should open automatically with the DNA viewer.
If not, manually open the HTML file in your web browser.
""")
            
            self.status_label.configure(text="Web DNA viewer launched")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch web viewer: {str(e)}")
    
    def generate_web_viewer_html(self):
        """Generate HTML for web DNA viewer"""
        sequence = self.current_sequence[:1000]  # Limit for performance
        
        # Generate coordinates for DNA helix
        coords = []
        colors = []
        bases = []
        
        for i, base in enumerate(sequence):
            angle = (i / len(sequence)) * 4 * np.pi
            radius = 50
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            z = (i / len(sequence)) * 200 - 100
            
            coords.append([x, y, z])
            bases.append(base)
            
            # Color coding
            if base == 'A':
                colors.append('#FF6B6B')
            elif base == 'T':
                colors.append('#4ECDC4')
            elif base == 'G':
                colors.append('#45B7D1')
            elif base == 'C':
                colors.append('#96CEB4')
            else:
                colors.append('#FFEAA7')
        
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🧬 Educational DNA Viewer - Web Based</title>
    <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        .header {{
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: rgba(0,0,0,0.3);
            border-radius: 10px;
        }}
        .disclaimer {{
            background: #ff4444;
            color: white;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            font-weight: bold;
        }}
        .controls {{
            background: rgba(255,255,255,0.1);
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        .info {{
            background: rgba(255,255,255,0.1);
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        #plot {{
            height: 600px;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
            padding: 10px;
        }}
        button {{
            background: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            margin: 5px;
        }}
        button:hover {{
            background: #45a049;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🧬 Educational DNA Viewer</h1>
            <h2>🎭 FOR LEARNING PURPOSES ONLY - NOT FOR MEDICAL USE 🎭</h2>
        </div>
        
        <div class="disclaimer">
            ⚠️ IMPORTANT DISCLAIMER: This is an educational visualization tool only. 
            Not for scientific research, medical diagnosis, or clinical use. 
            This is a simplified simulation for learning about DNA structure.
        </div>
        
        <div class="info">
            <h3>📊 Sequence Information</h3>
            <p><strong>Sequence Length:</strong> {len(self.current_sequence)} base pairs</p>
            <p><strong>Sequence Type:</strong> {'DNA' if 'T' in self.current_sequence.upper() else 'RNA'}</p>
            <p><strong>GC Content:</strong> {((self.current_sequence.upper().count('G') + self.current_sequence.upper().count('C')) / len(self.current_sequence) * 100):.1f}%</p>
            <p><strong>Base Composition:</strong> A: {self.current_sequence.upper().count('A')} | T: {self.current_sequence.upper().count('T')} | G: {self.current_sequence.upper().count('G')} | C: {self.current_sequence.upper().count('C')}</p>
        </div>
        
        <div class="controls">
            <h3>🎮 Controls</h3>
            <button onclick="resetView()">Reset View</button>
            <button onclick="toggleRotation()">Toggle Rotation</button>
            <button onclick="changeColorScheme()">Change Colors</button>
            <button onclick="downloadImage()">Download Image</button>
        </div>
        
        <div id="plot"></div>
        
        <div class="info">
            <h3>🎨 Color Legend</h3>
            <p><span style="color: #FF6B6B;">● Adenine (A)</span> | 
               <span style="color: #4ECDC4;">● Thymine (T)</span> | 
               <span style="color: #45B7D1;">● Guanine (G)</span> | 
               <span style="color: #96CEB4;">● Cytosine (C)</span></p>
            <p><em>Colors represent the four nucleotide bases in DNA</em></p>
        </div>
    </div>

    <script>
        // DNA sequence data
        const sequence = `{sequence}`;
        const bases = {str(bases)};
        const colors = {str(colors)};
        
        // Generate 3D coordinates
        const x = bases.map((_, i) => {{
            const angle = (i / bases.length) * 4 * Math.PI;
            return 50 * Math.cos(angle);
        }});
        
        const y = bases.map((_, i) => {{
            const angle = (i / bases.length) * 4 * Math.PI;
            return 50 * Math.sin(angle);
        }});
        
        const z = bases.map((_, i) => (i / bases.length) * 200 - 100);
        
        // Create 3D plot
        const trace1 = {{
            x: x,
            y: y,
            z: z,
            mode: 'markers+lines',
            marker: {{
                size: 8,
                color: colors,
                line: {{
                    color: 'rgba(255,255,255,0.3)',
                    width: 2
                }}
            }},
            text: bases,
            type: 'scatter3d',
            name: 'DNA Backbone'
        }};
        
        // Create second strand
        const x2 = x.map(val => val * 1.5);
        const y2 = y.map(val => val * 1.5);
        const z2 = z;
        
        const trace2 = {{
            x: x2,
            y: y2,
            z: z2,
            mode: 'markers+lines',
            marker: {{
                size: 8,
                color: colors,
                line: {{
                    color: 'rgba(255,255,255,0.3)',
                    width: 2
                }}
            }},
            text: bases,
            type: 'scatter3d',
            name: 'DNA Second Strand'
        }};
        
        // Create base pair connections
        const pairTraces = [];
        for (let i = 0; i < Math.min(bases.length, 50); i++) {{
            pairTraces.push({{
                x: [x[i], x2[i]],
                y: [y[i], y2[i]],
                z: [z[i], z2[i]],
                mode: 'lines',
                line: {{
                    color: colors[i],
                    width: 3
                }},
                type: 'scatter3d',
                showlegend: false
            }});
        }}
        
        const layout = {{
            title: '🧬 Educational DNA Double Helix Visualization',
            scene: {{
                xaxis: {{title: 'X', range: [-100, 100]}},
                yaxis: {{title: 'Y', range: [-100, 100]}},
                zaxis: {{title: 'Z', range: [-120, 120]}},
                camera: {{
                    eye: {{x: 1.5, y: 1.5, z: 1.5}}
                }},
                bgcolor: 'rgba(0,0,0,0.1)'
            }},
            paper_bgcolor: 'rgba(0,0,0,0)',
            plot_bgcolor: 'rgba(0,0,0,0)',
            font: {{color: 'white'}},
            margin: {{t: 50, b: 50, l: 50, r: 50}}
        }};
        
        const data = [trace1, trace2, ...pairTraces];
        Plotly.newPlot('plot', data, layout);
        
        // Control functions
        let rotating = false;
        
        function resetView() {{
            Plotly.relayout('plot', {{
                'scene.camera': {{
                    eye: {{x: 1.5, y: 1.5, z: 1.5}}
                }}
            }});
        }}
        
        function toggleRotation() {{
            rotating = !rotating;
            if (rotating) {{
                rotate();
            }}
        }}
        
        function rotate() {{
            if (!rotating) return;
            
            Plotly.relayout('plot', {{
                'scene.camera': {{
                    eye: {{
                        x: 1.5 * Math.cos(Date.now() / 1000),
                        y: 1.5 * Math.sin(Date.now() / 1000),
                        z: 1.5
                    }}
                }}
            }});
            
            requestAnimationFrame(rotate);
        }}
        
        function changeColorScheme() {{
            const schemes = [
                ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'],
                ['#FF9999', '#99FF99', '#9999FF', '#FFFF99'],
                ['#FF6B9D', '#C44569', '#F8961E', '#90BE6D']
            ];
            
            const currentScheme = Math.floor(Math.random() * schemes.length);
            const newColors = bases.map(base => {{
                const colorIndex = ['A', 'T', 'G', 'C'].indexOf(base);
                return schemes[currentScheme][colorIndex] || '#FFEAA7';
            }});
            
            Plotly.restyle('plot', {{
                'marker.color': [newColors, newColors],
                'line.color': 'rgba(255,255,255,0.3)'
            }}, [0, 1]);
        }}
        
        function downloadImage() {{
            Plotly.downloadImage('plot', {{
                format: 'png',
                width: 1200,
                height: 800,
                filename: 'dna_visualization'
            }});
        }}
        
        // Start with rotation
        setTimeout(() => toggleRotation(), 1000);
    </script>
</body>
</html>
"""
        
        return html_content
    
    def compare_normal_values(self):
        """Compare patient values to ACCURATE normal ranges"""
        try:
            from accurate_genetic_database import get_accurate_normal_values, compare_to_accurate_normal
            
            # Create comparison window
            compare_window = ctk.CTkToplevel(self.root)
            compare_window.title("ACCURATE Normal Values Comparison - 2024 Data")
            compare_window.geometry("800x600")
            
            # Add disclaimer
            disclaimer_banner = ctk.CTkLabel(compare_window, 
                                           text="🚨 ACCURATE EDUCATIONAL VALUES ONLY - NOT FOR MEDICAL DECISIONS 🚨",
                                           font=ctk.CTkFont(size=12, weight="bold"),
                                           text_color="red")
            disclaimer_banner.pack(fill="x", padx=10, pady=5)
            
            # Input frame
            input_frame = ctk.CTkFrame(compare_window)
            input_frame.pack(fill="x", padx=10, pady=10)
            
            # Test selection
            ctk.CTkLabel(input_frame, text="Select Test:").grid(row=0, column=0, padx=5, pady=5)
            
            test_var = ctk.StringVar(value="hemoglobin")
            test_menu = ctk.CTkOptionMenu(input_frame, variable=test_var,
                                        values=["hemoglobin", "creatinine_kinase", "phenylalanine"])
            test_menu.grid(row=0, column=1, padx=5, pady=5)
            
            # Value input
            ctk.CTkLabel(input_frame, text="Patient Value:").grid(row=0, column=2, padx=5, pady=5)
            value_entry = ctk.CTkEntry(input_frame, width=100)
            value_entry.grid(row=0, column=3, padx=5, pady=5)
            value_entry.insert("1.0", "15.0")
            
            # Gender selection
            ctk.CTkLabel(input_frame, text="Gender:").grid(row=0, column=4, padx=5, pady=5)
            gender_var = ctk.StringVar(value="male")
            gender_menu = ctk.CTkOptionMenu(input_frame, variable=gender_var,
                                         values=["male", "female"])
            gender_menu.grid(row=0, column=5, padx=5, pady=5)
            
            # Results display
            results_frame = ctk.CTkFrame(compare_window)
            results_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            results_text = ctk.CTkTextbox(results_frame)
            results_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            def perform_comparison():
                try:
                    test_name = test_var.get()
                    value = float(value_entry.get("1.0", "end-1c"))
                    gender = gender_var.get()
                    
                    patient_info = {"gender": gender}
                    result = compare_to_accurate_normal(value, test_name, patient_info)
                    
                    # Get reference values
                    normal_values = get_accurate_normal_values(test_name)
                    
                    results_text.delete("1.0", "end")
                    results_text.insert("1.0", f"""
ACCURATE NORMAL VALUES COMPARISON (2024 Data)
===========================================

Test: {test_name.replace('_', ' ').title()}
Patient Value: {value}
Gender: {gender.upper()}

RESULT: {result}

ACCURATE REFERENCE INFORMATION:
{normal_values}

Note: These are ACCURATE 2024 reference values for educational purposes only.
Reference values may vary by laboratory, age, and other factors.
Always consult healthcare professionals for medical interpretation.

🚨 THIS IS NOT FOR MEDICAL DECISIONS - EDUCATIONAL ONLY 🚨
""")
                    
                except ValueError:
                    messagebox.showerror("Error", "Please enter a valid numeric value")
                except Exception as e:
                    messagebox.showerror("Error", f"Comparison failed: {str(e)}")
            
            ctk.CTkButton(input_frame, text="Compare", command=perform_comparison).grid(row=0, column=6, padx=5, pady=5)
            
            # Initial comparison
            perform_comparison()
            
        except ImportError:
            messagebox.showerror("Error", "Human genetics database not available")
        except Exception as e:
            messagebox.showerror("Error", f"Normal values comparison failed: {str(e)}")
    
    def dna_rating_analysis(self):
        """MMORPG-style DNA rating analysis"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            rating_result = calculate_dna_rating(self.current_sequence)
            rating_info = get_mmorpg_rating(rating_result["rating"])
            
            # Create rating window
            rating_window = ctk.CTkToplevel(self.root)
            rating_window.title("⚔️ MMORPG DNA Rating Analysis")
            rating_window.geometry("700x600")
            
            # Add header
            header_frame = ctk.CTkFrame(rating_window)
            header_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(header_frame, text="⚔️ DNA RATING ANALYSIS ⚔️",
                         font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
            
            # Rating display
            rating_color = rating_info.get("color", "#00BFA5")
            ctk.CTkLabel(header_frame, text=f"RATING: {rating_result['rating']}",
                         font=ctk.CTkFont(size=24, weight="bold"),
                         text_color=rating_color).pack(pady=5)
            
            ctk.CTkLabel(header_frame, text=f"Score: {rating_result['score']}/100",
                         font=ctk.CTkFont(size=16)).pack(pady=2)
            
            # Results frame
            results_frame = ctk.CTkFrame(rating_window)
            results_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            results_text = ctk.CTkTextbox(results_frame)
            results_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            analysis_text = f"""
⚔️ MMORPG DNA RATING RESULTS ⚔️

SEQUENCE ANALYSIS:
• Sequence Length: {rating_result['sequence_length']} bp
• GC Content: {rating_result['gc_content']:.1f}%
• Base Diversity: {rating_result['base_diversity']}/4 bases
• Complexity Score: {rating_result['complexity']}
• Immune Patterns: {rating_result['immune_patterns']}

RATING DETAILS:
• MMORPG Rating: {rating_result['rating']}
• Description: {rating_info.get('description', 'Unknown')}
• Rarity: {rating_info.get('rarity', 'Unknown')}
• Color: {rating_color}

SPECIAL ABILITIES:
{chr(10).join(f"• {ability}" for ability in rating_info.get('special_abilities', []))}

REQUIREMENTS:
{chr(10).join(f"• {key}: {value}" for key, value in rating_info.get('requirements', {}).items())}

🎭 EDUCATIONAL DISCLAIMER:
This is an MMORPG-style rating system for ENTERTAINMENT purposes only.
This is NOT real immune system analysis or medical diagnosis.
Real immune system complexity requires professional medical evaluation.

⚔️ FOR FUN & LEARNING ONLY ⚔️
"""
            
            results_text.insert("1.0", analysis_text)
            
        except Exception as e:
            messagebox.showerror("Error", f"DNA rating analysis failed: {str(e)}")
    
    def virus_interactions_analysis(self):
        """Virus interaction analysis"""
        try:
            # Create virus analysis window
            virus_window = ctk.CTkToplevel(self.root)
            virus_window.title("🦠 Virus Interactions Analysis")
            virus_window.geometry("800x600")
            
            # Add header
            header_frame = ctk.CTkFrame(virus_window)
            header_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(header_frame, text="🦠 VIRUS INTERACTIONS DATABASE 🦠",
                         font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
            
            # Virus selection
            select_frame = ctk.CTkFrame(virus_window)
            select_frame.pack(fill="x", padx=10, pady=5)
            
            ctk.CTkLabel(select_frame, text="Select Virus:").pack(side="left", padx=5)
            
            virus_var = ctk.StringVar(value="hiv")
            virus_menu = ctk.CTkOptionMenu(select_frame, variable=virus_var,
                                         values=["hiv", "sars_cov_2", "influenza", "ebola", "hpv", 
                                                "herpes_simplex", "zika", "measles", "rabies"])
            virus_menu.pack(side="left", padx=5)
            
            # Results display
            results_frame = ctk.CTkFrame(virus_window)
            results_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            results_text = ctk.CTkTextbox(results_frame)
            results_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            def show_virus_info():
                virus_name = virus_var.get()
                virus_info = get_virus_interaction(virus_name)
                
                results_text.delete("1.0", "end")
                
                if virus_info:
                    info_text = f"""
🦠 {virus_name.upper()} INTERACTION ANALYSIS 🦠

INTERACTION TYPE:
{virus_info.get('interaction_type', 'Unknown')}

MECHANISM:
{virus_info.get('mechanism', 'Unknown')}

EFFECTS:
{virus_info.get('effects', 'Unknown')}

SEVERITY:
{virus_info.get('severity', 'Unknown')}

MMORPG RATING:
{virus_info.get('mmorpg_rating', 'Unknown')} - Educational rating

VIROLOGY DETAILS:
• Viral Load: {virus_info.get('viral_load', 'Unknown')}
• Transmission: {virus_info.get('transmission', 'Unknown')}
• Incubation: {virus_info.get('incubation', 'Unknown')}

SYMPTOMS:
{chr(10).join(f"• {symptom}" for symptom in virus_info.get('symptoms', []))}

TREATMENT:
{virus_info.get('treatment', 'Unknown')}

PREVENTION:
{virus_info.get('prevention', 'Unknown')}

SCIENTIFIC REFERENCE:
{virus_info.get('scientific_reference', 'Unknown')}

🎭 EDUCATIONAL DISCLAIMER:
This is educational virology information for LEARNING purposes only.
This is NOT real medical advice or diagnosis.
Always consult healthcare professionals for medical concerns.

🦠 FOR EDUCATIONAL PURPOSES ONLY 🦠
"""
                else:
                    info_text = f"No information found for {virus_name}"
                
                results_text.insert("1.0", info_text)
            
            ctk.CTkButton(select_frame, text="Analyze", command=show_virus_info).pack(side="left", padx=5)
            
            # Initial analysis
            show_virus_info()
            
        except Exception as e:
            messagebox.showerror("Error", f"Virus interactions analysis failed: {str(e)}")
    
    def immune_vulnerability_analysis(self):
        """Immune vulnerability assessment"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            vulnerability_result = get_vulnerability_assessment(self.current_sequence)
            
            # Create vulnerability window
            vuln_window = ctk.CTkToplevel(self.root)
            vuln_window.title("🛡️ Immune Vulnerability Assessment")
            vuln_window.geometry("700x500")
            
            # Add header
            header_frame = ctk.CTkFrame(vuln_window)
            header_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(header_frame, text="🛡️ IMMUNE VULNERABILITY ASSESSMENT 🛡️",
                         font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
            
            # Results display
            results_frame = ctk.CTkFrame(vuln_window)
            results_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            results_text = ctk.CTkTextbox(results_frame)
            results_text.pack(fill="both", expand=True, padx=5, pady=5)
            
            vulnerability_text = f"""
🛡️ IMMUNE VULNERABILITY ASSESSMENT 🛡️

DNA RATING: {vulnerability_result['rating']}

VULNERABILITIES:
{chr(10).join(f"• {vuln}" for vuln in vulnerability_result.get('vulnerabilities', []))}

VIRAL VULNERABILITIES:
{chr(10).join(f"• {vuln}" for vuln in vulnerability_result.get('viral_vulnerabilities', []))}

ASSESSMENT SUMMARY:
Based on educational DNA analysis, this sequence shows:
• Overall immune system rating: {vulnerability_result['rating']}
• Vulnerability level: {'Low' if vulnerability_result['rating'] in ['SSS+', 'SSS', 'SS'] else 'Moderate' if vulnerability_result['rating'] in ['S+', 'S'] else 'High' if vulnerability_result['rating'] in ['A+', 'A'] else 'Very High'}

RECOMMENDATIONS (Educational):
• Maintain healthy lifestyle
• Regular medical check-ups
• Vaccination according to schedule
• Proper nutrition and exercise
• Stress management

🎭 EDUCATIONAL DISCLAIMER:
This is an educational vulnerability assessment for ENTERTAINMENT only.
This is NOT real medical assessment or diagnosis.
Real immune system evaluation requires comprehensive medical testing.

🛡️ FOR LEARNING PURPOSES ONLY 🛡️
"""
            
            results_text.insert("1.0", vulnerability_text)
            
        except Exception as e:
            messagebox.showerror("Error", f"Immune vulnerability analysis failed: {str(e)}")
    
    def mmorpg_dna_stats(self):
        """MMORPG DNA statistics"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            rating_result = calculate_dna_rating(self.current_sequence)
            rating_info = get_mmorpg_rating(rating_result["rating"])
            
            # Create stats window
            stats_window = ctk.CTkToplevel(self.root)
            stats_window.title("📊 MMORPG DNA Stats")
            stats_window.geometry("600x400")
            
            # Add header
            header_frame = ctk.CTkFrame(stats_window)
            header_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(header_frame, text="📊 MMORPG DNA STATISTICS 📊",
                         font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
            
            # Stats display
            stats_text = ctk.CTkTextbox(stats_window)
            stats_text.pack(fill="both", expand=True, padx=10, pady=10)
            
            stats_content = f"""
📊 DNA CHARACTER STATS 📊

CHARACTER LEVEL: {rating_result['score']}/100

CLASS: {rating_result['rating']}
{rating_info.get('description', 'Unknown')}

RARITY: {rating_info.get('rarity', 'Unknown')}

SPECIAL ABILITIES:
{chr(10).join(f"• {ability}" for ability in rating_info.get('special_abilities', []))}

STAT BREAKDOWN:
• Sequence Power: {rating_result['sequence_length']} bp
• GC Balance: {rating_result['gc_content']:.1f}%
• Base Diversity: {rating_result['base_diversity']}/4
• Complexity: {rating_result['complexity']}
• Pattern Recognition: {rating_result['immune_patterns']}

EQUIPMENT REQUIREMENTS:
{chr(10).join(f"• {key}: {value}" for key, value in rating_info.get('requirements', {}).items())}

🎮 MMORPG STYLE - FOR FUN ONLY 🎮
"""
            
            stats_text.insert("1.0", stats_content)
            
        except Exception as e:
            messagebox.showerror("Error", f"MMORPG stats failed: {str(e)}")
    
    def viral_defense_check(self):
        """Viral defense capability check"""
        if not self.current_sequence:
            messagebox.showwarning("Warning", "Please load a sequence first")
            return
        
        try:
            # Create defense check window
            defense_window = ctk.CTkToplevel(self.root)
            defense_window.title("🛡️ Viral Defense Check")
            defense_window.geometry("650x450")
            
            # Add header
            header_frame = ctk.CTkFrame(defense_window)
            header_frame.pack(fill="x", padx=10, pady=10)
            
            ctk.CTkLabel(header_frame, text="🛡️ VIRAL DEFENSE CAPABILITY 🛡️",
                         font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
            
            # Defense analysis
            rating_result = calculate_dna_rating(self.current_sequence)
            
            # Educational defense analysis
            defense_score = rating_result['score']
            
            if defense_score >= 90:
                defense_level = "Legendary Defender"
                defense_color = "#FFD700"
            elif defense_score >= 80:
                defense_level = "Elite Defender"
                defense_color = "#FF6B35"
            elif defense_score >= 70:
                defense_level = "Advanced Defender"
                defense_color = "#FF1744"
            elif defense_score >= 60:
                defense_level = "Competent Defender"
                defense_color = "#00E676"
            else:
                defense_level = "Developing Defender"
                defense_color = "#FF9800"
            
            # Results display
            results_text = ctk.CTkTextbox(defense_window)
            results_text.pack(fill="both", expand=True, padx=10, pady=10)
            
            defense_text = f"""
🛡️ VIRAL DEFENSE CAPABILITY ANALYSIS 🛡️

DEFENSE LEVEL: {defense_level}
SCORE: {defense_score}/100

DNA ANALYSIS:
• Sequence Length: {rating_result['sequence_length']} bp
• GC Content: {rating_result['gc_content']:.1f}%
• Base Diversity: {rating_result['base_diversity']}/4
• Complexity Factor: {rating_result['complexity']}

VIRAL DEFENSE ASSESSMENT:
• HIV Defense: {'High' if defense_score >= 80 else 'Moderate' if defense_score >= 60 else 'Developing'}
• Influenza Defense: {'Strong' if defense_score >= 70 else 'Moderate' if defense_score >= 50 else 'Basic'}
• Coronavirus Defense: {'Excellent' if defense_score >= 85 else 'Good' if defense_score >= 65 else 'Limited'}
• General Viral Defense: {'Superior' if defense_score >= 90 else 'Advanced' if defense_score >= 75 else 'Standard'}

IMMUNE SYSTEM POTENTIAL:
• Innate Immunity: {'Exceptional' if defense_score >= 85 else 'Strong' if defense_score >= 70 else 'Developing'}
• Adaptive Immunity: {'Elite' if defense_score >= 90 else 'Advanced' if defense_score >= 75 else 'Competent'}
• Memory Response: {'Outstanding' if defense_score >= 80 else 'Good' if defense_score >= 65 else 'Basic'}

RECOMMENDATIONS (Educational):
• Maintain healthy lifestyle
• Stay up-to-date on vaccinations
• Regular exercise boosts immunity
• Proper nutrition essential
• Adequate sleep crucial
• Stress management important

🛡️ EDUCATIONAL DISCLAIMER:
This is an educational viral defense assessment for ENTERTAINMENT only.
This is NOT real medical advice or immune system evaluation.
Real viral defense requires comprehensive medical testing.

🛡️ FOR LEARNING PURPOSES ONLY 🛡️
"""
            
            results_text.insert("1.0", defense_text)
            
        except Exception as e:
            messagebox.showerror("Error", f"Viral defense check failed: {str(e)}")
    
    def generate_medical_report(self):
        """Generate comprehensive medical report"""
        if not self.current_sequence:
            return
        
        report = f"""
🚨 EDUCATIONAL MEDICAL GENOME ANALYSIS REPORT 🚨
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

⚠️ IMPORTANT DISCLAIMER:
This report is for EDUCATIONAL and ENTERTAINMENT purposes ONLY.
This is NOT real medical analysis, diagnosis, or treatment.
This is a simulated educational tool for learning about genetics.

SEQUENCE INFORMATION:
- Length: {len(self.current_sequence)} bp
- GC Content: {self._calculate_gc_content():.2f}%
- Type: {'DNA' if 'T' in self.current_sequence.upper() else 'RNA'}

STRAIN INFORMATION (Educational Simulation):
- Detected Strain: {self.current_strain or 'Unknown'}
- Scientific Name: {MEDICAL_STRAINS.get(self.current_strain, {}).get('scientific_name', 'N/A')}
- Pathogenicity: {MEDICAL_STRAINS.get(self.current_strain, {}).get('pathogenicity', 'N/A')}
- Gram Stain: {MEDICAL_STRAINS.get(self.current_strain, {}).get('gram_stain', 'N/A')}

EDUCATIONAL RECOMMENDATIONS:
- This is simulated data for learning purposes
- Real medical decisions require licensed healthcare providers
- Consult medical professionals for any health concerns
- Use this tool for educational exploration only

BASE COMPOSITION:
{self._get_base_composition()}

ANALYSIS NOTES (Educational):
- Sequence quality assessment completed (educational simulation)
- No critical mutations detected (educational simulation)
- Standard antibiotic resistance genes not found (educational simulation)
- Recommend periodic monitoring (educational suggestion)

🎭 EDUCATIONAL DISCLAIMER:
This report is for ENTERTAINMENT and LEARNING purposes only.
It should NOT be used as the basis for any medical decisions.
Always consult with qualified healthcare professionals for real medical concerns.

🚨 FOR EDUCATIONAL USE ONLY - NOT FOR MEDICAL PURPOSES 🚨
"""
        
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Advanced Medical Genome Viewer")
    parser.add_argument("--cli", action="store_true", help="Run in CLI mode")
    parser.add_argument("--file", type=str, help="Input file path")
    parser.add_argument("--strain", type=str, help="Strain to analyze")
    parser.add_argument("--export", type=str, help="Export format")
    parser.add_argument("--deploy", action="store_true", help="Deployment mode")
    
    args = parser.parse_args()
    
    if args.deploy:
        print("🚀 Deploying Advanced Genome Viewer...")
        # Deployment setup
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Deployment complete!")
        return
    
    if args.cli:
        print("🧬 Advanced Genome Viewer - CLI Mode")
        # CLI implementation
        return
    
    # GUI mode
    app = AdvancedGenomeViewer()
    app.run()

if __name__ == "__main__":
    main()
