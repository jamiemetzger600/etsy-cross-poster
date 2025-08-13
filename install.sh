#!/bin/bash

echo "🎯 Installing Etsy Cross-Poster..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv etsy_env

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source etsy_env/bin/activate

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env file from template
if [ ! -f .env ]; then
    echo "⚙️  Creating configuration file..."
    cp config_template.env .env
    echo "✅ Created .env file - you can configure API keys in the Settings tab"
fi

# Make run script executable
chmod +x run_app.sh

echo ""
echo "🎉 Installation complete!"
echo ""
echo "To run the app:"
echo "  ./run_app.sh"
echo ""
echo "Or manually:"
echo "  source etsy_env/bin/activate"
echo "  python3 etsy_cross_poster.py"
echo ""