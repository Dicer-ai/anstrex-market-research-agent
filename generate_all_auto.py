#!/usr/bin/env python3
"""
Generate descriptions for all remaining images automatically
"""

import os
import pixeltable as pxt
import pandas as pd
from openai import OpenAI
import base64
from dotenv import load_dotenv
import time

load_dotenv()

# Simplified prompts for faster processing
FREEFORM_PROMPT = """
Describe this advertisement image in detail. Include:
- All visible text (exact wording)
- Visual elements (people, products, backgrounds)
- Colors and layout
- Overall message and style
Be thorough but concise.
"""

FORENSIC_PROMPT = """
List every element in this image:
1. TEXT: All text exactly as shown
2. COLORS: Main colors used
3. OBJECTS: What objects/people are visible
4. LAYOUT: How elements are arranged
5. STYLE: Visual style and quality
"""

def encode_image(image_path):
    """Encode image to base64"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_image(client, image_path, prompt, max_tokens=800):
    """Analyze an image using OpenAI's vision model"""
    try:
        base64_image = encode_image(image_path)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                ]
            }],
            max_tokens=max_tokens
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"    ❌ Error: {e}")
        return None

def main():
    print("🤖 Auto-Generating Descriptions for Remaining Images")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ No OPENAI_API_KEY found")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Get current data
    pxt.init()
    ads = pxt.get_table('competitive_research.ads_with_descriptions')
    data = ads.collect()
    df = pd.DataFrame(data)
    
    # Find images without descriptions
    needs_description = df[
        (df['local_image_path'].notna()) & 
        (df['local_image_path'] != '') &
        ((df['image_description_freeform'] == '') | df['image_description_freeform'].isna())
    ]
    
    print(f"📊 Found {len(needs_description)} images needing descriptions")
    print("🚀 Starting automatic generation...\n")
    
    results = []
    
    for idx, (_, row) in enumerate(needs_description.iterrows(), 1):
        image_path = row['local_image_path']
        creative_id = row['creative_id']
        title = row['creative_title'][:40] + '...' if len(row['creative_title']) > 40 else row['creative_title']
        
        print(f"[{idx}/{len(needs_description)}] {title}")
        
        if not os.path.exists(image_path):
            print(f"  ⚠️  Skipped - image not found")
            continue
        
        # Generate descriptions
        freeform = analyze_image(client, image_path, FREEFORM_PROMPT, max_tokens=600)
        time.sleep(0.3)  # Small delay
        
        forensic = analyze_image(client, image_path, FORENSIC_PROMPT, max_tokens=800)
        
        if freeform and forensic:
            results.append({
                'creative_id': creative_id,
                'creative_title': row['creative_title'],
                'image_description_freeform': freeform,
                'image_description_forensic': forensic
            })
            print(f"  ✅ Done")
        
        # Save progress
        if idx % 5 == 0:
            pd.DataFrame(results).to_csv('descriptions_progress.csv', index=False)
            print(f"  💾 Saved {len(results)} descriptions")
        
        time.sleep(0.2)  # Rate limit protection
    
    # Save final results
    results_df = pd.DataFrame(results)
    results_df.to_csv('all_descriptions_complete.csv', index=False)
    print(f"\n✅ Generated {len(results)} new descriptions")
    
    # Update database
    print("\n🔄 Updating database...")
    
    try:
        pxt.drop_table('competitive_research.ads_complete')
    except:
        pass
    
    # Create complete table
    complete_table = pxt.create_table('competitive_research.ads_complete', {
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
    
    # Merge all descriptions
    desc_map = {r['creative_id']: r for r in results}
    
    # Include existing descriptions
    for _, row in df.iterrows():
        if row['creative_id'] not in desc_map and row.get('image_description_freeform'):
            if row['image_description_freeform'] != '':
                desc_map[row['creative_id']] = {
                    'image_description_freeform': row['image_description_freeform'],
                    'image_description_forensic': row.get('image_description_forensic', '')
                }
    
    # Build complete dataset
    complete_rows = []
    for _, row in df.iterrows():
        desc_data = desc_map.get(row['creative_id'], {})
        complete_rows.append({
            'creative_id': row['creative_id'],
            'creative_title': row['creative_title'],
            'ad_strength': row['ad_strength'],
            'gravity': row['gravity'],
            'category': row['category'],
            'landing_page_domain': row['landing_page_domain'],
            'local_image_path': row['local_image_path'],
            'image_description_freeform': desc_data.get('image_description_freeform', ''),
            'image_description_forensic': desc_data.get('image_description_forensic', '')
        })
    
    complete_table.insert(complete_rows)
    
    with_desc = sum(1 for r in complete_rows if r['image_description_freeform'])
    print(f"✅ Database updated: {with_desc}/54 ads have descriptions")
    print("\n🎉 Complete! Update UI to use 'competitive_research.ads_complete' table")

if __name__ == "__main__":
    main()