#!/bin/bash

echo "🐙 Setting up Etsy Cross-Poster for GitHub..."
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first:"
    echo "   macOS: xcode-select --install"
    echo "   Linux: sudo apt install git"
    exit 1
fi

echo "✅ Git found"

# Check if we're in a git repo
if [ -d ".git" ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing git repository..."
    git init
fi

# Add all files
echo "📁 Adding files to git..."
git add .

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit"
else
    echo "💾 Creating initial commit..."
    git commit -m "Initial Etsy Cross-Poster commit with OAuth integration"
fi

echo ""
echo "🎉 Local git setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Go to github.com and create a new repository"
echo "2. Name it: etsy-cross-poster"
echo "3. Copy the repository URL"
echo "4. Run these commands:"
echo ""
echo "   git remote add origin https://github.com/YOURUSERNAME/etsy-cross-poster.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "🌟 Then you can clone it on any other system!"
echo ""