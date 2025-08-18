"""
Pixeltable integration module for Anstrex market research agent.
Provides declarative multimodal AI data infrastructure for competitive research data.
"""

import os
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
import uuid

import pixeltable as pxt
from pixeltable.functions import openai

# Image analysis prompts
IMAGE_DESCRIPTION_PROMPT_FREEFORM = """
Analyze this digital advertisement image and describe only what you observe. Provide factual descriptions without interpretations, suggestions, or performance insights:

Produce a very detailed description of the image.
"""

FORENSIC_DESCRIPTION_PROMPT = """
You are a forensic image analyst documenting EVERY observable detail in this advertisement. Record only factual observations without interpretations, quality judgments, or effectiveness assessments.

## SPATIAL INVENTORY
Document all distinct visual elements:
• EXACT count of people (if any): number, apparent age ranges, visible body parts
• EXACT count of products: individual items, groupings, arrangements
• EXACT count of text blocks: headlines, body text, captions, labels
• EXACT count of shapes/badges/buttons: geometric elements, CTAs, decorative elements
• Total distinct element count: [provide sum]

## TEXT EXTRACTION - VERBATIM
Transcribe ALL text exactly as shown (preserve case, spacing, punctuation):
• Primary text (largest): "[exact text]"
• Secondary text: "[exact text]"
• Tertiary text: "[exact text]"
• Micro text (smallest readable): "[exact text]"
• Text in parentheses: "[exact text]" [note: specifically list any parenthetical content]
• Text with strikethrough: "[exact text]"

## TEXT FORMATTING DETAILS
For each text element, note:
• Case format: ALL CAPS / Title Case / lowercase / MiXeD
• Alignment: left / center / right / justified
• Style markers: bold / italic / underlined / strikethrough
• Special characters present: ™ © ® $ % & ( ) - – — • ·
• Number formats: integers (47) / decimals (42.30) / percentages (25%)

## PRECISE POSITIONING (as % of frame)
Document element positions:
• Top-most element: [element type] at [X%] from top
• Bottom-most element: [element type] at [X%] from bottom
• Left-most element: [element type] at [X%] from left
• Right-most element: [element type] at [X%] from right
• Central focal point: [element type] at approximately [X%, Y%]
• Human hands (if present): positioned at [X%] height, [left/right] side

## COLOR DOCUMENTATION
List all distinct colors observed:
• Background: [color descriptions, gradients]
• Products/objects: [color descriptions]
• Text colors: [list each unique text color]
• Accent colors: [buttons, badges, highlights]
• Total unique colors: [count]

## VISUAL HIERARCHY
List elements by visual prominence (largest to smallest):
1. [Element] - approximate '%' of frame
2. [Element] - approximate '%' of frame
3. [Element] - approximate '%' of frame
[Continue for all elements]

## GEOMETRIC OBSERVATIONS
Note without interpretation:
• Image orientation: portrait / landscape / square
• Symmetry: symmetrical / asymmetrical / partially symmetrical
• Element clustering: evenly distributed / grouped / scattered
• White space: approximate '%' of total image
• Overlapping elements: yes/no, which elements

## TECHNICAL DETAILS
If observable:
• Image quality indicators: sharp / slightly soft / compressed artifacts visible
• Lighting direction: top / bottom / left / right / center / diffused
• Shadows: present/absent, direction if visible
• Borders or frames: present/absent, style if visible
• Transparency/opacity: any semi-transparent elements

## HUMAN ELEMENTS (if present)
Factual observations only:
• Number of faces: [count]
• Number of hands: [count]
• Body positions: standing / sitting / hand gestures
• Gaze directions: at camera / at product / away / mixed
• Clothing visible: yes/no, general type if yes

## NUMERICAL AUDIT
List every number that appears:
• Prices: [list all]
• Quantities: [list all]
• Percentages: [list all]
• Measurements: [list all]
• Other numbers: [list all]

## SPECIAL NOTATIONS
Flag these specific observations if present:
• Misspellings or unusual spellings: [list if any]
• Cut-off or partially visible elements: [describe]
• Repeated elements: [what repeats and how many times]
• Mathematical relationships visible: [prices in sequence, etc.]
• Quality inconsistencies: [blurry areas, misalignments]

## OBJECT ARRANGEMENT PATTERN
If multiple similar objects:
• Linear arrangement: horizontal / vertical / diagonal
• Grid arrangement: [X by Y]
• Circular/radial arrangement
• Random/organic arrangement
• Stacked/layered arrangement

## EDGE CASES
Note anything unusual or potentially significant:
• Elements touching edges: [which elements, which edges]
• Elements perfectly centered: [which ones]
• Elements slightly off-center: [which ones, approximate deviation]
• Unexpected blank spaces: [where, approximate size]

OUTPUT FORMAT: Provide observations in the exact structure above. Use [N/A] for sections with nothing to observe. Do not add summaries, insights, or evaluative statements. Record only what is visibly present.
"""


