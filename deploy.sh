#!/bin/bash
# Advanced Genome Viewer Deployment Script

echo "🧬 Deploying Advanced Medical Genome Viewer..."
echo "=========================================="

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python version: $python_version"

# Simple version check
major=$(echo $python_version | cut -d. -f1)
minor=$(echo $python_version | cut -d. -f2)

if [ "$major" -lt 3 ] || ([ "$major" -eq 3 ] && [ "$minor" -lt 8 ]); then
    echo "❌ Python 3.8+ required. Current version: $python_version"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv genome_env
source genome_env/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p cache exports reports logs

# Create configuration file
echo "⚙️ Creating configuration..."
cat > config.json << 'EOFC'
{
    "version": "1.0.0",
    "cache_enabled": true,
    "performance_mode": false,
    "medical_mode": true,
    "strain_database": "medical_strains.json",
    "export_formats": ["FASTA", "GenBank", "JSON", "CSV", "XML", "VCF"],
    "visualization": {
        "default_color_scheme": "medical",
        "max_sequence_length": 50000,
        "performance_mode_length": 10000
    },
    "security": {
        "biosafety_level": "BSL-2",
        "data_encryption": false,
        "audit_logging": true
    }
}
EOFC

# Create strain database
echo "🧫 Creating strain database..."
cat > medical_strains.json << 'EOFS'
{
    "E.coli": {
        "scientific_name": "Escherichia coli",
        "pathogenicity": "Can cause UTIs, food poisoning",
        "genome_size": "4.6-5.5 Mb",
        "gram_stain": "Negative",
        "shape": "Rod",
        "common_strains": ["K-12", "O157:H7", "CFT073"],
        "antibiotic_resistance": ["ampicillin", "tetracycline"],
        "symptoms": ["diarrhea", "abdominal pain", "fever"]
    },
    "S.aureus": {
        "scientific_name": "Staphylococcus aureus",
        "pathogenicity": "Skin infections, pneumonia, sepsis",
        "genome_size": "2.8-3.0 Mb",
        "gram_stain": "Positive",
        "shape": "Cocci",
        "common_strains": ["MRSA", "MSSA", "USA300"],
        "antibiotic_resistance": ["methicillin", "vancomycin"],
        "symptoms": ["skin abscesses", "fever", "chills"]
    },
    "S.pyogenes": {
        "scientific_name": "Streptococcus pyogenes",
        "pathogenicity": "Strep throat, scarlet fever, necrotizing fasciitis",
        "genome_size": "1.8-1.9 Mb",
        "gram_stain": "Positive",
        "shape": "Cocci in chains",
        "common_strains": ["M1T1", "M3", "M18"],
        "antibiotic_resistance": ["erythromycin", "clindamycin"],
        "symptoms": ["sore throat", "fever", "swollen lymph nodes"]
    },
    "P.aeruginosa": {
        "scientific_name": "Pseudomonas aeruginosa",
        "pathogenicity": "Hospital-acquired infections, cystic fibrosis",
        "genome_size": "6.0-7.0 Mb",
        "gram_stain": "Negative",
        "shape": "Rod",
        "common_strains": ["PAO1", "PA14", "LESB58"],
        "antibiotic_resistance": ["carbapenems", "fluoroquinolones"],
        "symptoms": ["respiratory infection", "wound infection", "fever"]
    },
    "C.difficile": {
        "scientific_name": "Clostridioides difficile",
        "pathogenicity": "Antibiotic-associated colitis",
        "genome_size": "4.2-4.4 Mb",
        "gram_stain": "Positive",
        "shape": "Rod (spore-forming)",
        "common_strains": ["Ribotype 027", "Ribotype 078", "630"],
        "antibiotic_resistance": ["clindamycin", "fluoroquinolones"],
        "symptoms": ["diarrhea", "abdominal pain", "fever"]
    }
}
EOFS

# Create launcher script
echo "🚀 Creating launcher..."
cat > genome_viewer.sh << 'EOFL'
#!/bin/bash
cd "$(dirname "$0")"
source genome_env/bin/activate
python3 advanced_genome_viewer.py "$@"
EOFL

chmod +x genome_viewer.sh

# Create CLI launcher
echo "💻 Creating CLI launcher..."
cat > genome_cli.sh << 'EOFC'
#!/bin/bash
cd "$(dirname "$0")"
source genome_env/bin/activate
python3 advanced_genome_viewer.py --cli "$@"
EOFC

chmod +x genome_cli.sh

# Test installation
echo "🧪 Testing installation..."
python3 -c "
try:
    import numpy, pandas
    from Bio import SeqIO
    import plotly
    import customtkinter
    print('✅ All dependencies installed successfully')
except ImportError as e:
    print(f'❌ Missing dependency: {e}')
    exit(1)
"

echo ""
echo "🎉 Deployment Complete!"
echo "========================"
echo ""
echo "To run the GUI application:"
echo "  ./genome_viewer.sh"
echo ""
echo "To run the CLI application:"
echo "  ./genome_cli.sh --help"
echo ""
echo "Configuration: config.json"
echo "Strain Database: medical_strains.json"
echo "Cache Directory: cache/"
echo "Export Directory: exports/"
echo ""
echo "🧬 Advanced Medical Genome Viewer is ready!"
echo "=========================================="
