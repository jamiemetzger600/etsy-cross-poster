# Etsy Cross-Poster

A desktop application that fetches Etsy listing data and automatically posts it to multiple social media platforms (Facebook, Pinterest, Instagram).

## Features

- **Advanced Etsy Scraping**: Robust data extraction using multiple methods (JSON-LD, HTML selectors, meta tags)
- **Image Preview**: View and navigate through listing images
- **Editable Content**: Modify title, description, price, and tags before posting
- **Multi-Platform Posting**: Post to Facebook, Pinterest, and Instagram
- **Custom Messages**: Add platform-specific custom messages
- **Real-time Status**: Progress indicators and posting status updates

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd etsy-cross-poster
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp config_template.env .env
   ```
   Then edit `.env` with your API credentials (see Configuration section below).

## Configuration

### Social Media API Setup

#### Facebook
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app or use existing one
3. Get your access token from [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
4. Add the token to your `.env` file

#### Pinterest
1. Go to [Pinterest Developers](https://developers.pinterest.com/)
2. Create an app and get your access token
3. Create a board and get its ID
4. Add both to your `.env` file

#### Instagram
1. **Note**: Instagram posting requires a Business account and app approval
2. Go to [Instagram API Documentation](https://developers.facebook.com/docs/instagram-api/)
3. Set up Instagram Business API access
4. Get your access token and user ID
5. Add to your `.env` file

### Environment Variables

Copy `config_template.env` to `.env` and fill in your credentials:

```env
# Facebook
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token_here

# Pinterest
PINTEREST_ACCESS_TOKEN=your_pinterest_access_token_here
PINTEREST_BOARD_ID=your_pinterest_board_id_here

# Instagram
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token_here
INSTAGRAM_USER_ID=your_instagram_business_user_id_here
```

## Usage

1. **Run the application**:
   ```bash
   python etsy_cross_poster.py
   ```

2. **Fetch Etsy listing**:
   - Enter an Etsy listing URL in the input field
   - Click "Fetch Listing" to scrape the data

3. **Review and edit**:
   - Check the Preview tab to see extracted data
   - Navigate through images using arrow buttons
   - Edit title, price, description, or tags as needed

4. **Post to social media**:
   - Go to the Instagram/Pinterest/Facebook tab
   - Enter your API key/token
   - Add a custom message (optional)
   - Click "Post to [Platform]"

## Features Explained

### Advanced Scraping
The application uses multiple extraction methods to reliably get data from Etsy:
- JSON-LD structured data parsing
- HTML element selection with fallback selectors
- Meta tag extraction
- Image URL resolution and filtering

### Image Handling
- Automatically downloads and displays listing images
- Resizes images for preview (300x300px)
- Navigation between multiple images
- Uses the first image for social media posts

### Social Media Integration
- **Facebook**: Posts text and images to your timeline
- **Pinterest**: Creates pins on your specified board
- **Instagram**: Posts to Instagram Business accounts (requires approval)

## Troubleshooting

### Common Issues

1. **"Failed to fetch data" error**:
   - Check if the Etsy URL is valid and accessible
   - Some listings may have anti-scraping measures
   - Try a different listing URL

2. **Social media posting fails**:
   - Verify your API tokens are correct and not expired
   - Check that you have proper permissions
   - For Instagram, ensure you have a Business account

3. **Missing dependencies**:
   ```bash
   pip install --upgrade -r requirements.txt
   ```

### API Rate Limits
- Be mindful of API rate limits for each platform
- Facebook: 200 calls per hour per user
- Pinterest: 1000 requests per hour
- Instagram: Varies based on app approval

## Dependencies

- `tkinter`: GUI framework
- `requests`: HTTP requests
- `beautifulsoup4`: HTML parsing
- `Pillow`: Image processing
- `python-dotenv`: Environment variable management
- `facebook-sdk`: Facebook API integration
- `selenium`: Web scraping (if needed)

## Legal Notice

This tool is for educational and personal use only. Please respect:
- Etsy's Terms of Service
- Social media platform policies
- Copyright and intellectual property rights
- Rate limits and fair usage policies

Always ensure you have the right to repost content and comply with all applicable terms of service.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is for educational purposes. Please review and comply with all relevant terms of service and legal requirements before use. 