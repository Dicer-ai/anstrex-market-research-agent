#!/usr/bin/env python3
"""
Generate descriptions and update database
"""

import os
import pixeltable as pxt
import pandas as pd
from openai import OpenAI
import base64
from dotenv import load_dotenv

load_dotenv()

def encode_image(image_path):
    """Encode image to base64"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def main():
    print("🤖 Generating Image Descriptions")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ No OPENAI_API_KEY found")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Get current data
    pxt.init()
    ads = pxt.get_table('competitive_research.ads')
    data = ads.collect()
    df = pd.DataFrame(data)
    
    print(f"✅ Found {len(df)} ads in database")
    
    # Generate descriptions for first 5 images
    results = []
    count = 0
    
    for idx, row in df.iterrows():
        if count >= 5:  # Only do 5 for demo
            break
            
        image_path = row['local_image_path']
        if not image_path or not os.path.exists(image_path):
            continue
        
        print(f"\n[{count+1}/5] Processing: {row['creative_title'][:50]}...")
        
        try:
            base64_image = encode_image(image_path)
            
            # Generate freeform description
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Describe this advertisement image in detail. What do you see? Include all text, visual elements, colors, and layout."},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }],
                max_tokens=500
            )
            
            freeform = response.choices[0].message.content
            
            # Generate forensic analysis
            response2 = client.chat.completions.create(
                model="gpt-4o",
                messages=[{
                    "role": "user", 
                    "content": [
                        {"type": "text", "text": "List every element in this image systematically: 1) All text (exact wording), 2) Colors used, 3) Objects/people visible, 4) Layout structure"},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }],
                max_tokens=800
            )
            
            forensic = response2.choices[0].message.content
            
            results.append({
                'creative_id': row['creative_id'],
                'creative_title': row['creative_title'],
                'image_description_freeform': freeform,
                'image_description_forensic': forensic
            })
            
            print(f"  ✅ Generated descriptions")
            print(f"  Freeform preview: {freeform[:150]}...")
            
            count += 1
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
    
    # Save results
    if results:
        results_df = pd.DataFrame(results)
        results_df.to_csv('generated_descriptions.csv', index=False)
        print(f"\n✅ Generated {len(results)} descriptions")
        print("💾 Saved to generated_descriptions.csv")
        
        # Since we can't easily update Pixeltable, let's create a new table with descriptions
        print("\n🔄 Creating new table with descriptions...")
        
        # Drop old table
        try:
            pxt.drop_table('competitive_research.ads_with_descriptions')
        except:
            pass
        
        # Create new table
        new_table = pxt.create_table('competitive_research.ads_with_descriptions', {
            'creative_id': pxt.String,
            'creative_title': pxt.String,
            'ad_strength': pxt.Float,
            'gravity': pxt.Float,
            'category': pxt.String,
            'landing_page_domain': pxt.String,
            'local_image_path': pxt.String,
            'image_description_freeform': pxt.String,
            'image_description_forensic': pxt.String
        })
        
        # Merge descriptions with original data
        new_rows = []
        desc_map = {r['creative_id']: r for r in results}
        
        for idx, row in df.iterrows():
            desc_data = desc_map.get(row['creative_id'], {})
            new_row = {
                'creative_id': row['creative_id'],
                'creative_title': row['creative_title'],
                'ad_strength': row['ad_strength'],
                'gravity': row['gravity'],
                'category': row['category'],
                'landing_page_domain': row['landing_page_domain'],
                'local_image_path': row['local_image_path'],
                'image_description_freeform': desc_data.get('image_description_freeform', ''),
                'image_description_forensic': desc_data.get('image_description_forensic', '')
            }
            new_rows.append(new_row)
        
        new_table.insert(new_rows)
        print(f"✅ Created new table 'ads_with_descriptions' with {len(new_rows)} rows")
        print("\n📝 Update the UI to use 'competitive_research.ads_with_descriptions' table")
    else:
        print("❌ No descriptions generated")

if __name__ == "__main__":
    main()