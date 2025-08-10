#!/usr/bin/env python3
"""
Anstrex Competitive Research MVP
Execute competitive research for Super C Serum offer
"""

import os
import sys
import json
from dotenv import load_dotenv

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
    """Main execution function"""
    
    # Load environment variables
    load_dotenv()
    
    # Configuration - check for command line argument
    if len(sys.argv) > 1:
        OFFER_ID = sys.argv[1]
    else:
        OFFER_ID = "cm4cw2c3j0003bacpbo88ld5l"  # Default: Super C Serum
    
    OFFERS_FILE = "offers-2025-08-05.json"
    OUTPUT_DIR = "outputs"
    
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
    
    print("🚀 Starting Anstrex Competitive Research MVP")
    print(f"   Target Offer: {OFFER_ID}")
    
    # Load offer data
    print("📁 Loading offer data...")
    offer_data = load_offer_data(OFFERS_FILE, OFFER_ID)
    
    if not offer_data:
        print("❌ Failed to load offer data")
        return False
    
    print(f"✅ Loaded offer: {offer_data.get('title', 'Unknown')}")
    print(f"   Summary: {offer_data.get('summary', 'No summary')[:100]}...")
    print(f"   Target Audience: {offer_data.get('audience', 'No audience specified')}")
    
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
    
    # Execute research
    print("\n🔍 Executing competitive research...")
    print("   This may take several minutes...")
    
    try:
        result = researcher.research_offer(
            offer_data=offer_data,
            max_keywords=10,
            max_ads_per_sort=10,
            geo="US"
        )
        
        if result:
            print(f"\n✅ Research completed successfully!")
            print(f"   📊 Generated {len(result.keywords)} keywords")
            print(f"   🎯 Found {result.total_ads_found} unique ads")  
            print(f"   📸 Downloaded {len(result.image_paths)} images")
            print(f"   💾 Results saved to: outputs/super-c-serum_{OFFER_ID}/")
            
            # Display some key findings
            print(f"\n📈 Key Findings:")
            print(f"   Keywords: {', '.join(result.keywords[:5])}{'...' if len(result.keywords) > 5 else ''}")
            
            if result.ad_strength_results:
                top_strength = result.ad_strength_results[0]
                print(f"   Top Ad by Strength: '{top_strength.get('creative_title', 'N/A')[:50]}...' (Strength: {top_strength.get('ad_strength', 'N/A')})")
            
            if result.ad_gravity_results:  
                top_gravity = result.ad_gravity_results[0]
                print(f"   Top Ad by Gravity: '{top_gravity.get('creative_title', 'N/A')[:50]}...' (Gravity: {top_gravity.get('gravity', 'N/A')})")
            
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
        print("\n🎉 Competitive research completed successfully!")
        print("   Check the outputs directory for detailed results and downloaded images.")
    else:
        print("\n💥 Research failed. Please check the errors above.")
        sys.exit(1)