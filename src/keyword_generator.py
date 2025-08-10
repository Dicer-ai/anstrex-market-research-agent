import openai
from typing import List, Dict
import json
import logging

class KeywordGenerator:
    """
    AI-powered keyword generation for competitive research
    """
    
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
        self.logger = logging.getLogger(__name__)
    
    def generate_keywords(self, offer_data: Dict, max_keywords: int = 10) -> List[str]:
        """
        Generate relevant keywords based on offer data
        
        Args:
            offer_data: Dictionary containing offer information
            max_keywords: Maximum number of keywords to generate
            
        Returns:
            List of generated keywords
        """
        
        title = offer_data.get('title', '')
        summary = offer_data.get('summary', '')
        audience = offer_data.get('audience', '')
        
        prompt = f"""
        Based on this product offer, generate {max_keywords} highly relevant keywords that competitors 
        would likely use in their native advertising campaigns. Focus on keywords that would be used 
        in ad titles and descriptions.

        Product Title: {title}
        Product Summary: {summary}
        Target Audience: {audience}

        Requirements:
        - Generate keywords that competitors would use for similar products
        - Include both specific product terms and broader category terms
        - Mix of short-tail and long-tail keywords
        - Focus on commercial intent keywords
        - Include related problems/solutions the audience might search for
        - Include simple, single-word broad keywords that are highly relevant
        - For skincare: include words like "skin", "wrinkle", "serum", "beauty"
        - For insurance: include words like "insurance", "quote", "coverage"
        - For finance: include words like "loan", "credit", "money"

        Return only a JSON array of keywords, like: ["keyword1", "keyword2", "keyword3"]
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a competitive research expert specializing in native advertising keyword strategy."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            content = response.choices[0].message.content.strip()
            
            # Parse JSON response
            try:
                ai_keywords = json.loads(content)
                if isinstance(ai_keywords, list):
                    # Get category-based simple keywords
                    category_keywords = self._get_category_keywords(offer_data)
                    
                    # Combine and prioritize category keywords first
                    all_keywords = category_keywords + ai_keywords
                    
                    # Remove duplicates while preserving order
                    seen = set()
                    unique_keywords = []
                    for keyword in all_keywords:
                        if keyword.lower() not in seen:
                            seen.add(keyword.lower())
                            unique_keywords.append(keyword)
                    
                    final_keywords = unique_keywords[:max_keywords]
                    self.logger.info(f"Generated {len(final_keywords)} keywords (including {len(category_keywords)} category keywords): {final_keywords}")
                    return final_keywords
            except json.JSONDecodeError:
                self.logger.warning("Failed to parse JSON, extracting keywords manually")
                # Fallback: extract quoted strings
                import re
                keywords = re.findall(r'"([^"]*)"', content)
                return keywords[:max_keywords]
                
        except Exception as e:
            self.logger.error(f"Keyword generation failed: {str(e)}")
            # Fallback keywords based on offer title
            return self._generate_fallback_keywords(title, summary)
        
        return []
    
    def _generate_fallback_keywords(self, title: str, summary: str) -> List[str]:
        """Generate fallback keywords if AI generation fails"""
        
        # Extract key terms from title and summary
        import re
        
        text = f"{title} {summary}".lower()
        
        # Common skincare/serum keywords for Super C Serum example
        fallback_keywords = [
            "vitamin c serum",
            "anti aging serum", 
            "wrinkle cream",
            "age spots treatment",
            "skincare routine",
            "facial serum",
            "anti wrinkle",
            "skin brightening",
            "collagen booster",
            "mature skin care"
        ]
        
        # Filter based on text content
        relevant_keywords = []
        for keyword in fallback_keywords:
            if any(word in text for word in keyword.split()):
                relevant_keywords.append(keyword)
        
        self.logger.info(f"Using fallback keywords: {relevant_keywords}")
        return relevant_keywords[:10]
    
    def _get_category_keywords(self, offer_data: Dict) -> List[str]:
        """Generate simple, broad keywords based on offer category"""
        
        title = offer_data.get('title', '').lower()
        summary = offer_data.get('summary', '').lower()
        combined_text = f"{title} {summary}"
        
        # Prioritized category detection - return only the best matching category
        
        # Skincare/Beauty keywords (highest priority for beauty products)
        skincare_terms = ['serum', 'skincare', 'skin care', 'beauty', 'wrinkle', 'aging', 'vitamin c', 'anti-aging', 'facial']
        if any(term in combined_text for term in skincare_terms):
            return ['skin', 'wrinkle', 'serum', 'beauty', 'skincare', 'aging', 'vitamin c']
        
        # Insurance keywords (specific auto/car insurance terms)
        insurance_terms = ['insurance', 'auto insurance', 'car insurance', 'coverage', 'policy', 'premium']
        if any(term in combined_text for term in insurance_terms):
            return ['insurance', 'auto insurance', 'car insurance', 'quote', 'coverage']
        
        # Tech/Software keywords  
        tech_terms = ['software', 'app', 'technology', 'ai', 'saas', 'platform', 'digital']
        if any(term in combined_text for term in tech_terms):
            return ['software', 'app', 'technology', 'online']
        
        # Health keywords
        health_terms = ['health', 'medical', 'doctor', 'treatment', 'healthcare', 'medicine']
        if any(term in combined_text for term in health_terms):
            return ['health', 'medical', 'doctor', 'treatment']
        
        # Finance keywords (only if no other categories match)
        finance_terms = ['loan', 'credit', 'financial', 'bank', 'investment', 'mortgage']
        if any(term in combined_text for term in finance_terms):
            return ['loan', 'credit', 'finance']
        
        # Fallback: if "money" appears but no specific finance terms, don't add finance keywords
        # This prevents "money-back guarantee" from triggering finance category
        
        return []
    
    def expand_keywords(self, base_keywords: List[str]) -> List[str]:
        """
        Expand base keywords with related terms and variations
        """
        
        prompt = f"""
        Expand this list of keywords with related terms, synonyms, and variations that would be 
        used in competitive native advertising campaigns:

        Base Keywords: {', '.join(base_keywords)}

        Generate 15-20 additional related keywords that:
        - Are synonyms or variations of the base keywords
        - Target similar customer intents
        - Include problem-focused keywords (e.g., if base is "vitamin c serum", add "dull skin", "dark spots")
        - Include benefit-focused keywords
        - Are commonly used in skincare/beauty advertising

        Return only a JSON array of the NEW keywords (don't repeat the original ones).
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a competitive research expert specializing in native advertising keyword strategy."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=600
            )
            
            content = response.choices[0].message.content.strip()
            
            try:
                expanded_keywords = json.loads(content)
                if isinstance(expanded_keywords, list):
                    all_keywords = base_keywords + expanded_keywords
                    self.logger.info(f"Expanded to {len(all_keywords)} total keywords")
                    return all_keywords
            except json.JSONDecodeError:
                pass
                
        except Exception as e:
            self.logger.error(f"Keyword expansion failed: {str(e)}")
        
        return base_keywords