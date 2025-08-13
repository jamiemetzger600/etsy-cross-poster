"""
OAuth Manager for Etsy Cross-Poster
Handles OAuth authentication flows for social media platforms
"""

import tkinter as tk
from tkinter import messagebox
import webbrowser
import urllib.parse
import requests
import json
import secrets
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import time
from urllib.parse import parse_qs, urlparse

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    """Handle OAuth callback from platforms"""
    
    def do_GET(self):
        """Handle GET request from OAuth callback"""
        try:
            # Parse the callback URL
            parsed_url = urlparse(self.path)
            query_params = parse_qs(parsed_url.query)
            
            # Store the authorization code
            if 'code' in query_params:
                self.server.auth_code = query_params['code'][0]
                self.server.auth_state = query_params.get('state', [None])[0]
                
                # Send success response
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                
                success_html = """
                <html>
                <head><title>Authorization Successful</title></head>
                <body style="font-family: Arial, sans-serif; text-align: center; padding: 50px;">
                    <h1 style="color: #4CAF50;">✅ Authorization Successful!</h1>
                    <p>You can now close this window and return to the Etsy Cross-Poster app.</p>
                    <script>
                        setTimeout(function(){ window.close(); }, 3000);
                    </script>
                </body>
                </html>
                """
                self.wfile.write(success_html.encode())
                
            elif 'error' in query_params:
                # Handle error
                error = query_params['error'][0]
                self.server.auth_error = error
                
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                
                error_html = f"""
                <html>
                <head><title>Authorization Failed</title></head>
                <body style="font-family: Arial, sans-serif; text-align: center; padding: 50px;">
                    <h1 style="color: #f44336;">❌ Authorization Failed</h1>
                    <p>Error: {error}</p>
                    <p>Please try again or check your account settings.</p>
                </body>
                </html>
                """
                self.wfile.write(error_html.encode())
                
        except Exception as e:
            print(f"Callback handler error: {e}")
    
    def log_message(self, format, *args):
        """Suppress log messages"""
        pass

