import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import logging
from dataclasses import dataclass
import uuid

from anstrex_client import AnstrexClient
from keyword_generator import KeywordGenerator
from image_downloader import ImageDownloader
from pixeltable_integration import PixeltableResearchDatabase

@dataclass
class ResearchResult:
    """Data class for storing competitive research results"""
    offer_id: str
    offer_data: Dict
    keywords: List[str]
    ad_strength_results: List[Dict]
    ad_gravity_results: List[Dict]
    image_paths: Dict[str, str]
    total_ads_found: int
    timestamp: str
    session_id: str = None
    pixeltable_stored: bool = False

class CompetitiveResearcher:
    """
    Main class orchestrating competitive research using Anstrex API
    """
    
    def __init__(self, 
                 anstrex_api_key: str,
                 openai_api_key: str,
                 output_base_dir: str = "./outputs",
                 use_pixeltable: bool = True,
                 pixeltable_db_name: str = "anstrex_research"):
        
        # Get base URL from environment variable, fallback to default
        anstrex_base_url = os.getenv('ANSTREX_BASE_URL', 'https://restapi.anstrex.com')
        
        self.anstrex_client = AnstrexClient(anstrex_api_key, anstrex_base_url)
        self.keyword_generator = KeywordGenerator(openai_api_key)
        self.output_base_dir = output_base_dir
        self.use_pixeltable = use_pixeltable
        
        # Initialize Pixeltable database
        self.pixeltable_db = None
        if self.use_pixeltable:
            try:
                self.pixeltable_db = PixeltableResearchDatabase(
                    db_name=pixeltable_db_name,
                    openai_api_key=openai_api_key
                )
                logging.info("Pixeltable database initialized successfully")
            except Exception as e:
                logging.error(f"Failed to initialize Pixeltable database: {e}")
                self.use_pixeltable = False
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def research_offer(self, 
                      offer_data: Dict,
                      max_keywords: int = 10,
                      max_ads_per_sort: int = 10,
                      geo: str = "US") -> ResearchResult:
        """
        Execute comprehensive competitive research for an offer
        
        Args:
            offer_data: Dictionary containing offer information
            max_keywords: Maximum keywords to generate
            max_ads_per_sort: Maximum ads to retrieve per sorting method
            geo: Geographic targeting
            
        Returns:
            ResearchResult object with all findings
        """
        
        offer_id = offer_data.get('id', 'unknown')
        self.logger.info(f"Starting competitive research for offer: {offer_id}")
        
        # Step 1: Generate keywords
        self.logger.info("Generating keywords...")
        keywords = self.keyword_generator.generate_keywords(offer_data, max_keywords)
        
        if not keywords:
            self.logger.error("No keywords generated, cannot proceed")
            return None
        
        # Step 2: Create output directory for this offer
        output_dir = os.path.join(self.output_base_dir, f"{offer_data.get('title', 'unknown').lower().replace(' ', '-')}_{offer_id}")
        images_dir = os.path.join(output_dir, "images")
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(images_dir, exist_ok=True)
        
        # Step 3: Initialize image downloader
        image_downloader = ImageDownloader(images_dir)
        
        # Step 4: Search for ads by strength and gravity
        self.logger.info("Searching ads by ad strength...")
        strength_results = self._search_and_process_ads(
            keywords, geo, "ad_strength_desc", max_ads_per_sort
        )
        
        self.logger.info("Searching ads by ad gravity...")
        gravity_results = self._search_and_process_ads(
            keywords, geo, "gravity_desc", max_ads_per_sort
        )
        
        # Step 5: Combine and deduplicate results
        all_ads = self._combine_and_deduplicate_ads(strength_results, gravity_results)
        
        # Step 6: Download images
        self.logger.info("Downloading creative images...")
        image_paths = image_downloader.download_creative_images(all_ads)
        
        # Step 7: Generate session ID and prepare final results
        session_id = str(uuid.uuid4())
        result = ResearchResult(
            offer_id=offer_id,
            offer_data=offer_data,
            keywords=keywords,
            ad_strength_results=strength_results,
            ad_gravity_results=gravity_results,
            image_paths=image_paths,
            total_ads_found=len(all_ads),
            timestamp=datetime.now().isoformat(),
            session_id=session_id
        )
        
        # Step 8: Store in Pixeltable database (if enabled)
        if self.use_pixeltable and self.pixeltable_db:
            try:
                self.logger.info("Storing data in Pixeltable database...")
                
                # Store offer data
                stored_offer_id = self.pixeltable_db.store_offer(offer_data)
                
                # Store research session
                session_data = {
                    'session_id': session_id,
                    'offer_id': stored_offer_id,
                    'timestamp': result.timestamp,
                    'keywords': keywords,
                    'total_ads_found': len(all_ads),
                    'total_images_downloaded': len(image_paths),
                    'search_parameters': {
                        'max_keywords': max_keywords,
                        'max_ads_per_sort': max_ads_per_sort,
                        'geo': geo
                    },
                    'status': 'completed'
                }
                self.pixeltable_db.store_research_session(session_data)
                
                # Store ads data
                stored_ads_count = self.pixeltable_db.store_ads(
                    all_ads, session_id, stored_offer_id, image_paths
                )
                
                result.pixeltable_stored = True
                self.logger.info(f"Successfully stored {stored_ads_count} ads in Pixeltable database")
                
            except Exception as e:
                self.logger.error(f"Error storing data in Pixeltable database: {e}")
                result.pixeltable_stored = False
        
        # Step 9: Save results to JSON (backward compatibility)
        self._save_results_to_json(result, output_dir)
        
        self.logger.info(f"Research completed. Found {len(all_ads)} unique ads, downloaded {len(image_paths)} images")
        return result
    
    def _search_and_process_ads(self, keywords: List[str], geo: str, sort_by: str, limit: int) -> List[Dict]:
        """Search for ads with specific sorting and process results"""
        
        all_results = []
        
        # Try different keyword combinations
        # 1. All keywords together
        if len(keywords) <= 3:  # Avoid overly complex queries
            result = self.anstrex_client.search_creatives(keywords, geo, sort_by, limit)
            if "creative_data" in result:
                # Handle dictionary structure - convert to list of values
                creative_data = result["creative_data"]
                if isinstance(creative_data, dict):
                    all_results.extend(list(creative_data.values()))
                elif isinstance(creative_data, list):
                    all_results.extend(creative_data)
        
        # 2. Individual high-value keywords
        priority_keywords = keywords[:5]  # Focus on top keywords
        for keyword in priority_keywords:
            result = self.anstrex_client.search_creatives([keyword], geo, sort_by, limit // len(priority_keywords) + 1)
            if "creative_data" in result:
                # Handle dictionary structure - convert to list of values
                creative_data = result["creative_data"]
                if isinstance(creative_data, dict):
                    all_results.extend(list(creative_data.values()))
                elif isinstance(creative_data, list):
                    all_results.extend(creative_data)
        
        # 3. Filter by geography and remove duplicates based on creative_id  
        seen_ids = set()
        unique_results = []
        for ad in all_results:
            creative_id = ad.get('creative_id')
            if creative_id and creative_id not in seen_ids:
                # Filter for US geo only
                ad_geo = ad.get('geo', [])
                if geo.upper() in ad_geo or any(g.upper() == geo.upper() for g in ad_geo):
                    seen_ids.add(creative_id)
                    unique_results.append(ad)
        
        # Sort by the requested metric and return top results
        if sort_by == "ad_strength_desc":
            unique_results.sort(key=lambda x: x.get('ad_strength', 0), reverse=True)
        elif sort_by == "gravity_desc":
            unique_results.sort(key=lambda x: x.get('gravity', 0), reverse=True)
        
        return unique_results[:limit]
    
    def _combine_and_deduplicate_ads(self, strength_results: List[Dict], gravity_results: List[Dict]) -> List[Dict]:
        """Combine strength and gravity results, removing duplicates"""
        
        seen_ids = set()
        combined_results = []
        
        # Add all results, avoiding duplicates
        for ad_list in [strength_results, gravity_results]:
            for ad in ad_list:
                creative_id = ad.get('creative_id')
                if creative_id and creative_id not in seen_ids:
                    seen_ids.add(creative_id)
                    combined_results.append(ad)
        
        return combined_results
    
    def _save_results_to_json(self, result: ResearchResult, output_dir: str):
        """Save research results to JSON file"""
        
        # Create JSON-serializable data
        output_data = {
            "research_metadata": {
                "offer_id": result.offer_id,
                "session_id": result.session_id,
                "timestamp": result.timestamp,
                "total_ads_found": result.total_ads_found,
                "total_images_downloaded": len(result.image_paths),
                "keywords_used": result.keywords,
                "pixeltable_stored": result.pixeltable_stored
            },
            "offer_data": result.offer_data,
            "ad_strength_results": self._clean_ad_data(result.ad_strength_results),
            "ad_gravity_results": self._clean_ad_data(result.ad_gravity_results),
            "image_files": result.image_paths,
            "summary_statistics": self._calculate_summary_stats(result)
        }
        
        # Save to JSON file
        json_path = os.path.join(output_dir, "competitive_research_results.json")
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Results saved to: {json_path}")
    
    def _clean_ad_data(self, ads: List[Dict]) -> List[Dict]:
        """Clean and standardize ad data for JSON output"""
        
        cleaned_ads = []
        for ad in ads:
            cleaned_ad = {
                "creative_id": ad.get('creative_id'),
                "creative_title": ad.get('creative_title'),
                "ad_strength": ad.get('ad_strength'),
                "gravity": ad.get('gravity'),
                "geo": ad.get('geo', []),
                "landing_page_domain": ad.get('lp_domain'),
                "landing_page_url": ad.get('landing_page_url'),
                "ad_networks": ad.get('ad_network', []),
                "devices": ad.get('devices', []),
                "category": ad.get('category'),
                "languages": ad.get('languages', []),
                "first_seen": ad.get('creative_first_seen'),
                "last_seen": ad.get('creative_last_seen'),
                "original_image_url": ad.get('creative_image_name'),
                "affiliate_networks": ad.get('aff_network', []),
                "tracking_platforms": ad.get('aff_tracker', [])
            }
            cleaned_ads.append(cleaned_ad)
        
        return cleaned_ads
    
    def _calculate_summary_stats(self, result: ResearchResult) -> Dict:
        """Calculate summary statistics for the research"""
        
        all_ads = result.ad_strength_results + result.ad_gravity_results
        
        # Remove duplicates for stats
        unique_ads = []
        seen_ids = set()
        for ad in all_ads:
            creative_id = ad.get('creative_id')
            if creative_id not in seen_ids:
                seen_ids.add(creative_id)
                unique_ads.append(ad)
        
        if not unique_ads:
            return {"error": "No ads found"}
        
        # Calculate stats
        ad_strengths = [ad.get('ad_strength', 0) for ad in unique_ads if ad.get('ad_strength')]
        gravities = [ad.get('gravity', 0) for ad in unique_ads if ad.get('gravity')]
        
        stats = {
            "total_unique_ads": len(unique_ads),
            "keywords_searched": len(result.keywords),
            "ad_strength_stats": {
                "max": max(ad_strengths) if ad_strengths else 0,
                "min": min(ad_strengths) if ad_strengths else 0,
                "avg": sum(ad_strengths) / len(ad_strengths) if ad_strengths else 0
            },
            "gravity_stats": {
                "max": max(gravities) if gravities else 0,
                "min": min(gravities) if gravities else 0,
                "avg": sum(gravities) / len(gravities) if gravities else 0
            },
            "top_categories": self._get_top_categories(unique_ads),
            "top_ad_networks": self._get_top_ad_networks(unique_ads),
            "geographic_distribution": self._get_geo_distribution(unique_ads)
        }
        
        return stats
    
    def _get_top_categories(self, ads: List[Dict], top_n: int = 5) -> List[Dict]:
        """Get top categories from ads"""
        category_counts = {}
        for ad in ads:
            category = ad.get('category')
            if category:
                category_counts[category] = category_counts.get(category, 0) + 1
        
        sorted_categories = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)
        return [{"category": cat, "count": count} for cat, count in sorted_categories[:top_n]]
    
    def _get_top_ad_networks(self, ads: List[Dict], top_n: int = 5) -> List[Dict]:
        """Get top ad networks from ads"""
        network_counts = {}
        for ad in ads:
            networks = ad.get('ad_network', [])
            for network in networks:
                network_counts[network] = network_counts.get(network, 0) + 1
        
        sorted_networks = sorted(network_counts.items(), key=lambda x: x[1], reverse=True)
        return [{"network": net, "count": count} for net, count in sorted_networks[:top_n]]
    
    def _get_geo_distribution(self, ads: List[Dict]) -> List[Dict]:
        """Get geographic distribution of ads"""
        geo_counts = {}
        for ad in ads:
            geos = ad.get('geo', [])
            for geo in geos:
                geo_counts[geo] = geo_counts.get(geo, 0) + 1
        
        sorted_geos = sorted(geo_counts.items(), key=lambda x: x[1], reverse=True)
        return [{"country": geo, "count": count} for geo, count in sorted_geos]
    
    # Pixeltable query methods
    def get_database_stats(self) -> Dict:
        """Get Pixeltable database statistics."""
        if not self.use_pixeltable or not self.pixeltable_db:
            return {"error": "Pixeltable not enabled or not initialized"}
        
        try:
            return self.pixeltable_db.get_database_stats()
        except Exception as e:
            self.logger.error(f"Error getting database stats: {e}")
            return {"error": str(e)}
    
    def search_ads_by_description(self, query: str, limit: int = 20) -> List[Dict]:
        """Search ads using semantic similarity on image descriptions."""
        if not self.use_pixeltable or not self.pixeltable_db:
            self.logger.warning("Pixeltable not enabled - cannot perform semantic search")
            return []
        
        try:
            return self.pixeltable_db.search_ads_by_description(query, limit)
        except Exception as e:
            self.logger.error(f"Error in semantic search: {e}")
            return []
    
    def get_top_performing_ads(self, metric: str = 'ad_strength', limit: int = 20) -> List[Dict]:
        """Get top performing ads from Pixeltable database."""
        if not self.use_pixeltable or not self.pixeltable_db:
            self.logger.warning("Pixeltable not enabled - cannot query database")
            return []
        
        try:
            return self.pixeltable_db.get_top_performing_ads(metric, limit)
        except Exception as e:
            self.logger.error(f"Error getting top performing ads: {e}")
            return []
    
    def get_ads_with_people(self, limit: int = 50) -> List[Dict]:
        """Get ads that contain people in the images."""
        if not self.use_pixeltable or not self.pixeltable_db:
            self.logger.warning("Pixeltable not enabled - cannot query database")
            return []
        
        try:
            return self.pixeltable_db.get_ads_with_people(limit)
        except Exception as e:
            self.logger.error(f"Error getting ads with people: {e}")
            return []
    
    def get_recent_research_sessions(self, limit: int = 10) -> List[Dict]:
        """Get recent research sessions from Pixeltable database."""
        if not self.use_pixeltable or not self.pixeltable_db:
            self.logger.warning("Pixeltable not enabled - cannot query database")
            return []
        
        try:
            return self.pixeltable_db.get_research_sessions(limit)
        except Exception as e:
            self.logger.error(f"Error getting research sessions: {e}")
            return []
    
    def get_ads_for_offer(self, offer_id: str, limit: int = 100) -> List[Dict]:
        """Get all ads for a specific offer from Pixeltable database."""
        if not self.use_pixeltable or not self.pixeltable_db:
            self.logger.warning("Pixeltable not enabled - cannot query database")
            return []
        
        try:
            return self.pixeltable_db.get_ads_for_offer(offer_id, limit)
        except Exception as e:
            self.logger.error(f"Error getting ads for offer: {e}")
            return []