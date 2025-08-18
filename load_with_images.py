#!/usr/bin/env python3
"""
Reload Pixeltable with correct image paths and generate sample descriptions
"""

import os
import json
import pixeltable as pxt
import pandas as pd
from openai import OpenAI
import base64
from dotenv import load_dotenv

# Load environment
load_dotenv()

def encode_image(image_path):
    """Encode image to base64"""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except:
        return None

def generate_sample_descriptions():
    """Generate descriptions for first 3 images as a demo"""
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("⚠️  No OpenAI API key - skipping descriptions")
        return {}
    
    print("\n🤖 Generating sample descriptions for first 3 images...")
    client = OpenAI(api_key=api_key)
    
    # Load mapping
    mapping_df = pd.read_csv('image_path_mapping.csv')
    descriptions = {}
    
    for i in range(min(3, len(mapping_df))):
        row = mapping_df.iloc[i]
        creative_id = row['creative_id']
        image_path = row['local_image_path']
        
        if not os.path.exists(image_path):
            continue
            
        print(f"  Analyzing image {i+1}/3...")
        
        try:
            base64_image = encode_image(image_path)
            if not base64_image:
                continue
            
            # Simple description
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Describe this advertisement image. What products, text, and visual elements do you see?"},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }],
                max_tokens=300
            )
            
            descriptions[creative_id] = {
                'freeform': response.choices[0].message.content,
                'forensic': f"[Sample forensic analysis for {creative_id}]"
            }
            
        except Exception as e:
            print(f"    Error: {e}")
            continue
    
    return descriptions

def main():
    print("🔄 Reloading Pixeltable with correct image paths")
    print("=" * 60)
    
    # Drop and recreate table with correct data
    pxt.init()
    
    # Drop existing table
    try:
        pxt.drop_table('competitive_research.ads')
        print("✅ Dropped existing table")
    except:
        pass
    
    # Create new table with all columns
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
        'session_id': pxt.String,
        'image_description_freeform': pxt.String,
        'image_description_forensic': pxt.String
    })
    print("✅ Created new table with description columns")
    
    # Load original data
    json_path = "outputs/super-c-serum-extended-20250811_205940/super-c-serum_cm4cw2c3j0003bacpbo88ld5l/competitive_research_results.json"
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Load image mapping
    mapping_df = pd.read_csv('image_path_mapping.csv')
    path_map = dict(zip(mapping_df['creative_id'].astype(str), mapping_df['local_image_path']))
    
    # Generate sample descriptions
    descriptions = generate_sample_descriptions()
    
    # Prepare all ads with correct paths
    all_ads = {}
    for ad in data.get('ad_strength_results', []) + data.get('ad_gravity_results', []):
        creative_id = str(ad.get('creative_id'))
        if creative_id not in all_ads:
            all_ads[creative_id] = ad
    
    # Build rows with all data
    rows = []
    for creative_id, ad in all_ads.items():
        desc_data = descriptions.get(creative_id, {})
        
        row = {
            'creative_id': creative_id,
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
            'local_image_path': path_map.get(creative_id, ''),
            'session_id': 'reload_001',
            'image_description_freeform': desc_data.get('freeform', ''),
            'image_description_forensic': desc_data.get('forensic', '')
        }
        rows.append(row)
    
    # Insert all data
    print(f"\n💾 Inserting {len(rows)} rows...")
    ads_table.insert(rows)
    
    # Verify
    count = ads_table.count()
    sample = ads_table.limit(1).collect()[0]
    
    print(f"\n✅ Success! Loaded {count} ads")
    print(f"   Sample image path: {sample.get('local_image_path', 'N/A')[:50]}...")
    
    if descriptions:
        print(f"\n📝 Generated {len(descriptions)} sample descriptions")
        print("   Refresh the UI to see them!")
    
    print("\n🎉 Database ready! Refresh the web UI to see the data.")

if __name__ == "__main__":
    main()