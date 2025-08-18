#!/usr/bin/env python3
"""
Load existing research data into Pixeltable database
"""

import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv
import uuid

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from pixeltable_integration import PixeltableDatabase

def load_existing_research_to_pixeltable():
    """Load existing JSON research results into Pixeltable"""
    
    # Load environment variables
    load_dotenv()
    
    # Get API key
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    print("🚀 Loading existing research data into Pixeltable...")
    print("=" * 60)
    
    # Initialize Pixeltable database
    print("\n📊 Initializing Pixeltable database...")
    db = PixeltableDatabase(enable_vision_analysis=(openai_api_key is not None))
    
    if openai_api_key:
        print("✅ OpenAI API key found - vision analysis will be enabled")
    else:
        print("⚠️  No OpenAI API key - vision analysis will be skipped")
    
    # Find the most recent research results
    output_dir = "outputs/super-c-serum-extended-20250811_205940/super-c-serum_cm4cw2c3j0003bacpbo88ld5l"
    json_file = os.path.join(output_dir, "competitive_research_results.json")
    images_dir = os.path.join(output_dir, "images")
    
    if not os.path.exists(json_file):
        print(f"❌ Research results not found at: {json_file}")
        return False
    
    print(f"\n📁 Loading from: {output_dir}")
    
    # Load the JSON data
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    research_metadata = data.get('research_metadata', {})
    offer_data = data.get('offer_data', {})
    ad_strength_results = data.get('ad_strength_results', [])
    ad_gravity_results = data.get('ad_gravity_results', [])
    
    print(f"\n📊 Found data:")
    print(f"   - Offer: {offer_data.get('title', 'Unknown')}")
    print(f"   - Total ads: {research_metadata.get('total_ads_found', 0)}")
    print(f"   - Total images: {research_metadata.get('total_images_downloaded', 0)}")
    
    # Create a research session
    session_id = str(uuid.uuid4())
    print(f"\n🔄 Creating research session: {session_id[:8]}...")
    
    db.create_research_session(
        session_id=session_id,
        search_keywords=research_metadata.get('keywords_used', []),
        total_ads_found=research_metadata.get('total_ads_found', 0)
    )
    
    # Store the offer
    print(f"\n📝 Storing offer data...")
    db.store_offer(offer_data)
    
    # Combine and deduplicate ads
    all_ads = {}
    for ad in ad_strength_results + ad_gravity_results:
        creative_id = ad.get('creative_id')
        if creative_id and creative_id not in all_ads:
            all_ads[creative_id] = ad
    
    print(f"\n🎯 Processing {len(all_ads)} unique ads...")
    
    # Store each ad
    stored_count = 0
    for i, (creative_id, ad) in enumerate(all_ads.items(), 1):
        # Find the corresponding image file
        image_filename = None
        for img_id, img_path in data.get('image_files', {}).items():
            if img_id == creative_id:
                image_filename = os.path.basename(img_path)
                break
        
        if image_filename:
            local_image_path = os.path.join(images_dir, image_filename)
        else:
            # Try to find image by creative_id pattern
            for file in os.listdir(images_dir):
                if creative_id in file:
                    local_image_path = os.path.join(images_dir, file)
                    break
            else:
                local_image_path = None
        
        # Prepare ad data for storage
        ad_data = {
            'creative_id': creative_id,
            'offer_id': offer_data.get('id'),
            'creative_title': ad.get('creative_title'),
            'ad_strength': ad.get('ad_strength'),
            'gravity': ad.get('gravity'),
            'geo': ad.get('geo', []),
            'devices': ad.get('devices', []),
            'ad_networks': ad.get('ad_networks', []),
            'affiliate_networks': ad.get('affiliate_networks', []),
            'tracking_platforms': ad.get('tracking_platforms', []),
            'languages': ad.get('languages', []),
            'category': ad.get('category'),
            'landing_page_domain': ad.get('landing_page_domain'),
            'landing_page_url': ad.get('landing_page_url'),
            'first_seen': ad.get('first_seen'),
            'last_seen': ad.get('last_seen'),
            'research_session_id': session_id,
            'search_keywords': research_metadata.get('keywords_used', []),
            'image_url': ad.get('original_image_url'),
            'local_image_path': local_image_path
        }
        
        # Store the ad
        try:
            db.store_ad(ad_data)
            stored_count += 1
            
            if i % 10 == 0:
                print(f"   Processed {i}/{len(all_ads)} ads...")
                
        except Exception as e:
            print(f"   ⚠️  Error storing ad {creative_id}: {e}")
    
    print(f"\n✅ Successfully stored {stored_count} ads in Pixeltable!")
    
    # Show database stats
    print("\n📊 Database Statistics:")
    stats = db.get_stats()
    print(f"   - Total ads: {stats.get('total_ads', 0)}")
    print(f"   - Total offers: {stats.get('total_offers', 0)}")
    print(f"   - Total sessions: {stats.get('total_sessions', 0)}")
    
    # Show how to query
    print("\n" + "=" * 60)
    print("🔍 HOW TO VIEW YOUR DATA:")
    print("=" * 60)
    print("""
1. Run the check script:
   python check_pixeltable_data.py

2. Interactive Python:
   ```python
   import pixeltable as pxt
   pxt.init()
   
   # Get the ads table
   ads = pxt.get_table('competitive_research.ads')
   
   # View data
   ads.select(ads.creative_title, ads.ad_strength).limit(10).show()
   ```

3. Use the query methods:
   ```python
   from pixeltable_integration import PixeltableDatabase
   
   db = PixeltableDatabase()
   
   # Get top performers
   top_ads = db.get_top_performers('ad_strength', limit=10)
   for ad in top_ads:
       print(f"{ad['creative_title'][:50]}... - Strength: {ad['ad_strength']}")
   ```
    """)
    
    return True

if __name__ == "__main__":
    success = load_existing_research_to_pixeltable()
    
    if success:
        print("\n🎉 Data successfully loaded into Pixeltable!")
    else:
        print("\n❌ Failed to load data")