#!/usr/bin/env python3
"""
Simple script to load existing research data into Pixeltable database
"""

import os
import json
import pixeltable as pxt
from datetime import datetime
import uuid

def main():
    print("🚀 Loading research data into Pixeltable...")
    
    # Initialize Pixeltable
    pxt.init()
    
    # Create directory if it doesn't exist
    if 'competitive_research' not in pxt.list_dirs():
        pxt.create_dir('competitive_research')
        print("✅ Created competitive_research directory")
    
    # Create or get tables
    try:
        ads_table = pxt.get_table('competitive_research.ads')
        print("📊 Using existing ads table")
    except:
        # Create ads table
        ads_table = pxt.create_table('competitive_research.ads', {
            'creative_id': pxt.String,
            'offer_id': pxt.String,
            'creative_title': pxt.String,
            'ad_strength': pxt.Float,
            'gravity': pxt.Float,
            'category': pxt.String,
            'landing_page_domain': pxt.String,
            'landing_page_url': pxt.String,
            'first_seen': pxt.String,
            'last_seen': pxt.String,
            'geo': pxt.Json,
            'devices': pxt.Json,
            'ad_networks': pxt.Json,
            'languages': pxt.Json,
            'image_url': pxt.String,
            'local_image_path': pxt.String,
            'session_id': pxt.String
        })
        print("✅ Created ads table")
    
    # Load JSON data
    json_path = "outputs/super-c-serum-extended-20250811_205940/super-c-serum_cm4cw2c3j0003bacpbo88ld5l/competitive_research_results.json"
    
    if not os.path.exists(json_path):
        print(f"❌ File not found: {json_path}")
        return
    
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Get unique ads
    all_ads = {}
    for ad in data.get('ad_strength_results', []) + data.get('ad_gravity_results', []):
        creative_id = ad.get('creative_id')
        if creative_id and creative_id not in all_ads:
            all_ads[creative_id] = ad
    
    print(f"\n📊 Loading {len(all_ads)} unique ads...")
    
    # Prepare rows for insertion
    rows = []
    session_id = str(uuid.uuid4())[:8]
    
    for creative_id, ad in all_ads.items():
        # Find image path
        image_path = None
        images_dir = "outputs/super-c-serum-extended-20250811_205940/super-c-serum_cm4cw2c3j0003bacpbo88ld5l/images"
        for img_id, img_file in data.get('image_files', {}).items():
            if img_id == creative_id:
                image_path = os.path.join(images_dir, os.path.basename(img_file))
                break
        
        row = {
            'creative_id': str(creative_id),
            'offer_id': data.get('offer_data', {}).get('id', ''),
            'creative_title': ad.get('creative_title', '') or '',
            'ad_strength': float(ad.get('ad_strength', 0)),
            'gravity': float(ad.get('gravity', 0)),
            'category': ad.get('category', '') or '',
            'landing_page_domain': ad.get('landing_page_domain', '') or '',
            'landing_page_url': ad.get('landing_page_url', '') or '',
            'first_seen': ad.get('first_seen', '') or '',
            'last_seen': ad.get('last_seen', '') or '',
            'geo': ad.get('geo', []),
            'devices': ad.get('devices', []),
            'ad_networks': ad.get('ad_networks', []),
            'languages': ad.get('languages', []),
            'image_url': ad.get('original_image_url', '') or '',
            'local_image_path': image_path or '',
            'session_id': session_id
        }
        rows.append(row)
    
    # Insert data
    print(f"💾 Inserting {len(rows)} rows into database...")
    ads_table.insert(rows)
    
    # Verify data
    count = ads_table.count()
    print(f"\n✅ Success! Database now contains {count} ads")
    
    # Show sample data
    print("\n📊 Sample data (top 5 by ad_strength):")
    sample = ads_table.select(
        ads_table.creative_id,
        ads_table.creative_title,
        ads_table.ad_strength,
        ads_table.gravity
    ).order_by(ads_table.ad_strength, asc=False).limit(5).collect()
    
    for i, row in enumerate(sample, 1):
        title = row['creative_title'][:50] + '...' if len(row['creative_title']) > 50 else row['creative_title']
        print(f"  {i}. {title}")
        print(f"     Strength: {row['ad_strength']}, Gravity: {row['gravity']}")
    
    print("\n🎉 Data loaded successfully!")
    print("\nTo view data, use:")
    print("  python -c \"import pixeltable as pxt; pxt.init(); pxt.get_table('competitive_research.ads').show()\"")

if __name__ == "__main__":
    main()