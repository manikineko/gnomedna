#!/bin/bash
# Quick Start Script for Advanced Genome Viewer

echo "🧬 Advanced Medical Genome Viewer - Quick Start"
echo "=============================================="

# Check if deployed
if [ ! -f "genome_viewer.sh" ]; then
    echo "📦 Deploying application..."
    ./deploy.sh
fi

echo ""
echo "🚀 Launching GUI Application..."
echo "   - Load MyHeritage DNA data"
echo "   - Detect bacterial strains"
echo "   - Edit genome sequences"
echo "   - Export medical reports"
echo ""

# Launch GUI
./genome_viewer.sh

echo ""
echo "✅ Quick start complete!"
echo "   GUI: ./genome_viewer.sh"
echo "   CLI: ./genome_cli.sh --help"
echo "   Docs: README.md"
