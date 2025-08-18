#!/usr/bin/env python3
"""
Generate image descriptions using OpenAI and update Pixeltable
"""

import os
import pixeltable as pxt
from dotenv import load_dotenv
import pandas as pd
from openai import OpenAI
import base64

# Load environment variables
load_dotenv()

# Simple prompts for testing
FREEFORM_PROMPT = "Describe this advertisement image in detail. What do you see?"

FORENSIC_PROMPT = "List every element you can see in this image: text, colors, objects, people, layout."

def encode_image(image_path):
    """Encode image to base64"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def main():
    print("🚀 Generating Image Descriptions")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ No OPENAI_API_KEY found in .env")
        return
    
    print("✅ OpenAI API key found")
    client = OpenAI(api_key=api_key)
    
    # Get Pixeltable data
    pxt.init()
    ads = pxt.get_table('competitive_research.ads')
    data = ads.collect()
    df = pd.DataFrame(data)
    
    # Find one image to test
    test_row = df[df['local_image_path'].notna()].iloc[0]
    image_path = test_row['local_image_path']
    
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return
    
    print(f"\n🧪 Testing with: {test_row['creative_title'][:50]}...")
    print(f"   Image: {image_path}")
    
    # Test API
    try:
        base64_image = encode_image(image_path)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": "What do you see in this image?"},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                ]
            }],
            max_tokens=300
        )
        
        description = response.choices[0].message.content
        print(f"\n✅ API Test Successful!")
        print(f"Description: {description[:200]}...")
        
    except Exception as e:
        print(f"❌ API Error: {e}")
        return
    
    # Ask to continue
    print(f"\n💡 Ready to analyze {len(df[df['local_image_path'].notna()])} images")
    print("This will cost approximately $0.05-0.15 per image")
    
    response = input("\nAnalyze all images? (yes/no): ")
    if response.lower() != 'yes':
        print("Cancelled")
        return
    
    # Process all images
    results = []
    images_df = df[df['local_image_path'].notna()]
    
    for idx, row in images_df.iterrows():
        image_path = row['local_image_path']
        
        if not os.path.exists(image_path):
            continue
        
        print(f"\n[{idx+1}/{len(images_df)}] Processing {row['creative_title'][:40]}...")
        
        try:
            base64_image = encode_image(image_path)
            
            # Freeform description
            resp1 = client.chat.completions.create(
                model="gpt-4o",
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": FREEFORM_PROMPT},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }],
                max_tokens=500
            )
            
            # Forensic analysis  
            resp2 = client.chat.completions.create(
                model="gpt-4o",
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": FORENSIC_PROMPT},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]
                }],
                max_tokens=1000
            )
            
            results.append({
                'creative_id': row['creative_id'],
                'creative_title': row['creative_title'],
                'image_description_freeform': resp1.choices[0].message.content,
                'image_description_forensic': resp2.choices[0].message.content
            })
            
            print("  ✅ Done")
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
            continue
        
        # Save progress
        if len(results) % 5 == 0:
            pd.DataFrame(results).to_csv('descriptions_generated.csv', index=False)
            print(f"  💾 Saved {len(results)} descriptions")
    
    # Save final results
    results_df = pd.DataFrame(results)
    results_df.to_csv('descriptions_generated.csv', index=False)
    
    print(f"\n✅ Generated {len(results)} descriptions!")
    print("Results saved to: descriptions_generated.csv")
    print("\nTo view in UI, we'll need to reload the data with descriptions")

if __name__ == "__main__":
    main()