#!/bin/bash

# Etsy Cross-Poster Launcher Script
echo "Starting Etsy Cross-Poster..."

# Navigate to the app directory
cd /Users/jamiemetzger/etsy-cross-poster

# Activate virtual environment
source etsy_env/bin/activate

# Run the application
python3 etsy_cross_poster.py 