class PixeltableResearchDatabase:
    """
    Pixeltable database manager for competitive research data.
    Implements declarative multimodal AI data infrastructure.
    """
    
    def __init__(self, db_name: str = "anstrex_research", openai_api_key: Optional[str] = None):
        """
        Initialize Pixeltable database for research data.
        
        Args:
            db_name: Name of the Pixeltable database
            openai_api_key: OpenAI API key for image analysis
        """
        self.db_name = db_name
        self.openai_api_key = openai_api_key or os.getenv('OPENAI_API_KEY')
        
        # Set up logging
        self.logger = logging.getLogger(__name__)
        
        # Initialize database and tables
        self._setup_database()
        
    def _setup_database(self):
        """Set up Pixeltable database and tables with computed columns."""
        try:
            # Create database if it doesn't exist
            try:
                self.db = pxt.get_db(self.db_name)
                self.logger.info(f"Connected to existing database: {self.db_name}")
            except Exception:
                self.db = pxt.create_db(self.db_name)
                self.logger.info(f"Created new database: {self.db_name}")
            
            # Create tables
            self._create_research_sessions_table()
            self._create_offers_table()
            self._create_ads_table()
            self._setup_computed_columns()
            self._create_indexes()
            
        except Exception as e:
            self.logger.error(f"Error setting up database: {e}")
            raise
    
    def _create_research_sessions_table(self):
        """Create table for research sessions."""
        try:
            self.research_sessions = self.db.get_table('research_sessions')
            self.logger.info("Connected to existing research_sessions table")
        except Exception:
            self.research_sessions = self.db.create_table(
                'research_sessions',
                {
                    'session_id': pxt.String,
                    'offer_id': pxt.String,
                    'timestamp': pxt.Timestamp,
                    'keywords_used': pxt.Json,
                    'total_ads_found': pxt.Int,
                    'total_images_downloaded': pxt.Int,
                    'search_parameters': pxt.Json,
                    'status': pxt.String,  # 'completed', 'failed', 'in_progress'
                    'metadata': pxt.Json
                }
            )
            self.logger.info("Created research_sessions table")
    
    def _create_offers_table(self):
        """Create table for offers being researched."""
        try:
            self.offers = self.db.get_table('offers')
            self.logger.info("Connected to existing offers table")
        except Exception:
            self.offers = self.db.create_table(
                'offers',
                {
                    'offer_id': pxt.String,
                    'title': pxt.String,
                    'description': pxt.String,
                    'category': pxt.String,
                    'offer_data': pxt.Json,  # Full offer data from source
                    'created_at': pxt.Timestamp,
                    'updated_at': pxt.Timestamp
                }
            )
            self.logger.info("Created offers table")
    
    def _create_ads_table(self):
        """Create main ads table with multimodal data."""
        try:
            self.ads = self.db.get_table('ads')
            self.logger.info("Connected to existing ads table")
        except Exception:
            self.ads = self.db.create_table(
                'ads',
                {
                    # Core ad identifiers
                    'creative_id': pxt.String,
                    'session_id': pxt.String,
                    'offer_id': pxt.String,
                    
                    # Ad metadata
                    'creative_title': pxt.String,
                    'category': pxt.String,
                    'landing_page_domain': pxt.String,
                    'landing_page_url': pxt.String,
                    
                    # Performance metrics
                    'ad_strength': pxt.Float,
                    'gravity': pxt.Float,
                    
                    # Targeting and distribution
                    'geo': pxt.Json,  # List of geographic targets
                    'ad_networks': pxt.Json,  # List of ad networks
                    'devices': pxt.Json,  # List of device types
                    'languages': pxt.Json,  # List of languages
                    'affiliate_networks': pxt.Json,  # List of affiliate networks
                    'tracking_platforms': pxt.Json,  # List of tracking platforms
                    
                    # Temporal data
                    'first_seen': pxt.Timestamp,
                    'last_seen': pxt.Timestamp,
                    'collection_date': pxt.Timestamp,
                    
                    # Multimodal data - the key Pixeltable feature
                    'image_file': pxt.Image,  # Native image type for multimodal AI
                    'original_image_url': pxt.String,
                    
                    # Additional metadata
                    'raw_ad_data': pxt.Json,  # Full raw data from API
                    'collection_metadata': pxt.Json  # Metadata about how this was collected
                }
            )
            self.logger.info("Created ads table")
    
    def _setup_computed_columns(self):
        """Set up computed columns for AI analysis."""
        if not self.openai_api_key:
            self.logger.warning("No OpenAI API key provided. Skipping computed column setup.")
            return
        
        try:
            # Check if computed columns already exist
            existing_columns = [col.name for col in self.ads.list_columns()]
            
            # Add freeform image description column
            if 'image_description' not in existing_columns:
                self.ads['image_description'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': IMAGE_DESCRIPTION_PROMPT_FREEFORM},
                            {'type': 'image_url', 'image_url': {'url': self.ads.image_file}}
                        ]}
                    ],
                    model='gpt-4o',  # Latest OpenAI vision model (GPT-4o)
                    api_key=self.openai_api_key
                )
                self.logger.info("Added image_description computed column")
            
            # Add forensic image analysis column
            if 'forensic_analysis' not in existing_columns:
                self.ads['forensic_analysis'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': FORENSIC_DESCRIPTION_PROMPT},
                            {'type': 'image_url', 'image_url': {'url': self.ads.image_file}}
                        ]}
                    ],
                    model='gpt-4o',  # Latest OpenAI vision model (GPT-4o)
                    api_key=self.openai_api_key
                )
                self.logger.info("Added forensic_analysis computed column")
            
            # Add metadata extraction columns
            if 'has_people' not in existing_columns:
                self.ads['has_people'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'Does this advertisement image contain any people? Respond with only "Yes" or "No".'},
                            {'type': 'image_url', 'image_url': {'url': self.ads.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added has_people computed column")
            
            if 'dominant_colors' not in existing_columns:
                self.ads['dominant_colors'] = openai.chat_completion(
                    messages=[
                        {'role': 'user', 'content': [
                            {'type': 'text', 'text': 'List the 3 most dominant colors in this image. Respond with just the color names separated by commas.'},
                            {'type': 'image_url', 'image_url': {'url': self.ads.image_file}}
                        ]}
                    ],
                    model='gpt-4o',
                    api_key=self.openai_api_key
                )
                self.logger.info("Added dominant_colors computed column")
            
        except Exception as e:
            self.logger.error(f"Error setting up computed columns: {e}")
            # Continue without computed columns rather than failing completely
    
    def _create_indexes(self):
        """Create embedding indexes for semantic search."""
        try:
            # Create embedding index on image descriptions for semantic search
            existing_indexes = [idx.name for idx in self.ads.list_indexes()]
            
            if 'description_embedding_idx' not in existing_indexes and 'image_description' in [col.name for col in self.ads.list_columns()]:
                self.ads.create_index(
                    'description_embedding_idx',
                    self.ads.image_description,
                    index_type='embedding'
                )
                self.logger.info("Created description embedding index")
            
            if 'forensic_embedding_idx' not in existing_indexes and 'forensic_analysis' in [col.name for col in self.ads.list_columns()]:
                self.ads.create_index(
                    'forensic_embedding_idx', 
                    self.ads.forensic_analysis,
                    index_type='embedding'
                )
                self.logger.info("Created forensic analysis embedding index")
                
        except Exception as e:
            self.logger.error(f"Error creating indexes: {e}")
            # Continue without indexes rather than failing completely
    
    def store_research_session(self, session_data: Dict) -> str:
        """
        Store a research session.
        
        Args:
            session_data: Dictionary containing session information
            
        Returns:
            session_id: Unique identifier for the session
        """
        try:
            session_id = session_data.get('session_id') or str(uuid.uuid4())
            
            self.research_sessions.insert([{
                'session_id': session_id,
                'offer_id': session_data.get('offer_id'),
                'timestamp': datetime.fromisoformat(session_data.get('timestamp', datetime.now().isoformat())),
                'keywords_used': session_data.get('keywords', []),
                'total_ads_found': session_data.get('total_ads_found', 0),
                'total_images_downloaded': session_data.get('total_images_downloaded', 0),
                'search_parameters': session_data.get('search_parameters', {}),
                'status': session_data.get('status', 'completed'),
                'metadata': session_data.get('metadata', {})
            }])
            
            self.logger.info(f"Stored research session: {session_id}")
            return session_id
            
        except Exception as e:
            self.logger.error(f"Error storing research session: {e}")
            raise
    
    def store_offer(self, offer_data: Dict) -> str:
        """
        Store offer data.
        
        Args:
            offer_data: Dictionary containing offer information
            
        Returns:
            offer_id: Unique identifier for the offer
        """
        try:
            offer_id = offer_data.get('id') or offer_data.get('offer_id') or str(uuid.uuid4())
            
            # Check if offer already exists
            existing_offers = list(self.offers.where(self.offers.offer_id == offer_id))
            
            if existing_offers:
                # Update existing offer
                self.offers.update({'offer_id': offer_id}, {
                    'title': offer_data.get('title', ''),
                    'description': offer_data.get('description', ''),
                    'category': offer_data.get('category', ''),
                    'offer_data': offer_data,
                    'updated_at': datetime.now()
                })
                self.logger.info(f"Updated existing offer: {offer_id}")
            else:
                # Insert new offer
                self.offers.insert([{
                    'offer_id': offer_id,
                    'title': offer_data.get('title', ''),
                    'description': offer_data.get('description', ''),
                    'category': offer_data.get('category', ''),
                    'offer_data': offer_data,
                    'created_at': datetime.now(),
                    'updated_at': datetime.now()
                }])
                self.logger.info(f"Stored new offer: {offer_id}")
            
            return offer_id
            
        except Exception as e:
            self.logger.error(f"Error storing offer: {e}")
            raise
    
    def store_ads(self, ads_data: List[Dict], session_id: str, offer_id: str, image_paths: Dict[str, str]) -> int:
        """
        Store ads data with multimodal content.
        
        Args:
            ads_data: List of ad dictionaries
            session_id: Research session identifier
            offer_id: Offer identifier
            image_paths: Mapping of creative_id to local image file paths
            
        Returns:
            Number of ads successfully stored
        """
        try:
            stored_count = 0
            
            for ad in ads_data:
                creative_id = ad.get('creative_id')
                if not creative_id:
                    self.logger.warning("Skipping ad without creative_id")
                    continue
                
                # Check if ad already exists
                existing_ads = list(self.ads.where(self.ads.creative_id == creative_id))
                if existing_ads:
                    self.logger.info(f"Skipping duplicate ad: {creative_id}")
                    continue
                
                # Get image file path
                image_path = image_paths.get(creative_id)
                if not image_path or not os.path.exists(image_path):
                    self.logger.warning(f"Image file not found for ad {creative_id}: {image_path}")
                    # Store ad without image
                    image_file = None
                else:
                    image_file = image_path
                
                # Parse dates
                first_seen = None
                last_seen = None
                try:
                    if ad.get('creative_first_seen'):
                        first_seen = datetime.fromisoformat(ad['creative_first_seen'].replace('Z', '+00:00'))
                    if ad.get('creative_last_seen'):
                        last_seen = datetime.fromisoformat(ad['creative_last_seen'].replace('Z', '+00:00'))
                except Exception as e:
                    self.logger.warning(f"Error parsing dates for ad {creative_id}: {e}")
                
                # Prepare ad data for insertion
                ad_record = {
                    'creative_id': creative_id,
                    'session_id': session_id,
                    'offer_id': offer_id,
                    'creative_title': ad.get('creative_title', ''),
                    'category': ad.get('category', ''),
                    'landing_page_domain': ad.get('lp_domain') or ad.get('landing_page_domain', ''),
                    'landing_page_url': ad.get('landing_page_url', ''),
                    'ad_strength': float(ad.get('ad_strength', 0)) if ad.get('ad_strength') else None,
                    'gravity': float(ad.get('gravity', 0)) if ad.get('gravity') else None,
                    'geo': ad.get('geo', []),
                    'ad_networks': ad.get('ad_network', []),
                    'devices': ad.get('devices', []),
                    'languages': ad.get('languages', []),
                    'affiliate_networks': ad.get('aff_network', []),
                    'tracking_platforms': ad.get('aff_tracker', []),
                    'first_seen': first_seen,
                    'last_seen': last_seen,
                    'collection_date': datetime.now(),
                    'image_file': image_file,
                    'original_image_url': ad.get('creative_image_name', ''),
                    'raw_ad_data': ad,
                    'collection_metadata': {
                        'source': 'anstrex_api',
                        'collection_timestamp': datetime.now().isoformat()
                    }
                }
                
                try:
                    self.ads.insert([ad_record])
                    stored_count += 1
                    self.logger.info(f"Stored ad: {creative_id}")
                except Exception as e:
                    self.logger.error(f"Error storing ad {creative_id}: {e}")
                    continue
            
            self.logger.info(f"Successfully stored {stored_count} ads")
            return stored_count
            
        except Exception as e:
            self.logger.error(f"Error storing ads: {e}")
            raise
    
    def get_research_sessions(self, limit: int = 100) -> List[Dict]:
        """Get recent research sessions."""
        try:
            sessions = list(self.research_sessions.order_by(self.research_sessions.timestamp, asc=False).limit(limit))
            return [dict(session) for session in sessions]
        except Exception as e:
            self.logger.error(f"Error retrieving research sessions: {e}")
            return []
    
    def get_ads_for_offer(self, offer_id: str, limit: int = 100) -> List[Dict]:
        """Get ads for a specific offer."""
        try:
            ads = list(self.ads.where(self.ads.offer_id == offer_id).limit(limit))
            return [dict(ad) for ad in ads]
        except Exception as e:
            self.logger.error(f"Error retrieving ads for offer {offer_id}: {e}")
            return []
    
    def search_ads_by_description(self, query: str, limit: int = 20) -> List[Dict]:
        """
        Semantic search of ads by image description.
        
        Args:
            query: Search query
            limit: Maximum results to return
            
        Returns:
            List of matching ads with similarity scores
        """
        try:
            if 'description_embedding_idx' not in [idx.name for idx in self.ads.list_indexes()]:
                self.logger.warning("Description embedding index not available")
                return []
            
            results = list(
                self.ads.order_by(
                    self.ads.image_description.similarity(query), 
                    asc=False
                ).limit(limit)
            )
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error in semantic search: {e}")
            return []
    
    def get_top_performing_ads(self, metric: str = 'ad_strength', limit: int = 20) -> List[Dict]:
        """
        Get top performing ads by specified metric.
        
        Args:
            metric: 'ad_strength' or 'gravity'
            limit: Maximum results to return
            
        Returns:
            List of top performing ads
        """
        try:
            if metric == 'ad_strength':
                results = list(
                    self.ads.where(self.ads.ad_strength.is_not_null())
                    .order_by(self.ads.ad_strength, asc=False)
                    .limit(limit)
                )
            elif metric == 'gravity':
                results = list(
                    self.ads.where(self.ads.gravity.is_not_null())
                    .order_by(self.ads.gravity, asc=False)
                    .limit(limit)
                )
            else:
                raise ValueError(f"Invalid metric: {metric}")
            
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error retrieving top performing ads: {e}")
            return []
    
    def get_ads_with_people(self, limit: int = 50) -> List[Dict]:
        """Get ads that contain people in the images."""
        try:
            if 'has_people' not in [col.name for col in self.ads.list_columns()]:
                self.logger.warning("has_people column not available")
                return []
            
            results = list(
                self.ads.where(self.ads.has_people.like('%Yes%'))
                .limit(limit)
            )
            return [dict(result) for result in results]
        except Exception as e:
            self.logger.error(f"Error retrieving ads with people: {e}")
            return []
    
    def get_database_stats(self) -> Dict[str, Any]:
        """Get database statistics."""
        try:
            stats = {
                'total_research_sessions': len(list(self.research_sessions)),
                'total_offers': len(list(self.offers)),
                'total_ads': len(list(self.ads)),
                'ads_with_images': len(list(self.ads.where(self.ads.image_file.is_not_null()))),
                'tables': [
                    {'name': 'research_sessions', 'columns': [col.name for col in self.research_sessions.list_columns()]},
                    {'name': 'offers', 'columns': [col.name for col in self.offers.list_columns()]},
                    {'name': 'ads', 'columns': [col.name for col in self.ads.list_columns()]}
                ],
                'indexes': [idx.name for idx in self.ads.list_indexes()]
            }
            return stats
        except Exception as e:
            self.logger.error(f"Error getting database stats: {e}")
            return {'error': str(e)}