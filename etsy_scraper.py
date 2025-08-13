import requests
from bs4 import BeautifulSoup
import json
import re
from urllib.parse import urljoin, urlparse
import time
import random

class EtsyScraper:
    def __init__(self):
        self.session = requests.Session()
        
        # Rotate between different realistic user agents
        self.user_agents = [
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0'
        ]
        
        self.session.headers.update({
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0'
        })
    
    def scrape_listing(self, url):
        """Scrape Etsy listing data from URL"""
        try:
            # Random delay to appear more human-like
            time.sleep(random.uniform(1, 3))
            
            # Use random user agent
            self.session.headers['User-Agent'] = random.choice(self.user_agents)
            
            # Add some referrer spoofing
            self.session.headers['Referer'] = 'https://www.google.com/'
            
            response = self.session.get(url, timeout=30)
            
            # Handle different response codes
            if response.status_code == 403:
                raise Exception("Access forbidden by Etsy. Try a different listing or wait before trying again.")
            elif response.status_code == 404:
                raise Exception("Listing not found. Please check the URL.")
            elif response.status_code == 429:
                raise Exception("Rate limited by Etsy. Please wait before trying again.")
            
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Try multiple methods to extract data
            data = {}
            
            # Method 1: Try to find JSON-LD structured data
            json_ld = self._extract_json_ld(soup)
            if json_ld:
                data.update(json_ld)
            
            # Method 2: Extract from HTML elements
            html_data = self._extract_from_html(soup)
            data.update(html_data)
            
            # Method 3: Extract from meta tags
            meta_data = self._extract_from_meta(soup)
            data.update(meta_data)
            
            # Method 4: Extract images
            data['images'] = self._extract_images(soup, url)
            
            # Method 5: Extract tags
            data['tags'] = self._extract_tags(soup)
            
            # Clean and validate data
            data = self._clean_data(data)
            
            return data
            
        except requests.exceptions.Timeout:
            raise Exception("Request timed out. Please try again.")
        except requests.exceptions.ConnectionError:
            raise Exception("Connection error. Please check your internet connection.")
        except Exception as e:
            if "Access forbidden" in str(e) or "Rate limited" in str(e) or "not found" in str(e):
                raise e
            else:
                raise Exception(f"Failed to scrape Etsy listing: {str(e)}")
    
    def _extract_json_ld(self, soup):
        """Extract structured data from JSON-LD scripts"""
        data = {}
        
        # Find JSON-LD scripts
        scripts = soup.find_all('script', type='application/ld+json')
        
        for script in scripts:
            try:
                json_data = json.loads(script.string)
                
                # Handle different JSON-LD structures
                if isinstance(json_data, dict):
                    if json_data.get('@type') == 'Product':
                        data['title'] = json_data.get('name', '')
                        data['description'] = json_data.get('description', '')
                        data['price'] = json_data.get('offers', {}).get('price', '')
                        data['currency'] = json_data.get('offers', {}).get('priceCurrency', '')
                        
                elif isinstance(json_data, list):
                    for item in json_data:
                        if isinstance(item, dict) and item.get('@type') == 'Product':
                            data['title'] = item.get('name', '')
                            data['description'] = item.get('description', '')
                            data['price'] = item.get('offers', {}).get('price', '')
                            data['currency'] = item.get('offers', {}).get('priceCurrency', '')
                            break
                            
            except (json.JSONDecodeError, KeyError):
                continue
        
        return data
    
    def _extract_from_html(self, soup):
        """Extract data from HTML elements"""
        data = {}
        
        # Title - multiple selectors
        title_selectors = [
            'h1[data-test-id="listing-page-title"]',
            'h1.wt-text-heading-01',
            'h1.wt-text-heading-02',
            'h1[class*="title"]',
            'h1'
        ]
        
        for selector in title_selectors:
            try:
                title_elem = soup.select_one(selector)
                if title_elem and title_elem.get_text():
                    data['title'] = title_elem.get_text().strip()
                    break
            except Exception:
                continue
        
        # Price - multiple selectors
        price_selectors = [
            'span[data-test-id="listing-page-price"]',
            '.wt-text-title-03 .wt-text-caption',
            '.wt-text-title-03 .wt-text-heading-03',
            '[class*="price"]',
            '.wt-text-caption'
        ]
        
        for selector in price_selectors:
            try:
                price_elem = soup.select_one(selector)
                if price_elem and price_elem.get_text():
                    price_text = price_elem.get_text().strip()
                    if any(char.isdigit() for char in price_text):
                        data['price'] = price_text
                        break
            except Exception:
                continue
        
        # Description - multiple selectors
        desc_selectors = [
            'div[data-test-id="listing-page-description"]',
            '.wt-text-body-01',
            '[class*="description"]',
            '.wt-text-caption'
        ]
        
        for selector in desc_selectors:
            try:
                desc_elem = soup.select_one(selector)
                if desc_elem and desc_elem.get_text():
                    desc_text = desc_elem.get_text().strip()
                    if len(desc_text) > 50:  # Likely a description
                        data['description'] = desc_text
                        break
            except Exception:
                continue
        
        return data
    
    def _extract_from_meta(self, soup):
        """Extract data from meta tags"""
        data = {}
        
        # Title from meta
        title_meta = soup.find('meta', property='og:title')
        if title_meta and not data.get('title'):
            data['title'] = title_meta.get('content', '')
        
        # Description from meta
        desc_meta = soup.find('meta', property='og:description')
        if desc_meta and not data.get('description'):
            data['description'] = desc_meta.get('content', '')
        
        # Price from meta
        price_meta = soup.find('meta', property='product:price:amount')
        if price_meta and not data.get('price'):
            data['price'] = price_meta.get('content', '')
        
        return data
    
    def _extract_images(self, soup, base_url):
        """Extract image URLs"""
        images = []
        
        # Method 1: Look for structured data images
        scripts = soup.find_all('script', type='application/ld+json')
        for script in scripts:
            try:
                if script.string:
                    json_data = json.loads(script.string)
                    if isinstance(json_data, dict) and json_data.get('@type') == 'Product':
                        image_data = json_data.get('image', [])
                        if isinstance(image_data, list):
                            for img in image_data:
                                if isinstance(img, str):
                                    images.append(img)
                        elif isinstance(image_data, str):
                            images.append(image_data)
                    elif isinstance(json_data, list):
                        for item in json_data:
                            if isinstance(item, dict) and item.get('@type') == 'Product':
                                image_data = item.get('image', [])
                                if isinstance(image_data, list):
                                    for img in image_data:
                                        if isinstance(img, str):
                                            images.append(img)
                                elif isinstance(image_data, str):
                                    images.append(image_data)
                                break
            except (json.JSONDecodeError, KeyError, TypeError):
                continue
        
        # Method 2: Look for og:image meta tags
        og_images = soup.find_all('meta', property='og:image')
        for og_img in og_images:
            img_url = og_img.get('content', '')
            if img_url and isinstance(img_url, str) and img_url not in images:
                images.append(img_url)
        
        # Method 3: Look for img tags with specific classes
        img_selectors = [
            'img[data-test-id="listing-page-image"]',
            'img[class*="listing"]',
            'img[class*="image"]',
            '.wt-image img'
        ]
        
        for selector in img_selectors:
            img_elements = soup.select(selector)
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and isinstance(src, str):
                    # Convert relative URLs to absolute
                    if src.startswith('//'):
                        src = 'https:' + src
                    elif src.startswith('/'):
                        src = urljoin(base_url, src)
                    
                    if src not in images and not src.endswith('placeholder'):
                        images.append(src)
        
        # Method 4: Look for any img tags with reasonable src
        all_imgs = soup.find_all('img')
        for img in all_imgs:
            src = img.get('src') or img.get('data-src')
            if src and isinstance(src, str):
                # Convert relative URLs to absolute
                if src.startswith('//'):
                    src = 'https:' + src
                elif src.startswith('/'):
                    src = urljoin(base_url, src)
                
                # Filter for likely product images
                if (src not in images and 
                    not src.endswith('placeholder') and
                    not 'avatar' in src.lower() and
                    not 'icon' in src.lower() and
                    ('etsy' in src or 'etsystatic' in src)):
                    images.append(src)
        
        return images[:10]  # Limit to 10 images
    
    def _extract_tags(self, soup):
        """Extract tags/categories"""
        tags = []
        
        # Method 1: Look for tag links
        tag_selectors = [
            'a[data-test-id="listing-page-tag"]',
            'a[class*="tag"]',
            '.wt-text-caption a'
        ]
        
        for selector in tag_selectors:
            tag_elements = soup.select(selector)
            for tag in tag_elements:
                tag_text = tag.get_text().strip()
                if tag_text and tag_text not in tags:
                    tags.append(tag_text)
        
        # Method 2: Look for breadcrumb navigation
        breadcrumbs = soup.find_all('a', class_=re.compile(r'breadcrumb|nav'))
        for breadcrumb in breadcrumbs:
            breadcrumb_text = breadcrumb.get_text().strip()
            if breadcrumb_text and breadcrumb_text not in tags:
                tags.append(breadcrumb_text)
        
        return tags[:10]  # Limit to 10 tags
    
    def _clean_data(self, data):
        """Clean and validate extracted data"""
        cleaned = {}
        
        # Clean title
        if data.get('title'):
            cleaned['title'] = data['title'].strip()
            if len(cleaned['title']) > 100:
                cleaned['title'] = cleaned['title'][:97] + '...'
        
        # Clean price
        if data.get('price'):
            price = data['price'].strip()
            # Remove currency symbols and clean up
            price = re.sub(r'[^\d.,]', '', price)
            if price:
                cleaned['price'] = price
        
        # Clean description
        if data.get('description'):
            desc = data['description'].strip()
            # Remove extra whitespace
            desc = re.sub(r'\s+', ' ', desc)
            cleaned['description'] = desc
        
        # Clean images - ensure all are strings and valid URLs
        if data.get('images'):
            cleaned_images = []
            for img in data['images']:
                if isinstance(img, str) and img.startswith('http'):
                    cleaned_images.append(img)
            cleaned['images'] = cleaned_images
        
        # Clean tags
        if data.get('tags'):
            cleaned['tags'] = [tag.strip() for tag in data['tags'] if tag.strip()]
        
        return cleaned

# Example usage
if __name__ == "__main__":
    scraper = EtsyScraper()
    
    # Test with a sample Etsy URL
    test_url = "https://www.etsy.com/listing/123456789/sample-listing"
    
    try:
        data = scraper.scrape_listing(test_url)
        print("Extracted data:")
        print(json.dumps(data, indent=2))
    except Exception as e:
        print(f"Error: {e}") 