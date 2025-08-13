# OAuth Setup Guide for Etsy Cross-Poster

## 🎯 What is OAuth?

OAuth is a secure way to log into social media platforms directly from the app. Instead of copying API keys manually, you just click "Login with Facebook" and the app handles everything automatically!

## 🚀 Benefits of OAuth Login

- ✅ **No manual API key copying**
- ✅ **Automatic token refresh**
- ✅ **More secure authentication**
- ✅ **Professional user experience**
- ✅ **One-click login**

## 📱 Setting Up OAuth Apps

To use OAuth login, you need to create "apps" on each platform. Don't worry - it's free and takes just a few minutes!

### **Facebook/Instagram OAuth Setup**

1. **Go to Facebook Developers**: https://developers.facebook.com/apps/
2. **Create New App**:
   - Choose "Consumer" app type
   - Enter app name: "My Etsy Cross-Poster"
   - Enter contact email
3. **Add Facebook Login**:
   - Go to App Dashboard
   - Click "Add Product" → "Facebook Login"
   - Click "Settings" under Facebook Login
4. **Configure Settings**:
   - Valid OAuth Redirect URIs: `http://localhost:8080/callback`
   - Client OAuth Login: Yes
   - Web OAuth Login: Yes
5. **Get Your App ID**:
   - Go to App Dashboard → Settings → Basic
   - Copy your "App ID" (you'll enter this in the app)

### **Instagram Setup** (uses same Facebook app)

1. **Add Instagram Product**:
   - In your Facebook app dashboard
   - Click "Add Product" → "Instagram Basic Display"
2. **Create Instagram App**:
   - Go to Instagram Basic Display → Basic Display
   - Click "Create New App"
   - Use the same App ID as Facebook

### **Etsy OAuth Setup** (Optional)

1. **Go to Etsy Developers**: https://www.etsy.com/developers/register
2. **Register Application**:
   - App Name: "My Etsy Cross-Poster"
   - Callback URL: `http://localhost:8080/callback`
3. **Get API Key**:
   - Copy your "Keystring" (API Key)

## 🎯 Using OAuth in the App

### **Easy Method:**
1. **Open Settings Tab**
2. **Click "🔐 Login with Facebook (OAuth)"**
3. **Enter your App ID when prompted**
4. **Browser opens → Login to Facebook**
5. **Authorize the app**
6. **Return to app → Token saved automatically!**

### **First Time Setup:**
- You'll need to enter your App ID once
- The app remembers it for future logins
- Tokens are saved automatically

## 🔧 Troubleshooting

### **"App ID Required" Error:**
- You need to create a Facebook/Instagram app first
- Follow the setup steps above
- Use the "Manual: Get Access Token" option if OAuth seems too complex

### **"Redirect URI Mismatch" Error:**
- Make sure you added `http://localhost:8080/callback` to your app settings
- Check the spelling exactly

### **"App Not Approved" Error:**
- For testing, your app works with your personal account
- For public use, Facebook/Instagram apps need review
- Use "Development Mode" for personal use

## 💡 Recommendations

### **Start Simple:**
1. **Pinterest**: Use "Copy Content" feature (no OAuth needed)
2. **Facebook**: Set up OAuth (easier than Instagram)
3. **Instagram**: Use Facebook OAuth + Instagram permissions

### **For Advanced Users:**
- Set up all OAuth apps for seamless experience
- Submit apps for review for public use
- Use webhook endpoints for real-time updates

## 🎉 Once Set Up

After OAuth setup, your workflow becomes:

1. **Scrape Etsy listing** ✓
2. **Click "Login with Facebook"** ✓
3. **Post to social media** ✓
4. **Tokens refresh automatically** ✓

Much easier than managing API keys manually!

## 🆘 Still Need Help?

- **Manual Mode**: Use "Manual: Get Access Token" buttons
- **Pinterest**: Use the copy content feature
- **Documentation**: Each platform has detailed guides
- **Testing**: Start with Facebook (simplest setup)

OAuth makes the app much more professional and user-friendly once set up! 🚀