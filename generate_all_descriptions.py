#!/usr/bin/env python3
"""
Generate detailed descriptions for ALL images using GPT-4o
"""

import os
import pixeltable as pxt
import pandas as pd
from openai import OpenAI
import base64
from dotenv import load_dotenv
import time
import json

load_dotenv()

# Full prompts for comprehensive analysis
IMAGE_DESCRIPTION_PROMPT_FREEFORM = """
Analyze this digital advertisement image and describe only what you observe. Provide factual descriptions without interpretations, suggestions, or performance insights:

Produce a very detailed description of the image.
"""

FORENSIC_DESCRIPTION_PROMPT = """
You are a forensic image analyst documenting EVERY observable detail in this advertisement. Record only factual observations without interpretations, quality judgments, or effectiveness assessments.

## SPATIAL INVENTORY
Document all distinct visual elements:
• EXACT count of people (if any): number, apparent age ranges, visible body parts
• EXACT count of products: individual items, groupings, arrangements
• EXACT count of text blocks: headlines, body text, captions, labels
• EXACT count of shapes/badges/buttons: geometric elements, CTAs, decorative elements
• Total distinct element count: [provide sum]

## TEXT EXTRACTION - VERBATIM
Transcribe ALL text exactly as shown (preserve case, spacing, punctuation):
• Primary text (largest): "[exact text]"
• Secondary text: "[exact text]"
• Tertiary text: "[exact text]"
• Micro text (smallest readable): "[exact text]"
• Text in parentheses: "[exact text]" [note: specifically list any parenthetical content]
• Text with strikethrough: "[exact text]"

## TEXT FORMATTING DETAILS
For each text element, note:
• Case format: ALL CAPS / Title Case / lowercase / MiXeD
• Alignment: left / center / right / justified
• Style markers: bold / italic / underlined / strikethrough
• Special characters present: ™ © ® $ % & ( ) - – — • ·
• Number formats: integers (47) / decimals (42.30) / percentages (25%)

## COLOR DOCUMENTATION
List all distinct colors observed:
• Background: [color descriptions, gradients]
• Products/objects: [color descriptions]
• Text colors: [list each unique text color]
• Accent colors: [buttons, badges, highlights]
• Total unique colors: [count]

## VISUAL HIERARCHY
List elements by visual prominence (largest to smallest):
1. [Element] - approximate '%' of frame
2. [Element] - approximate '%' of frame
3. [Element] - approximate '%' of frame
[Continue for all elements]

## GEOMETRIC OBSERVATIONS
Note without interpretation:
• Image orientation: portrait / landscape / square
• Symmetry: symmetrical / asymmetrical / partially symmetrical
• Element clustering: evenly distributed / grouped / scattered
• White space: approximate '%' of total image
• Overlapping elements: yes/no, which elements

OUTPUT FORMAT: Provide observations in the exact structure above. Use [N/A] for sections with nothing to observe.
"""

