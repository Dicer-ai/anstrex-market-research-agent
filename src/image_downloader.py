import requests
import os
from urllib.parse import urlparse
from PIL import Image
import hashlib
import logging
from typing import Dict, List, Optional

class ImageDownloader:
    """
    Download and store creative images locally to prevent URL changes
    """
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def generate_filename(self, url: str, creative_id: str) -> str:
        """
        Generate a unique filename for the image based on creative_id and URL
        """
        # Parse URL to get file extension
        parsed_url = urlparse(url)
        path = parsed_url.path
        
        # Try to get extension from URL
        if '.' in path:
            extension = path.split('.')[-1].lower()
            # Common image extensions
            if extension in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                ext = extension
            else:
                ext = 'jpg'  # default
        else:
            ext = 'jpg'  # default
        
        # Create filename with creative_id and URL hash for uniqueness
        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
        filename = f"creative_{creative_id}_{url_hash}.{ext}"
        
        return filename
    
    def download_image(self, url: str, creative_id: str, timeout: int = 30) -> Optional[str]:
        """
        Download a single image from URL
        
        Args:
            url: Image URL to download
            creative_id: Creative ID for filename generation
            timeout: Request timeout in seconds
            
        Returns:
            Local file path if successful, None if failed
        """
        
        try:
            filename = self.generate_filename(url, str(creative_id))
            local_path = os.path.join(self.output_dir, filename)
            
            # Skip if file already exists
            if os.path.exists(local_path):
                self.logger.info(f"Image already exists: {filename}")
                return local_path
            
            self.logger.info(f"Downloading image: {url}")
            
            response = self.session.get(url, timeout=timeout, stream=True)
            response.raise_for_status()
            
            # Check if response is actually an image
            content_type = response.headers.get('content-type', '').lower()
            if not content_type.startswith('image/'):
                self.logger.warning(f"URL does not return an image: {content_type}")
                return None
            
            # Write image data
            with open(local_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            # Verify the image can be opened
            try:
                with Image.open(local_path) as img:
                    # Get image info for logging
                    width, height = img.size
                    self.logger.info(f"Downloaded image: {filename} ({width}x{height})")
            except Exception as e:
                self.logger.error(f"Downloaded file is not a valid image: {e}")
                os.remove(local_path)
                return None
            
            return local_path
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Failed to download {url}: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error downloading {url}: {e}")
            return None
    
    def download_creative_images(self, creatives: List[Dict]) -> Dict[str, str]:
        """
        Download images for a list of creatives
        
        Args:
            creatives: List of creative dictionaries from Anstrex API
            
        Returns:
            Dictionary mapping creative_id to local file path
        """
        
        image_paths = {}
        
        for creative in creatives:
            creative_id = creative.get('creative_id')
            image_url = creative.get('creative_image_name')
            
            if not creative_id or not image_url:
                continue
            
            local_path = self.download_image(image_url, creative_id)
            if local_path:
                image_paths[str(creative_id)] = local_path
            else:
                self.logger.warning(f"Failed to download image for creative {creative_id}")
        
        self.logger.info(f"Successfully downloaded {len(image_paths)} images")
        return image_paths
    
    def get_image_info(self, file_path: str) -> Dict:
        """
        Get information about a downloaded image
        """
        try:
            with Image.open(file_path) as img:
                return {
                    'filename': os.path.basename(file_path),
                    'width': img.width,
                    'height': img.height,
                    'format': img.format,
                    'mode': img.mode,
                    'size_bytes': os.path.getsize(file_path)
                }
        except Exception as e:
            return {'error': str(e)}
    
    def create_thumbnail(self, file_path: str, size: tuple = (200, 200)) -> Optional[str]:
        """
        Create a thumbnail version of an image
        """
        try:
            thumbnail_path = file_path.replace('.', f'_thumb.')
            
            with Image.open(file_path) as img:
                img.thumbnail(size, Image.Resampling.LANCZOS)
                img.save(thumbnail_path)
            
            return thumbnail_path
        except Exception as e:
            self.logger.error(f"Failed to create thumbnail: {e}")
            return None