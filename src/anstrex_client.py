import requests
import json
import time
from typing import Dict, List, Optional
import logging

class AnstrexClient:
    """
    Anstrex Native API client for competitive research
    """
    
    def __init__(self, api_key: str, base_url: str = "https://restapi.anstrex.com"):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
        
        # Try both common authentication methods
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'X-API-Key': api_key
        })
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def search_creatives(self, 
                        keywords: List[str], 
                        geo: str = "US",
                        sort_by: str = "ad_strength_desc",
                        max_results: int = 25) -> Dict:
        """
        Search for native ad creatives using keywords
        
        Args:
            keywords: List of search keywords
            geo: Target geography (default: US)
            sort_by: Sort method (ad_strength_desc, gravity_desc, etc.)
            max_results: Maximum results per page (default: 25)
            
        Returns:
            API response with creative data
        """
        
        endpoint = f"{self.base_url}/product/native/get/creatives"
        
        # Build search query using OR operator for multiple keywords
        search_queries = []
        for keyword in keywords:
            search_queries.append({
                "scope": "creative_title",
                "value": keyword
            })
        
        # Join queries with OR operator
        if len(search_queries) > 1:
            search_query = {
                "or": search_queries
            }
        else:
            search_query = search_queries[0] if search_queries else {}
        
        payload = {
            "search": [search_query] if search_query else [],
            "filters": [
                {
                    "scope": "geo",
                    "value": [geo]
                }
            ],
            "sort": sort_by,
            "page": 1
        }
        
        try:
            self.logger.info(f"Searching creatives with keywords: {keywords}")
            self.logger.info(f"Using endpoint: {endpoint}")
            self.logger.info(f"Payload: {json.dumps(payload, indent=2)}")
            
            response = self.session.post(endpoint, json=payload, timeout=60)
            
            self.logger.info(f"Response status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                # Handle different response structures
                if 'creative_data' in data:
                    creative_count = len(data['creative_data'])
                    self.logger.info(f"Found {creative_count} creatives in 'creative_data'")
                    # Debug: show structure of creative_data
                    creative_data = data['creative_data']
                    self.logger.info(f"creative_data type: {type(creative_data)}")
                    if isinstance(creative_data, dict) and creative_data:
                        first_key = list(creative_data.keys())[0]
                        first_item = creative_data[first_key]
                        self.logger.info(f"First creative key: {first_key}, type: {type(first_item)}")
                        if isinstance(first_item, dict):
                            self.logger.info(f"First creative fields: {list(first_item.keys())[:5]}")
                    elif isinstance(creative_data, list) and creative_data:
                        first_item = creative_data[0]
                        self.logger.info(f"First creative type: {type(first_item)}")
                        if isinstance(first_item, dict):
                            self.logger.info(f"First creative fields: {list(first_item.keys())[:5]}")
                elif 'data' in data:
                    creative_count = len(data['data'])
                    self.logger.info(f"Found {creative_count} creatives in 'data'")
                else:
                    self.logger.info(f"Response structure: {list(data.keys()) if isinstance(data, dict) else type(data)}")
                return data
            else:
                self.logger.error(f"API Error {response.status_code}: {response.text}")
                # Try to parse error response
                try:
                    error_data = response.json()
                    return {"error": f"HTTP {response.status_code}", "message": response.text, "details": error_data}
                except:
                    return {"error": f"HTTP {response.status_code}", "message": response.text}
                
        except Exception as e:
            self.logger.error(f"Request failed: {str(e)} (type: {type(e)})")
            import traceback
            self.logger.error(f"Full traceback: {traceback.format_exc()}")
            return {"error": "request_failed", "message": str(e)}
    
    def get_top_creatives_by_strength(self, keywords: List[str], 
                                    geo: str = "US", 
                                    limit: int = 10) -> List[Dict]:
        """Get top creatives sorted by ad strength"""
        result = self.search_creatives(keywords, geo, "ad_strength_desc", limit)
        
        # Handle different response structures
        if "creative_data" in result:
            return list(result["creative_data"].values())[:limit]
        elif "data" in result:
            if isinstance(result["data"], dict):
                return list(result["data"].values())[:limit]
            elif isinstance(result["data"], list):
                return result["data"][:limit]
        return []
    
    def get_top_creatives_by_gravity(self, keywords: List[str], 
                                   geo: str = "US", 
                                   limit: int = 10) -> List[Dict]:
        """Get top creatives sorted by ad gravity"""
        result = self.search_creatives(keywords, geo, "gravity_desc", limit)
        
        # Handle different response structures
        if "creative_data" in result:
            return list(result["creative_data"].values())[:limit]
        elif "data" in result:
            if isinstance(result["data"], dict):
                return list(result["data"].values())[:limit]
            elif isinstance(result["data"], list):
                return result["data"][:limit]
        return []
    
    def test_connection(self) -> bool:
        """Test API connection and authentication"""
        try:
            self.logger.info("Testing API connection...")
            # Simple test query
            test_result = self.search_creatives(["skincare"], max_results=1)
            
            if "error" in test_result:
                self.logger.error(f"API test failed: {test_result}")
                return False
            elif "creative_data" in test_result or "data" in test_result:
                self.logger.info("API connection test successful")
                return True
            else:
                self.logger.warning(f"Unexpected response structure: {list(test_result.keys()) if isinstance(test_result, dict) else type(test_result)}")
                return False
        except Exception as e:
            self.logger.error(f"Connection test exception: {e}")
            return False