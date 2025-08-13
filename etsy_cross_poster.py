import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime
import threading
from PIL import Image, ImageTk
import urllib.request
from io import BytesIO
import re
import webbrowser
import tkinter.simpledialog
from dotenv import load_dotenv
from etsy_scraper import EtsyScraper
from oauth_manager import OAuthManager

# Load environment variables
load_dotenv()

class EtsyCrossPoster:
    def __init__(self, root):
        self.root = root
        self.root.title("Etsy Cross-Poster")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize scraper and OAuth manager
        self.scraper = EtsyScraper()
        self.oauth_manager = OAuthManager()
        
        # Data storage
        self.etsy_data = {}
        self.images = []
        self.current_image_index = 0
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Etsy Cross-Poster", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Etsy URL input
        ttk.Label(main_frame, text="Etsy Listing URL:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=60)
        self.url_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        fetch_btn = ttk.Button(main_frame, text="Fetch Listing", command=self.fetch_etsy_data)
        fetch_btn.grid(row=1, column=2, padx=(10, 0), pady=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Create tabs
        self.create_preview_tab()
        self.create_social_tabs()
        self.create_settings_tab()
        
        # Configure main_frame row weights
        main_frame.rowconfigure(3, weight=1)
        
    def create_preview_tab(self):
        # Preview tab
        preview_frame = ttk.Frame(self.notebook)
        self.notebook.add(preview_frame, text="Preview")
        
        # Left side - Image preview
        image_frame = ttk.LabelFrame(preview_frame, text="Images", padding="10")
        image_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        self.image_label = ttk.Label(image_frame, text="No images loaded")
        self.image_label.grid(row=0, column=0, pady=10)
        
        # Image navigation
        nav_frame = ttk.Frame(image_frame)
        nav_frame.grid(row=1, column=0, pady=10)
        
        self.prev_btn = ttk.Button(nav_frame, text="←", command=self.prev_image, state='disabled')
        self.prev_btn.grid(row=0, column=0, padx=5)
        
        self.image_counter = ttk.Label(nav_frame, text="0/0")
        self.image_counter.grid(row=0, column=1, padx=10)
        
        self.next_btn = ttk.Button(nav_frame, text="→", command=self.next_image, state='disabled')
        self.next_btn.grid(row=0, column=2, padx=5)
        
        # Right side - Details
        details_frame = ttk.LabelFrame(preview_frame, text="Listing Details", padding="10")
        details_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        ttk.Label(details_frame, text="Title:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.title_entry = ttk.Entry(details_frame, width=50)
        self.title_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Price
        ttk.Label(details_frame, text="Price:").grid(row=2, column=0, sticky=tk.W, pady=(10, 2))
        self.price_entry = ttk.Entry(details_frame, width=20)
        self.price_entry.grid(row=3, column=0, sticky=tk.W, pady=2)
        
        # Description
        ttk.Label(details_frame, text="Description:").grid(row=4, column=0, sticky=tk.W, pady=(10, 2))
        self.desc_text = scrolledtext.ScrolledText(details_frame, width=50, height=10)
        self.desc_text.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Tags
        ttk.Label(details_frame, text="Tags:").grid(row=6, column=0, sticky=tk.W, pady=(10, 2))
        self.tags_entry = ttk.Entry(details_frame, width=50)
        self.tags_entry.grid(row=7, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Configure grid weights
        preview_frame.columnconfigure(1, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        details_frame.columnconfigure(0, weight=1)
        
    def create_social_tabs(self):
        # Instagram tab
        instagram_frame = ttk.Frame(self.notebook)
        self.notebook.add(instagram_frame, text="Instagram")
        
        self.create_social_tab_content(instagram_frame, "Instagram")
        
        # Pinterest tab
        pinterest_frame = ttk.Frame(self.notebook)
        self.notebook.add(pinterest_frame, text="Pinterest")
        
        self.create_social_tab_content(pinterest_frame, "Pinterest")
        
        # Facebook tab
        facebook_frame = ttk.Frame(self.notebook)
        self.notebook.add(facebook_frame, text="Facebook")
        
        self.create_social_tab_content(facebook_frame, "Facebook")
        
    def create_social_tab_content(self, parent, platform):
        # Platform-specific settings
        settings_frame = ttk.LabelFrame(parent, text=f"{platform} Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # API Key/Token
        ttk.Label(settings_frame, text=f"{platform} API Key/Token:").grid(row=0, column=0, sticky=tk.W, pady=2)
        api_entry = ttk.Entry(settings_frame, width=50, show="*")
        api_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Custom message
        ttk.Label(settings_frame, text="Custom Message:").grid(row=2, column=0, sticky=tk.W, pady=(10, 2))
        message_text = scrolledtext.ScrolledText(settings_frame, width=50, height=5)
        message_text.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Post button and copy button for Pinterest
        button_frame_platform = ttk.Frame(settings_frame)
        button_frame_platform.grid(row=4, column=0, pady=10)
        
        if platform == "Pinterest":
            # Add copy content button for Pinterest
            copy_btn = ttk.Button(button_frame_platform, text="📋 Copy Content for Manual Post", 
                                 command=lambda: self.copy_pinterest_content())
            copy_btn.grid(row=0, column=0, padx=5)
            
            post_btn = ttk.Button(button_frame_platform, text="Post to Pinterest (API)", 
                                 command=lambda: self.post_to_social(platform))
            post_btn.grid(row=0, column=1, padx=5)
        else:
            post_btn = ttk.Button(button_frame_platform, text=f"Post to {platform}", 
                                 command=lambda: self.post_to_social(platform))
            post_btn.grid(row=0, column=0)
        
        # Status label
        status_label = ttk.Label(settings_frame, text="Ready to post")
        status_label.grid(row=5, column=0, pady=5)
        
        # Store references
        setattr(self, f"{platform.lower()}_api_entry", api_entry)
        setattr(self, f"{platform.lower()}_message_text", message_text)
        setattr(self, f"{platform.lower()}_status_label", status_label)
        
        settings_frame.columnconfigure(0, weight=1)
    
    def create_settings_tab(self):
        """Create a settings tab for API configuration"""
        settings_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(settings_frame, text="Settings")
        
        # Create scrollable frame
        canvas = tk.Canvas(settings_frame)
        scrollbar = ttk.Scrollbar(settings_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Title
        title_label = ttk.Label(scrollable_frame, text="API Configuration", font=('Arial', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Store API key entries for reference
        self.api_entries = {}
        
        # Facebook Settings
        facebook_frame = ttk.LabelFrame(scrollable_frame, text="Facebook Settings", padding="10")
        facebook_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(facebook_frame, text="Access Token:").grid(row=0, column=0, sticky=tk.W, pady=2)
        facebook_entry = ttk.Entry(facebook_frame, width=60, show="*")
        facebook_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        facebook_entry.insert(0, os.getenv('FACEBOOK_ACCESS_TOKEN', ''))
        self.api_entries['facebook'] = facebook_entry
        
        # Facebook OAuth and manual options
        facebook_oauth_btn = ttk.Button(facebook_frame, text="🔐 Login with Facebook (OAuth)", 
                                        command=self.facebook_oauth_login)
        facebook_oauth_btn.grid(row=2, column=0, sticky=tk.W, pady=2)
        
        facebook_link_btn = ttk.Button(facebook_frame, text="🔗 Manual: Get Access Token", 
                                       command=lambda: webbrowser.open("https://developers.facebook.com/tools/explorer/"))
        facebook_link_btn.grid(row=3, column=0, sticky=tk.W, pady=2)
        
        # Pinterest Settings
        pinterest_frame = ttk.LabelFrame(scrollable_frame, text="Pinterest Settings", padding="10")
        pinterest_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(pinterest_frame, text="Access Token:").grid(row=0, column=0, sticky=tk.W, pady=2)
        pinterest_entry = ttk.Entry(pinterest_frame, width=60, show="*")
        pinterest_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        pinterest_entry.insert(0, os.getenv('PINTEREST_ACCESS_TOKEN', ''))
        self.api_entries['pinterest'] = pinterest_entry
        
        ttk.Label(pinterest_frame, text="Board ID:").grid(row=2, column=0, sticky=tk.W, pady=2)
        pinterest_board_entry = ttk.Entry(pinterest_frame, width=60)
        pinterest_board_entry.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        pinterest_board_entry.insert(0, os.getenv('PINTEREST_BOARD_ID', ''))
        self.api_entries['pinterest_board'] = pinterest_board_entry
        
        # Pinterest warning and info
        ttk.Label(pinterest_frame, text="⚠️  Pinterest API requires business verification and approval", 
                 foreground="orange").grid(row=4, column=0, sticky=tk.W, pady=2)
        
        pinterest_link_btn = ttk.Button(pinterest_frame, text="🔗 Pinterest Developer Portal", 
                                        command=lambda: webbrowser.open("https://developers.pinterest.com/docs/api/v5/"))
        pinterest_link_btn.grid(row=5, column=0, sticky=tk.W, pady=2)
        
        pinterest_info_btn = ttk.Button(pinterest_frame, text="ℹ️  Pinterest API Information", 
                                       command=self.show_pinterest_info)
        pinterest_info_btn.grid(row=6, column=0, sticky=tk.W, pady=2)
        
        pinterest_board_btn = ttk.Button(pinterest_frame, text="❓ How to find Board ID", 
                                        command=lambda: messagebox.showinfo("Pinterest Board ID", 
                                        "To find your Board ID:\n\n1. Go to pinterest.com\n2. Open your board\n3. Copy the URL\n4. The Board ID is the numbers at the end\n\nExample: pinterest.com/username/board-name/123456789\nBoard ID: 123456789"))
        pinterest_board_btn.grid(row=7, column=0, sticky=tk.W, pady=2)
        
        # Instagram Settings
        instagram_frame = ttk.LabelFrame(scrollable_frame, text="Instagram Settings", padding="10")
        instagram_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(instagram_frame, text="Access Token:").grid(row=0, column=0, sticky=tk.W, pady=2)
        instagram_entry = ttk.Entry(instagram_frame, width=60, show="*")
        instagram_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        instagram_entry.insert(0, os.getenv('INSTAGRAM_ACCESS_TOKEN', ''))
        self.api_entries['instagram'] = instagram_entry
        
        ttk.Label(instagram_frame, text="User ID:").grid(row=2, column=0, sticky=tk.W, pady=2)
        instagram_user_entry = ttk.Entry(instagram_frame, width=60)
        instagram_user_entry.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        instagram_user_entry.insert(0, os.getenv('INSTAGRAM_USER_ID', ''))
        self.api_entries['instagram_user'] = instagram_user_entry
        
        ttk.Label(instagram_frame, text="⚠️  Note: Instagram posting requires Business account and app approval", 
                 foreground="orange").grid(row=4, column=0, sticky=tk.W, pady=2)
        
        # Instagram OAuth and manual options  
        instagram_oauth_btn = ttk.Button(instagram_frame, text="🔐 Login with Instagram (OAuth)", 
                                        command=self.instagram_oauth_login)
        instagram_oauth_btn.grid(row=5, column=0, sticky=tk.W, pady=2)
        
        instagram_link_btn = ttk.Button(instagram_frame, text="🔗 Manual: Get Access Token", 
                                       command=lambda: webbrowser.open("https://developers.facebook.com/docs/instagram-api/"))
        instagram_link_btn.grid(row=6, column=0, sticky=tk.W, pady=2)
        
        # Save/Test buttons
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        save_btn = ttk.Button(button_frame, text="Save Settings", command=self.save_api_settings)
        save_btn.grid(row=0, column=0, padx=5)
        
        test_btn = ttk.Button(button_frame, text="Test Connections", command=self.test_api_connections)
        test_btn.grid(row=0, column=1, padx=5)
        
        # Status label
        self.settings_status_label = ttk.Label(scrollable_frame, text="Ready")
        self.settings_status_label.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Configure grid weights
        for frame in [facebook_frame, pinterest_frame, instagram_frame]:
            frame.columnconfigure(0, weight=1)
        scrollable_frame.columnconfigure(0, weight=1)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def save_api_settings(self):
        """Save API settings to environment variables"""
        try:
            # Create/update .env file content
            env_content = []
            
            # Read existing .env file if it exists
            env_file_path = '.env'
            if os.path.exists(env_file_path):
                with open(env_file_path, 'r') as f:
                    lines = f.readlines()
                    
                # Filter out the API keys we're updating
                for line in lines:
                    if not any(key in line for key in ['FACEBOOK_ACCESS_TOKEN', 'PINTEREST_ACCESS_TOKEN', 'PINTEREST_BOARD_ID', 'INSTAGRAM_ACCESS_TOKEN', 'INSTAGRAM_USER_ID']):
                        env_content.append(line.strip())
            
            # Add updated API keys
            env_content.extend([
                f"FACEBOOK_ACCESS_TOKEN={self.api_entries['facebook'].get()}",
                f"PINTEREST_ACCESS_TOKEN={self.api_entries['pinterest'].get()}",
                f"PINTEREST_BOARD_ID={self.api_entries['pinterest_board'].get()}",
                f"INSTAGRAM_ACCESS_TOKEN={self.api_entries['instagram'].get()}",
                f"INSTAGRAM_USER_ID={self.api_entries['instagram_user'].get()}"
            ])
            
            # Write back to .env file
            with open(env_file_path, 'w') as f:
                f.write('\n'.join(env_content))
            
            # Update environment variables for current session
            os.environ['FACEBOOK_ACCESS_TOKEN'] = self.api_entries['facebook'].get()
            os.environ['PINTEREST_ACCESS_TOKEN'] = self.api_entries['pinterest'].get()
            os.environ['PINTEREST_BOARD_ID'] = self.api_entries['pinterest_board'].get()
            os.environ['INSTAGRAM_ACCESS_TOKEN'] = self.api_entries['instagram'].get()
            os.environ['INSTAGRAM_USER_ID'] = self.api_entries['instagram_user'].get()
            
            # Update the social media tab entries
            self.update_social_tab_entries()
            
            self.settings_status_label.configure(text="Settings saved successfully!", foreground="green")
            
        except Exception as e:
            self.settings_status_label.configure(text=f"Error saving settings: {str(e)}", foreground="red")
    
    def update_social_tab_entries(self):
        """Update API entries in social media tabs with saved values"""
        try:
            if hasattr(self, 'facebook_api_entry'):
                self.facebook_api_entry.delete(0, tk.END)
                self.facebook_api_entry.insert(0, self.api_entries['facebook'].get())
            
            if hasattr(self, 'pinterest_api_entry'):
                self.pinterest_api_entry.delete(0, tk.END)
                self.pinterest_api_entry.insert(0, self.api_entries['pinterest'].get())
            
            if hasattr(self, 'instagram_api_entry'):
                self.instagram_api_entry.delete(0, tk.END)
                self.instagram_api_entry.insert(0, self.api_entries['instagram'].get())
                
        except Exception as e:
            print(f"Error updating social tab entries: {e}")
    
    def test_api_connections(self):
        """Test API connections"""
        self.settings_status_label.configure(text="Testing connections...", foreground="blue")
        
        # This is a simplified test - in a real implementation you'd make actual API calls
        results = []
        
        # Check if tokens are provided
        if self.api_entries['facebook'].get():
            results.append("Facebook: Token provided ✓")
        else:
            results.append("Facebook: No token provided ✗")
            
        if self.api_entries['pinterest'].get() and self.api_entries['pinterest_board'].get():
            results.append("Pinterest: Token and Board ID provided ✓")
        else:
            results.append("Pinterest: Missing token or board ID ✗")
            
        if self.api_entries['instagram'].get() and self.api_entries['instagram_user'].get():
            results.append("Instagram: Token and User ID provided ✓")
        else:
            results.append("Instagram: Missing token or user ID ✗")
        
        result_text = "\n".join(results)
        messagebox.showinfo("Connection Test Results", result_text)
        self.settings_status_label.configure(text="Test completed", foreground="green")
    
    def show_pinterest_info(self):
        """Show detailed Pinterest API information"""
        info_text = """Pinterest API Requirements & Alternatives:

🔒 PINTEREST API CHALLENGES:
• Requires business account verification
• App review process (can take weeks)
• Limited to approved use cases
• Complex approval requirements

💡 EASIER ALTERNATIVES:
1. Manual Posting: Copy content and post manually
2. Browser Automation: Use tools like Selenium (advanced)
3. Third-party Services: Hootsuite, Buffer, Later
4. Pinterest Business Tools: Pinterest's own scheduling

📝 IF YOU WANT TO PROCEED:
1. Convert to Pinterest Business account
2. Apply for developer access
3. Submit app for review
4. Wait for approval (2-6 weeks)
5. Get access token after approval

💭 RECOMMENDATION:
For most users, manual posting or third-party
scheduling tools are much easier than Pinterest API.

Consider starting with Facebook and Instagram,
which have simpler API access."""

        messagebox.showinfo("Pinterest API Information", info_text)
    
    def facebook_oauth_login(self):
        """Handle Facebook OAuth login"""
        app_id = tkinter.simpledialog.askstring(
            "Facebook App Setup", 
            "Enter your Facebook App ID:\n\n(If you don't have one, click 'Manual: Get Access Token' first\nto set up a Facebook app)"
        )
        
        if app_id:
            self.settings_status_label.configure(text="Starting Facebook login...", foreground="blue")
            success = self.oauth_manager.start_oauth_flow('facebook', app_id, self.on_oauth_success)
            if not success:
                self.settings_status_label.configure(text="Facebook login setup required", foreground="orange")
    
    def instagram_oauth_login(self):
        """Handle Instagram OAuth login"""
        app_id = tkinter.simpledialog.askstring(
            "Instagram App Setup", 
            "Enter your Instagram/Facebook App ID:\n\n(Instagram uses the same app as Facebook.\nIf you don't have one, set up Facebook first)"
        )
        
        if app_id:
            self.settings_status_label.configure(text="Starting Instagram login...", foreground="blue")
            success = self.oauth_manager.start_oauth_flow('instagram', app_id, self.on_oauth_success)
            if not success:
                self.settings_status_label.configure(text="Instagram login setup required", foreground="orange")
    
    def on_oauth_success(self, platform, token_data):
        """Handle successful OAuth authentication"""
        try:
            access_token = token_data.get('access_token')
            if access_token:
                # Update the appropriate entry field
                if platform == 'facebook' and 'facebook' in self.api_entries:
                    self.api_entries['facebook'].delete(0, tk.END)
                    self.api_entries['facebook'].insert(0, access_token)
                elif platform == 'instagram' and 'instagram' in self.api_entries:
                    self.api_entries['instagram'].delete(0, tk.END)
                    self.api_entries['instagram'].insert(0, access_token)
                
                # Save automatically
                self.save_api_settings()
                
                # Update status
                self.settings_status_label.configure(
                    text=f"✅ {platform.title()} login successful!", 
                    foreground="green"
                )
                
                # Show success message
                messagebox.showinfo(
                    "OAuth Success", 
                    f"Successfully logged in to {platform.title()}!\n\nYour access token has been saved automatically."
                )
            else:
                raise ValueError("No access token received")
                
        except Exception as e:
            self.settings_status_label.configure(
                text=f"❌ {platform.title()} login failed", 
                foreground="red"
            )
            messagebox.showerror("OAuth Error", f"Failed to save {platform} token: {str(e)}")
    
    def copy_pinterest_content(self):
        """Copy formatted content for manual Pinterest posting"""
        try:
            # Get content from the preview tab
            title = self.title_entry.get() if hasattr(self, 'title_entry') else "No title"
            price = self.price_entry.get() if hasattr(self, 'price_entry') else ""
            description = self.desc_text.get(1.0, tk.END).strip() if hasattr(self, 'desc_text') else "No description"
            tags = self.tags_entry.get() if hasattr(self, 'tags_entry') else ""
            
            # Get custom message from Pinterest tab
            custom_message = self.pinterest_message_text.get(1.0, tk.END).strip() if hasattr(self, 'pinterest_message_text') else ""
            
            # Format content for Pinterest
            pinterest_content = f"{title}\n\n"
            if price:
                pinterest_content += f"💰 Price: {price}\n\n"
            if custom_message:
                pinterest_content += f"{custom_message}\n\n"
            pinterest_content += f"{description[:450]}..."  # Pinterest has character limits
            if tags:
                # Convert tags to hashtags
                tag_list = [tag.strip() for tag in tags.split(',')]
                hashtags = ' '.join([f"#{tag.replace(' ', '')}" for tag in tag_list[:10]])  # Limit hashtags
                pinterest_content += f"\n\n{hashtags}"
            
            # Copy to clipboard
            self.root.clipboard_clear()
            self.root.clipboard_append(pinterest_content)
            
            # Show preview and instructions
            preview_text = f"""Content copied to clipboard!

PINTEREST POSTING INSTRUCTIONS:
1. Go to pinterest.com
2. Click the "+" button to create a pin
3. Upload your product image
4. Paste the copied text in the description
5. Add to your desired board

COPIED CONTENT:
{pinterest_content[:300]}...

The full content is now in your clipboard - just paste it!"""
            
            messagebox.showinfo("Pinterest Content Copied", preview_text)
            
            # Update status
            if hasattr(self, 'pinterest_status_label'):
                self.pinterest_status_label.configure(text="Content copied to clipboard!", foreground="green")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy content: {str(e)}")
        
    def fetch_etsy_data(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter an Etsy listing URL")
            return
            
        if not url.startswith("https://www.etsy.com/"):
            messagebox.showerror("Error", "Please enter a valid Etsy URL")
            return
        
        # Start progress bar
        self.progress.start()
        
        # Run in thread to avoid blocking GUI
        thread = threading.Thread(target=self._fetch_etsy_data_thread, args=(url,))
        thread.daemon = True
        thread.start()
        
    def _fetch_etsy_data_thread(self, url):
        try:
            # Use the advanced scraper
            data = self.scraper.scrape_listing(url)
            
            # Update GUI in main thread
            self.root.after(0, lambda: self.update_preview(data))
            
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to fetch data: {error_msg}"))
        finally:
            self.root.after(0, self.progress.stop)
    
    def update_preview(self, data):
        self.etsy_data = data
        
        # Update form fields
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, data.get('title', ''))
        
        self.price_entry.delete(0, tk.END)
        self.price_entry.insert(0, data.get('price', ''))
        
        self.desc_text.delete(1.0, tk.END)
        self.desc_text.insert(1.0, data.get('description', ''))
        
        self.tags_entry.delete(0, tk.END)
        self.tags_entry.insert(0, ', '.join(data.get('tags', [])))
        
        # Load images
        self.images = data.get('images', [])
        self.current_image_index = 0
        self.update_image_display()
        
        messagebox.showinfo("Success", "Etsy listing data fetched successfully!")
    
    def update_image_display(self):
        if not self.images:
            self.image_label.configure(text="No images available")
            self.image_counter.configure(text="0/0")
            self.prev_btn.configure(state='disabled')
            self.next_btn.configure(state='disabled')
            return
        
        try:
            # Download and display image
            url = self.images[self.current_image_index]
            response = requests.get(url)
            img_data = BytesIO(response.content)
            img = Image.open(img_data)
            
            # Resize for display
            img.thumbnail((300, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            self.image_label.configure(image=photo, text="")
            self.image_label.image = photo  # Keep a reference
            
            # Update counter and navigation
            self.image_counter.configure(text=f"{self.current_image_index + 1}/{len(self.images)}")
            self.prev_btn.configure(state='normal' if self.current_image_index > 0 else 'disabled')
            self.next_btn.configure(state='normal' if self.current_image_index < len(self.images) - 1 else 'disabled')
            
        except Exception as e:
            self.image_label.configure(text=f"Error loading image: {str(e)}")
    
    def prev_image(self):
        if self.current_image_index > 0:
            self.current_image_index -= 1
            self.update_image_display()
    
    def next_image(self):
        if self.current_image_index < len(self.images) - 1:
            self.current_image_index += 1
            self.update_image_display()
    
    def post_to_social(self, platform):
        if not self.etsy_data:
            messagebox.showerror("Error", "Please fetch Etsy data first")
            return
        
        # Get platform-specific data
        api_entry = getattr(self, f"{platform.lower()}_api_entry")
        message_text = getattr(self, f"{platform.lower()}_message_text")
        status_label = getattr(self, f"{platform.lower()}_status_label")
        
        api_key = api_entry.get().strip()
        custom_message = message_text.get(1.0, tk.END).strip()
        
        if not api_key:
            messagebox.showerror("Error", f"Please enter your {platform} API key/token")
            return
        
        # Update status
        status_label.configure(text="Posting...")
        
        # Run posting in thread
        thread = threading.Thread(target=self._post_to_social_thread, 
                                args=(platform, api_key, custom_message, status_label))
        thread.daemon = True
        thread.start()
    
    def _post_to_social_thread(self, platform, api_key, custom_message, status_label):
        try:
            # Prepare post data
            title = self.title_entry.get()
            price = self.price_entry.get()
            description = self.desc_text.get(1.0, tk.END).strip()
            tags = self.tags_entry.get()
            
            # Create post message
            post_message = f"{title}\n\n"
            if price:
                post_message += f"Price: {price}\n\n"
            if custom_message:
                post_message += f"{custom_message}\n\n"
            post_message += f"{description[:200]}..."
            if tags:
                post_message += f"\n\nTags: {tags}"
            
            # Get first image URL if available
            image_url = self.images[0] if self.images else None
            
            success = False
            
            if platform.lower() == 'facebook':
                success = self._post_to_facebook(api_key, post_message, image_url)
            elif platform.lower() == 'pinterest':
                success = self._post_to_pinterest(api_key, post_message, image_url, title)
            elif platform.lower() == 'instagram':
                success = self._post_to_instagram(api_key, post_message, image_url)
            
            if success:
                self.root.after(0, lambda: status_label.configure(text="Posted successfully!"))
                self.root.after(0, lambda: messagebox.showinfo("Success", f"Posted to {platform} successfully!"))
            else:
                self.root.after(0, lambda: status_label.configure(text="Posting failed"))
                self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to post to {platform}"))
            
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: status_label.configure(text="Posting failed"))
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to post to {platform}: {error_msg}"))
    
    def _post_to_facebook(self, access_token, message, image_url):
        """Post to Facebook using Facebook SDK"""
        try:
            import facebook
            
            graph = facebook.GraphAPI(access_token=access_token)
            
            if image_url:
                # Post with image
                response = graph.put_photo(image=image_url, message=message)
            else:
                # Post text only
                response = graph.put_object(parent_object='me', connection_name='feed', message=message)
            
            return response.get('id') is not None
            
        except ImportError:
            messagebox.showerror("Error", "Facebook SDK not installed. Run: pip install facebook-sdk")
            return False
        except Exception as e:
            print(f"Facebook posting error: {e}")
            return False
    
    def _post_to_pinterest(self, access_token, description, image_url, title):
        """Post to Pinterest using Pinterest API"""
        try:
            import requests
            
            # Pinterest API v5 endpoint
            url = "https://api.pinterest.com/v5/pins"
            
            headers = {
                'Authorization': f'Bearer {access_token}',
                'Content-Type': 'application/json'
            }
            
            data = {
                'board_id': os.getenv('PINTEREST_BOARD_ID'),  # User needs to set this
                'media_source': {
                    'source_type': 'image_url',
                    'url': image_url
                },
                'title': title,
                'description': description,
                'link': image_url  # You might want to link to the Etsy listing instead
            }
            
            response = requests.post(url, headers=headers, json=data)
            return response.status_code == 201
            
        except Exception as e:
            print(f"Pinterest posting error: {e}")
            return False
    
    def _post_to_instagram(self, access_token, message, image_url):
        """Post to Instagram using Instagram Basic Display API"""
        try:
            # Note: Instagram posting requires Instagram Business account and approval
            # This is a simplified implementation
            import requests
            
            # First, upload the image
            if not image_url:
                return False
            
            # Download image temporarily
            img_response = requests.get(image_url)
            
            # Instagram Graph API endpoint
            instagram_user_id = os.getenv('INSTAGRAM_USER_ID')  # User needs to set this
            
            # Create media container
            url = f"https://graph.facebook.com/v18.0/{instagram_user_id}/media"
            
            params = {
                'image_url': image_url,
                'caption': message,
                'access_token': access_token
            }
            
            response = requests.post(url, params=params)
            
            if response.status_code == 200:
                creation_id = response.json().get('id')
                
                # Publish the media
                publish_url = f"https://graph.facebook.com/v18.0/{instagram_user_id}/media_publish"
                publish_params = {
                    'creation_id': creation_id,
                    'access_token': access_token
                }
                
                publish_response = requests.post(publish_url, params=publish_params)
                return publish_response.status_code == 200
            
            return False
            
        except Exception as e:
            print(f"Instagram posting error: {e}")
            return False

def main():
    root = tk.Tk()
    app = EtsyCrossPoster(root)
    root.mainloop()

if __name__ == "__main__":
    main() 