class OAuthManager:
    """Manage OAuth flows for different platforms"""
    
    def __init__(self):
        self.callback_port = 8080
        self.callback_server = None
        self.callback_thread = None
        
        # OAuth configurations
        self.oauth_configs = {
            'facebook': {
                'client_id': 'YOUR_FACEBOOK_APP_ID',  # Users need to create app
                'scope': 'pages_manage_posts,pages_read_engagement,publish_actions',
                'auth_url': 'https://www.facebook.com/v18.0/dialog/oauth',
                'token_url': 'https://graph.facebook.com/v18.0/oauth/access_token'
            },
            'instagram': {
                'client_id': 'YOUR_INSTAGRAM_APP_ID',  # Same as Facebook
                'scope': 'instagram_basic,instagram_content_publish',
                'auth_url': 'https://api.instagram.com/oauth/authorize',
                'token_url': 'https://api.instagram.com/oauth/access_token'
            },
            'etsy': {
                'client_id': 'YOUR_ETSY_APP_ID',
                'scope': 'shops_r shops_w listings_r listings_w',
                'auth_url': 'https://www.etsy.com/oauth/connect',
                'token_url': 'https://api.etsy.com/v3/public/oauth/token'
            }
        }
    
    def start_oauth_flow(self, platform, app_id=None, success_callback=None):
        """Start OAuth flow for a platform"""
        try:
            if platform not in self.oauth_configs:
                raise ValueError(f"Platform {platform} not supported")
            
            config = self.oauth_configs[platform].copy()
            
            # Use provided app ID or default
            if app_id:
                config['client_id'] = app_id
            
            # Check if app ID is configured
            if config['client_id'].startswith('YOUR_'):
                self._show_app_setup_dialog(platform)
                return False
            
            # Generate state for security
            state = secrets.token_urlsafe(32)
            
            # Start callback server
            self._start_callback_server()
            
            # Build authorization URL
            redirect_uri = f"http://localhost:{self.callback_port}/callback"
            
            auth_params = {
                'client_id': config['client_id'],
                'redirect_uri': redirect_uri,
                'scope': config['scope'],
                'state': state,
                'response_type': 'code'
            }
            
            auth_url = f"{config['auth_url']}?{urllib.parse.urlencode(auth_params)}"
            
            # Open browser
            webbrowser.open(auth_url)
            
            # Wait for callback
            self._wait_for_callback(platform, config, redirect_uri, state, success_callback)
            
            return True
            
        except Exception as e:
            messagebox.showerror("OAuth Error", f"Failed to start OAuth flow: {str(e)}")
            return False
    
    def _start_callback_server(self):
        """Start HTTP server to handle OAuth callback"""
        try:
            self.callback_server = HTTPServer(('localhost', self.callback_port), OAuthCallbackHandler)
            self.callback_server.auth_code = None
            self.callback_server.auth_error = None
            self.callback_server.auth_state = None
            
            # Start server in background thread
            self.callback_thread = threading.Thread(target=self.callback_server.serve_forever)
            self.callback_thread.daemon = True
            self.callback_thread.start()
            
        except Exception as e:
            raise Exception(f"Failed to start callback server: {e}")
    
    def _wait_for_callback(self, platform, config, redirect_uri, state, success_callback):
        """Wait for OAuth callback and exchange code for token"""
        def check_callback():
            timeout = 300  # 5 minutes timeout
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                if self.callback_server.auth_code:
                    # Verify state
                    if self.callback_server.auth_state != state:
                        messagebox.showerror("OAuth Error", "Invalid state parameter. Possible security issue.")
                        return
                    
                    # Exchange code for token
                    token_data = self._exchange_code_for_token(
                        platform, config, self.callback_server.auth_code, redirect_uri
                    )
                    
                    if token_data and success_callback:
                        success_callback(platform, token_data)
                    
                    # Stop server
                    self.callback_server.shutdown()
                    return
                
                elif self.callback_server.auth_error:
                    messagebox.showerror("OAuth Error", f"Authorization failed: {self.callback_server.auth_error}")
                    self.callback_server.shutdown()
                    return
                
                time.sleep(1)
            
            # Timeout
            messagebox.showerror("OAuth Timeout", "Authorization timed out. Please try again.")
            if self.callback_server:
                self.callback_server.shutdown()
        
        # Start checking in background thread
        check_thread = threading.Thread(target=check_callback)
        check_thread.daemon = True
        check_thread.start()
    
    def _exchange_code_for_token(self, platform, config, auth_code, redirect_uri):
        """Exchange authorization code for access token"""
        try:
            token_data = {
                'client_id': config['client_id'],
                'redirect_uri': redirect_uri,
                'code': auth_code,
                'grant_type': 'authorization_code'
            }
            
            # Add client secret (users need to provide this)
            client_secret = self._get_client_secret(platform)
            if not client_secret:
                return None
            
            token_data['client_secret'] = client_secret
            
            response = requests.post(config['token_url'], data=token_data)
            
            if response.status_code == 200:
                return response.json()
            else:
                messagebox.showerror("Token Error", f"Failed to get access token: {response.text}")
                return None
                
        except Exception as e:
            messagebox.showerror("Token Error", f"Error exchanging code for token: {str(e)}")
            return None
    
    def _get_client_secret(self, platform):
        """Get client secret for platform (simplified - in real app this would be stored securely)"""
        # In a real app, this would prompt user or retrieve from secure storage
        secret = tk.simpledialog.askstring(
            f"{platform.title()} Client Secret",
            f"Enter your {platform.title()} app client secret:",
            show='*'
        )
        return secret
    
    def _show_app_setup_dialog(self, platform):
        """Show dialog explaining how to set up OAuth app"""
        setup_info = {
            'facebook': {
                'url': 'https://developers.facebook.com/apps/',
                'steps': [
                    "1. Go to Facebook Developers",
                    "2. Create a new app",
                    "3. Add Facebook Login product",
                    "4. Set redirect URI: http://localhost:8080/callback",
                    "5. Get your App ID and App Secret"
                ]
            },
            'instagram': {
                'url': 'https://developers.facebook.com/apps/',
                'steps': [
                    "1. Use same Facebook app",
                    "2. Add Instagram Basic Display",
                    "3. Configure Instagram test users",
                    "4. Set redirect URI: http://localhost:8080/callback",
                    "5. Submit for review (for production)"
                ]
            },
            'etsy': {
                'url': 'https://www.etsy.com/developers/register',
                'steps': [
                    "1. Go to Etsy Developers",
                    "2. Register your application",
                    "3. Set callback URL: http://localhost:8080/callback",
                    "4. Get your API Key (Client ID)",
                    "5. Get your Shared Secret"
                ]
            }
        }
        
        info = setup_info.get(platform, {})
        steps_text = '\n'.join(info.get('steps', []))
        
        message = f"""To use {platform.title()} login, you need to set up an OAuth app:

{steps_text}

Would you like to open the developer portal now?"""
        
        if messagebox.askyesno(f"{platform.title()} Setup Required", message):
            webbrowser.open(info.get('url', ''))

# Example usage in main app
def integrate_oauth_into_settings_tab():
    """Integration example for the main app"""
    
    def on_oauth_success(platform, token_data):
        """Called when OAuth is successful"""
        access_token = token_data.get('access_token')
        if access_token:
            # Save token to settings
            messagebox.showinfo("Success", f"{platform.title()} login successful!")
            # Update the UI with the token
        else:
            messagebox.showerror("Error", f"Failed to get {platform} access token")
    
    # Add OAuth buttons to settings tab
    oauth_manager = OAuthManager()
    
    # Facebook OAuth button
    def facebook_login():
        app_id = tk.simpledialog.askstring("Facebook App ID", "Enter your Facebook App ID:")
        if app_id:
            oauth_manager.start_oauth_flow('facebook', app_id, on_oauth_success)
    
    # Instagram OAuth button
    def instagram_login():
        app_id = tk.simpledialog.askstring("Instagram App ID", "Enter your Instagram App ID:")
        if app_id:
            oauth_manager.start_oauth_flow('instagram', app_id, on_oauth_success)
    
    return {
        'facebook_login': facebook_login,
        'instagram_login': instagram_login,
        'oauth_manager': oauth_manager
    }