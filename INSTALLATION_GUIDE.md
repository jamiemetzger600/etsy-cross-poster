# Etsy Cross-Poster - Installation Guide

A desktop application that fetches Etsy listing data and posts it to multiple social media platforms (Facebook, Pinterest, Instagram).

## 📋 System Requirements

- **Python 3.8 or higher**
- **Internet connection**
- **Operating System**: macOS, Windows, or Linux

## 🚀 Installation

### **Method 1: Automatic Installation (Recommended)**

#### **For macOS/Linux:**
1. Extract the ZIP file to your desired location
2. Open Terminal and navigate to the extracted folder
3. Run the installation script:
   ```bash
   ./install.sh
   ```

#### **For Windows:**
1. Extract the ZIP file to your desired location
2. Double-click `install.bat` or run from Command Prompt:
   ```cmd
   install.bat
   ```

### **Method 2: Manual Installation**

1. **Install Python** (if not already installed):
   - **macOS**: Download from [python.org](https://www.python.org/downloads/)
   - **Windows**: Download from [python.org](https://www.python.org/downloads/)
   - **Linux**: `sudo apt install python3 python3-pip python3-venv`

2. **Extract files** to your desired location

3. **Open Terminal/Command Prompt** in the extracted folder

4. **Create virtual environment:**
   ```bash
   # macOS/Linux
   python3 -m venv etsy_env
   source etsy_env/bin/activate
   
   # Windows
   python -m venv etsy_env
   etsy_env\Scripts\activate
   ```

5. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

6. **Create configuration file:**
   ```bash
   # macOS/Linux
   cp config_template.env .env
   
   # Windows
   copy config_template.env .env
   ```

## 🎯 Running the Application

### **Easy Method:**
- **macOS/Linux**: `./run_app.sh`
- **Windows**: Double-click `run_app.bat`

### **Manual Method:**
```bash
# macOS/Linux
source etsy_env/bin/activate
python3 etsy_cross_poster.py

# Windows
etsy_env\Scripts\activate
python etsy_cross_poster.py
```

## ⚙️ Configuration

1. **Launch the application**
2. **Go to the "Settings" tab**
3. **Enter your social media API credentials**:
   - **Facebook**: Get token from [Facebook Graph Explorer](https://developers.facebook.com/tools/explorer/)
   - **Pinterest**: See Pinterest API Information button (complex setup)
   - **Instagram**: Requires Business account ([Instagram API](https://developers.facebook.com/docs/instagram-api/))
4. **Click "Save Settings"**

## 📱 Usage

1. **Find an Etsy listing URL**
2. **Paste it in the "Etsy Listing URL" field**
3. **Click "Fetch Listing"**
4. **Review the extracted data in the "Preview" tab**
5. **Edit content as needed**
6. **Go to social media tabs to post**
7. **For Pinterest**: Use "Copy Content for Manual Post" (recommended)

## 🔧 Troubleshooting

### **"Python not found" error:**
- Install Python 3.8+ from [python.org](https://www.python.org/downloads/)
- Make sure Python is added to PATH

### **"tkinter not found" error (macOS):**
```bash
brew install python-tk
```

### **"Failed to fetch data" from Etsy:**
- Try a different Etsy listing URL
- Wait a few minutes and try again (rate limiting)
- Use public listings with many reviews

### **Social media posting fails:**
- Verify API credentials in Settings tab
- Check that tokens haven't expired
- For Instagram: Ensure you have a Business account

## 📞 Support

- **Pinterest**: Use manual posting (copy content feature)
- **Facebook/Instagram**: Easier API setup, recommended starting point
- **Rate limits**: Wait between requests if you get errors

## 📄 License

This tool is for educational and personal use only. Please respect:
- Etsy's Terms of Service
- Social media platform policies
- Copyright and intellectual property rights
- API rate limits and fair usage policies

## 🎉 Enjoy!

Your Etsy Cross-Poster is ready to help you efficiently share your listings across social media platforms!