def encode_image(image_path):
    """Encode image to base64"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_image(client, image_path, prompt, max_tokens=1500):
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
    print("🤖 Generating Descriptions for ALL Images")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ No OPENAI_API_KEY found in .env file")
        return
    
    print("✅ OpenAI API key found")
    client = OpenAI(api_key=api_key)
    
    # Get current data
    pxt.init()
    
    # Get the table with existing descriptions
    try:
        ads = pxt.get_table('competitive_research.ads_with_descriptions')
        print("✅ Using ads_with_descriptions table")
    except:
        ads = pxt.get_table('competitive_research.ads')
        print("✅ Using ads table")
    
    data = ads.collect()
    df = pd.DataFrame(data)
    
    # Filter to only images without descriptions
    needs_description = df[
        (df['local_image_path'].notna()) & 
        (df['local_image_path'] != '') &
        ((df['image_description_freeform'] == '') | df['image_description_freeform'].isna())
    ]
    
    total_images = len(df[df['local_image_path'].notna() & (df['local_image_path'] != '')])
    already_done = total_images - len(needs_description)
    
    print(f"\n📊 Status:")
    print(f"  Total images: {total_images}")
    print(f"  Already have descriptions: {already_done}")
    print(f"  Need descriptions: {len(needs_description)}")
    
    if len(needs_description) == 0:
        print("\n✅ All images already have descriptions!")
        return
    
    # Estimate cost
    estimated_cost = len(needs_description) * 0.15  # ~$0.15 per image
    print(f"\n💰 Estimated cost: ${estimated_cost:.2f} (at ~$0.15 per image)")
    
    # Confirm
    response = input(f"\nGenerate descriptions for {len(needs_description)} images? (yes/no): ")
    if response.lower() != 'yes':
        print("Cancelled.")
        return
    
    # Process images
    print(f"\n🚀 Processing {len(needs_description)} images...")
    results = []
    
    for idx, (_, row) in enumerate(needs_description.iterrows(), 1):
        image_path = row['local_image_path']
        creative_id = row['creative_id']
        title = row['creative_title'][:50] + '...' if len(row['creative_title']) > 50 else row['creative_title']
        
        print(f"\n[{idx}/{len(needs_description)}] {title}")
        
        if not os.path.exists(image_path):
            print(f"    ⚠️  Image not found: {image_path}")
            continue
        
        # Generate freeform description
        print("    📝 Generating freeform description...")
        freeform = analyze_image(client, image_path, IMAGE_DESCRIPTION_PROMPT_FREEFORM, max_tokens=800)
        
        # Small delay to avoid rate limits
        time.sleep(0.5)
        
        # Generate forensic analysis
        print("    🔬 Generating forensic analysis...")
        forensic = analyze_image(client, image_path, FORENSIC_DESCRIPTION_PROMPT, max_tokens=2000)
        
        if freeform and forensic:
            results.append({
                'creative_id': creative_id,
                'creative_title': row['creative_title'],
                'image_description_freeform': freeform,
                'image_description_forensic': forensic
            })
            print(f"    ✅ Complete")
        else:
            print(f"    ⚠️  Partial or failed")
        
        # Save progress every 5 images
        if idx % 5 == 0:
            print(f"\n💾 Saving progress ({len(results)} descriptions)...")
            pd.DataFrame(results).to_csv('all_descriptions_progress.csv', index=False)
        
        # Small delay between images
        time.sleep(0.5)
    
    # Save final results
    print(f"\n💾 Saving final results...")
    results_df = pd.DataFrame(results)
    results_df.to_csv('all_descriptions_final.csv', index=False)
    
    print(f"\n✅ Generated {len(results)} descriptions!")
    print("📄 Results saved to: all_descriptions_final.csv")
    
    # Update database with ALL descriptions
    print("\n🔄 Updating database with all descriptions...")
    
    # Drop old table and create new one with all descriptions
    try:
        pxt.drop_table('competitive_research.ads_with_all_descriptions')
    except:
        pass
    
    # Create new complete table
    complete_table = pxt.create_table('competitive_research.ads_with_all_descriptions', {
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
    
    # Also include any existing descriptions from the first 5
    for _, row in df.iterrows():
        if row['creative_id'] not in desc_map and row.get('image_description_freeform'):
            if row['image_description_freeform'] and row['image_description_freeform'] != '':
                desc_map[row['creative_id']] = {
                    'creative_id': row['creative_id'],
                    'creative_title': row['creative_title'],
                    'image_description_freeform': row['image_description_freeform'],
                    'image_description_forensic': row.get('image_description_forensic', '')
                }
    
    # Build complete dataset
    complete_rows = []
    for _, row in df.iterrows():
        desc_data = desc_map.get(row['creative_id'], {})
        complete_row = {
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
        complete_rows.append(complete_row)
    
    # Insert all data
    complete_table.insert(complete_rows)
    print(f"✅ Created 'ads_with_all_descriptions' table with {len(complete_rows)} rows")
    
    # Count how many have descriptions
    with_desc = sum(1 for r in complete_rows if r['image_description_freeform'])
    print(f"📊 Total ads with descriptions: {with_desc}/{len(complete_rows)}")
    
    print("\n🎉 Complete! Refresh the UI to see all descriptions.")

if __name__ == "__main__":
    main()