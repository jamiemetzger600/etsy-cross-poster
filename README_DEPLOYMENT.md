# Etsy Cross-Poster - Cross-System Deployment Guide

## 🌐 Accessing Your App Across Different Systems

### **Method 1: GitHub (Recommended)**

#### **Setup Once:**
```bash
# Initialize git repository
git init

# Add all files (respects .gitignore)
git add .

# Create initial commit
git commit -m "Initial Etsy Cross-Poster commit"

# Create GitHub repository at github.com
# Then connect local to remote:
git remote add origin https://github.com/yourusername/etsy-cross-poster.git
git branch -M main
git push -u origin main
```

#### **Use on Any System:**
```bash
# Clone to new system
git clone https://github.com/yourusername/etsy-cross-poster.git
cd etsy-cross-poster

# Install and run
./install.sh  # (Mac/Linux) or install.bat (Windows)
./run_app.sh  # (Mac/Linux) or run_app.bat (Windows)
```

#### **Keep Systems in Sync:**
```bash
# Push changes from System A
git add .
git commit -m "Updated features"
git push

# Pull changes to System B
git pull
```

---

## 🎯 **Quick Setup Commands:**

### **First Time Setup (run in your project folder):**
```bash
cd /Users/jamiemetzger/etsy-cross-poster

# Initialize git
git init

# Add files
git add .

# Initial commit
git commit -m "Initial Etsy Cross-Poster with OAuth integration"

# Create repo on GitHub, then:
git remote add origin https://github.com/YOURUSERNAME/etsy-cross-poster.git
git branch -M main
git push -u origin main
```

### **On New System:**
```bash
# Clone
git clone https://github.com/YOURUSERNAME/etsy-cross-poster.git
cd etsy-cross-poster

# Install
chmod +x install.sh
./install.sh

# Run
./run_app.sh
```

---

## 🔒 **Security Considerations:**

### **✅ What Gets Synced:**
- ✅ Application code
- ✅ Installation scripts
- ✅ Documentation
- ✅ Configuration templates

### **🚫 What Stays Private:**
- 🚫 `.env` file (API keys)
- 🚫 `etsy_env/` folder (virtual environment)
- 🚫 Personal configuration

### **🔑 API Keys Handling:**
- Each system needs its own `.env` file
- Use the Settings tab to configure APIs
- Never commit `.env` to GitHub (protected by .gitignore)

---

## 🌟 **Alternative Options:**

### **GitHub Codespaces (Cloud Development):**
- Browser-based VS Code
- Run directly in GitHub
- Good for development, limited for GUI apps

### **Cloud VPS (Advanced):**
- Rent a cloud server
- Install desktop environment
- Access via VNC/RDP
- Overkill for this app

### **File Sync Services:**
- Google Drive, Dropbox, etc.
- Sync project folder across systems
- No version control
- Risk of conflicts

---

## 💡 **Recommended Workflow:**

1. **Use GitHub** for code synchronization
2. **Install Cursor locally** on each system you use
3. **Clone your repo** on each system
4. **Configure API keys locally** (never commit them)
5. **Push/pull changes** as needed

This gives you:
- ✅ Professional version control
- ✅ Access from anywhere
- ✅ Secure API key handling
- ✅ Easy sharing with others
- ✅ Full Cursor AI features locally

---

## 🚀 **Ready to Set Up GitHub?**

1. Create account at github.com
2. Create new repository: "etsy-cross-poster"
3. Run the setup commands above
4. Clone on other systems as needed

**GitHub is the industry standard for exactly this use case!** 🎯