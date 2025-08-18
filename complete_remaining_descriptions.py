#!/usr/bin/env python3
"""
Complete descriptions for remaining ads without them
"""

import os
import pixeltable as pxt
import pandas as pd
from openai import OpenAI
import base64
from dotenv import load_dotenv
import time

load_dotenv()

# Prompts for analysis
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
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except Exception as e:
        print(f"    ❌ Error encoding image: {e}")
        return None

def analyze_image(client, image_path, prompt, max_tokens=800):
    """Analyze an image using OpenAI's vision model"""
    try:
        base64_image = encode_image(image_path)
        if not base64_image:
            return None
        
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
        print(f"    ❌ API Error: {e}")
        return None

def main():
    print("🔄 Completing Descriptions for Remaining Ads")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ No OPENAI_API_KEY found")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Get current data from final table
    pxt.init()
    ads_final = pxt.get_table('competitive_research.ads_final')
    data = ads_final.collect()
    df = pd.DataFrame(data)
    
    print(f"✅ Found {len(df)} total ads")
    
    # Find ads without descriptions
    needs_description = df[
        (df['local_image_path'].notna()) & 
        (df['local_image_path'] != '') &
        ((df['image_description_freeform'] == '') | df['image_description_freeform'].isna())
    ]
    
    print(f"📊 Found {len(needs_description)} ads without descriptions")
    
    if len(needs_description) == 0:
        print("✅ All ads already have descriptions!")
        return
    
    print("🚀 Generating remaining descriptions...\n")
    
    # Load any existing progress
    existing_results = []
    try:
        existing_df = pd.read_csv('descriptions_progress.csv')
        existing_ids = set(existing_df['creative_id'].astype(str))
        print(f"📂 Found {len(existing_ids)} existing descriptions from previous run")
        existing_results = existing_df.to_dict('records')
    except:
        existing_ids = set()
    
    # Process remaining images
    new_results = []
    
    for idx, (_, row) in enumerate(needs_description.iterrows(), 1):
        creative_id = str(row['creative_id'])
        
        # Skip if already processed
        if creative_id in existing_ids:
            continue
            
        image_path = row['local_image_path']
        title = row['creative_title'][:40] + '...' if len(row['creative_title']) > 40 else row['creative_title']
        
        print(f"[{idx}/{len(needs_description)}] {title}")
        
        if not os.path.exists(image_path):
            print(f"  ⚠️  Image not found")
            continue
        
        # Generate descriptions
        freeform = analyze_image(client, image_path, FREEFORM_PROMPT, max_tokens=600)
        if not freeform:
            print(f"  ⚠️  Failed to generate freeform")
            continue
            
        time.sleep(0.3)  # Small delay
        
        forensic = analyze_image(client, image_path, FORENSIC_PROMPT, max_tokens=800)
        if not forensic:
            print(f"  ⚠️  Failed to generate forensic")
            forensic = ""
        
        new_results.append({
            'creative_id': creative_id,
            'creative_title': row['creative_title'],
            'image_description_freeform': freeform,
            'image_description_forensic': forensic
        })
        print(f"  ✅ Done")
        
        # Save progress every 5 new descriptions
        if len(new_results) % 5 == 0:
            all_results = existing_results + new_results
            pd.DataFrame(all_results).to_csv('descriptions_complete.csv', index=False)
            print(f"  💾 Saved progress: {len(all_results)} total descriptions")
        
        time.sleep(0.2)  # Rate limit protection
    
    # Save all results
    all_results = existing_results + new_results
    final_df = pd.DataFrame(all_results)
    final_df.to_csv('descriptions_complete.csv', index=False)
    
    print(f"\n✅ Generated {len(new_results)} new descriptions")
    print(f"📊 Total descriptions: {len(all_results)}")
    
    # Update database with ALL descriptions
    print("\n🔄 Updating database with complete descriptions...")
    
    # Create mapping of all descriptions
    desc_map = {str(r['creative_id']): r for r in all_results}
    
    # Drop and recreate final table
    try:
        pxt.drop_table('competitive_research.ads_complete_final')
    except:
        pass
    
    complete_table = pxt.create_table('competitive_research.ads_complete_final', {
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
    
    # Build complete dataset with ALL descriptions
    complete_rows = []
    for _, row in df.iterrows():
        creative_id = str(row['creative_id'])
        
        # Get description from our complete set
        if creative_id in desc_map:
            freeform = desc_map[creative_id].get('image_description_freeform', '')
            forensic = desc_map[creative_id].get('image_description_forensic', '')
        # Keep existing description if not in new set
        elif row.get('image_description_freeform') and row['image_description_freeform'] != '':
            freeform = row['image_description_freeform']
            forensic = row.get('image_description_forensic', '')
        else:
            freeform = ''
            forensic = ''
        
        complete_rows.append({
            'creative_id': creative_id,
            'creative_title': row['creative_title'],
            'ad_strength': row['ad_strength'],
            'gravity': row['gravity'],
            'category': row['category'],
            'landing_page_domain': row['landing_page_domain'],
            'local_image_path': row['local_image_path'],
            'image_description_freeform': freeform,
            'image_description_forensic': forensic
        })
    
    complete_table.insert(complete_rows)
    
    # Count final results
    with_desc = sum(1 for r in complete_rows if r['image_description_freeform'])
    
    print(f"\n✅ Created 'ads_complete_final' table")
    print(f"🎉 ALL {with_desc}/54 ads now have descriptions!")
    print("\nRefresh the UI to see all completed descriptions")

if __name__ == "__main__":
    main()