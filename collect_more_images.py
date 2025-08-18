#!/usr/bin/env python3
"""
Extended Anstrex Competitive Research for Super C Serum
Collects ~50 skincare/wrinkle/anti-aging ad examples
"""

import os
import sys
import json
from dotenv import load_dotenv
from datetime import datetime

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from competitive_research import CompetitiveResearcher

def load_offer_data(offers_file: str, offer_id: str):
    """Load specific offer data from JSON file"""
    
    try:
        with open(offers_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Find the specific offer
        for offer in data:
            if offer.get('id') == offer_id:
                return offer
        
        print(f"Offer with ID {offer_id} not found")
        return None
        
    except Exception as e:
        print(f"Error loading offers file: {e}")
        return None

def main():
    """Main execution function for extended image collection"""
    
    # Load environment variables
    load_dotenv()
    
    # Configuration for Super C Serum
    OFFER_ID = "cm4cw2c3j0003bacpbo88ld5l"  # Super C Serum
    OFFERS_FILE = "offers-2025-08-05.json"
    
    # Create special output directory for this extended collection
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    OUTPUT_DIR = f"outputs/super-c-serum-extended-{timestamp}"
    
    # Get API keys from environment
    anstrex_api_key = os.getenv('ANSTREX_API_KEY')
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    if not anstrex_api_key:
        print("ERROR: ANSTREX_API_KEY not found in environment variables")
        print("Please set your Anstrex API key in .env file or environment")
        return False
    
    if not openai_api_key:
        print("ERROR: OPENAI_API_KEY not found in environment variables") 
        print("Please set your OpenAI API key in .env file or environment")
        return False
    
    print("🚀 Starting Extended Anstrex Competitive Research for Super C Serum")
    print(f"   Target: Collect ~50 skincare/anti-aging ad examples")
    print(f"   Output Directory: {OUTPUT_DIR}")
    
    # Load offer data
    print("\n📁 Loading offer data...")
    offer_data = load_offer_data(OFFERS_FILE, OFFER_ID)
    
    if not offer_data:
        print("❌ Failed to load offer data")
        return False
    
    print(f"✅ Loaded offer: {offer_data.get('title', 'Unknown')}")
    print(f"   Summary: {offer_data.get('summary', 'No summary')[:100]}...")
    
    # Initialize researcher
    print("\n🔬 Initializing competitive researcher...")
    try:
        researcher = CompetitiveResearcher(
            anstrex_api_key=anstrex_api_key,
            openai_api_key=openai_api_key,
            output_base_dir=OUTPUT_DIR
        )
        print("✅ Researcher initialized successfully")
        
        # Test API connection
        print("🔗 Testing Anstrex API connection...")
        if not researcher.anstrex_client.test_connection():
            print("⚠️  Warning: API connection test failed - proceeding anyway")
        else:
            print("✅ API connection successful")
            
    except Exception as e:
        print(f"❌ Failed to initialize researcher: {e}")
        return False
    
    # Execute research with increased parameters for more images
    print("\n🔍 Executing extended competitive research...")
    print("   Configuration:")
    print("   - Max Keywords: 20 (increased from 10)")
    print("   - Max Ads per Sort: 30 (increased from 10)")
    print("   - Geographic Target: US")
    print("   This may take several minutes...")
    
    try:
        result = researcher.research_offer(
            offer_data=offer_data,
            max_keywords=20,  # Increased to get more diverse results
            max_ads_per_sort=30,  # Increased to get more ads per search
            geo="US"
        )
        
        if result:
            print(f"\n✅ Research completed successfully!")
            print(f"   📊 Generated {len(result.keywords)} keywords")
            print(f"   🎯 Found {result.total_ads_found} unique ads")  
            print(f"   📸 Downloaded {len(result.image_paths)} images")
            print(f"   💾 Results saved to: {OUTPUT_DIR}/")
            
            # Display keywords used
            print(f"\n🔑 Keywords Used:")
            for i, keyword in enumerate(result.keywords, 1):
                print(f"   {i:2}. {keyword}")
            
            # Display some key findings
            print(f"\n📈 Top Performing Ads:")
            
            if result.ad_strength_results:
                print("\n   By Ad Strength:")
                for i, ad in enumerate(result.ad_strength_results[:5], 1):
                    title = ad.get('creative_title', 'N/A')[:60]
                    strength = ad.get('ad_strength', 'N/A')
                    print(f"   {i}. '{title}...' (Strength: {strength})")
            
            if result.ad_gravity_results:  
                print("\n   By Ad Gravity:")
                for i, ad in enumerate(result.ad_gravity_results[:5], 1):
                    title = ad.get('creative_title', 'N/A')[:60]
                    gravity = ad.get('gravity', 'N/A')
                    print(f"   {i}. '{title}...' (Gravity: {gravity})")
            
            # Summary
            print(f"\n📊 Collection Summary:")
            print(f"   Total unique images collected: {len(result.image_paths)}")
            if len(result.image_paths) < 50:
                print(f"   Note: Collected {len(result.image_paths)} images (target was ~50)")
                print(f"   You may want to run again with different parameters or keywords")
            else:
                print(f"   ✅ Successfully collected {len(result.image_paths)} images!")
            
            return True
            
        else:
            print("❌ Research failed - no results returned")
            return False
            
    except Exception as e:
        print(f"❌ Research execution failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    
    if success:
        print("\n🎉 Extended competitive research completed successfully!")
        print("   Check the outputs directory for detailed results and downloaded images.")
        print("   Images are perfect for reference in creating new native ad creatives!")
    else:
        print("\n💥 Research failed. Please check the errors above.")
        sys.exit(1)