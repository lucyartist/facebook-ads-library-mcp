#!/bin/bash
# Quick search script for veterinary software Facebook ads

echo "🔍 Facebook Ads Library - Veterinary Software Search"
echo "=================================================="
echo ""

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ Error: .env file not found!"
    echo ""
    echo "Please create a .env file first:"
    echo "  1. Copy the template: cp .env.template .env"
    echo "  2. Get your API key from: https://scrapecreators.com/"
    echo "  3. Edit .env and add your SCRAPECREATORS_API_KEY"
    echo ""
    exit 1
fi

# Check if API key is set
if ! grep -q "SCRAPECREATORS_API_KEY=.*[^_here]" .env; then
    echo "⚠️  Warning: API key might not be configured"
    echo ""
    echo "Please edit .env and add your real SCRAPECREATORS_API_KEY"
    echo "Get your key from: https://scrapecreators.com/"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Error: Virtual environment not found!"
    echo ""
    echo "Please run: python3 -m venv venv && venv/bin/pip install -r requirements.txt"
    echo ""
    exit 1
fi

# Run the search
echo "🚀 Starting search..."
echo ""
./venv/bin/python search_veterinary_software.py

echo ""
echo "=================================================="
echo "✅ Search completed!"
echo ""
echo "📄 Results saved to: veterinary_software_ads_analysis.json"
echo ""
