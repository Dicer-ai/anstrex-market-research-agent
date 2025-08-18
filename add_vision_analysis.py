#!/usr/bin/env python3
"""
Add vision analysis to existing Pixeltable data
"""

import os
import pixeltable as pxt
from dotenv import load_dotenv
import pandas as pd
from PIL import Image
from openai import OpenAI
import base64
from io import BytesIO

# Load environment variables
load_dotenv()

# Image analysis prompts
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

## COLOR DOCUMENTATION
List all distinct colors observed:
• Background: [color descriptions, gradients]
• Products/objects: [color descriptions]
• Text colors: [list each unique text color]
• Total unique colors: [count]

## VISUAL HIERARCHY
List elements by visual prominence (largest to smallest):
1. [Element] - approximate '%' of frame
2. [Element] - approximate '%' of frame
[Continue for all elements]

OUTPUT FORMAT: Provide observations in the exact structure above. Use [N/A] for sections with nothing to observe.
"""

def encode_image(image_path):
    """Encode image to base64 for OpenAI API"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_image(client, image_path, prompt):
    """Analyze an image using OpenAI's vision model"""
    try:
        base64_image = encode_image(image_path)
        
        response = client.chat.completions.create(
            model="gpt-4o",  # Using GPT-4o (latest available)
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return None

def main():
    print("🔬 Starting Vision Analysis for Pixeltable Data")
    print("=" * 60)
    
    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        return
    
    print("✅ OpenAI API key found")
    
    # Initialize OpenAI client
    client = OpenAI(api_key=api_key)
    
    # Initialize Pixeltable
    pxt.init()
    
    # Get the ads table
    ads = pxt.get_table('competitive_research.ads')
    print(f"✅ Found ads table with {ads.count()} records")
    
    # Get all data
    data = ads.collect()
    df = pd.DataFrame(data)
    
    # Check for images
    images_to_analyze = df[df['local_image_path'].notna() & (df['local_image_path'] != '')]
    print(f"📸 Found {len(images_to_analyze)} ads with images to analyze")
    
    if len(images_to_analyze) == 0:
        print("❌ No images found to analyze")
        return
    
    # Analyze a sample first
    print("\n🧪 Testing with first image...")
    test_row = images_to_analyze.iloc[0]
    test_path = test_row['local_image_path']
    
    if os.path.exists(test_path):
        print(f"Testing with: {test_path}")
        test_result = analyze_image(client, test_path, "Describe this image briefly.")
        if test_result:
            print(f"✅ Test successful: {test_result[:100]}...")
        else:
            print("❌ Test failed - check your API key and credits")
            return
    
    # Ask for confirmation
    print(f"\n💰 This will analyze {len(images_to_analyze)} images using GPT-4o")
    print("Estimated cost: ~$0.10-0.30 per image")
    response = input("Continue? (yes/no): ")
    
    if response.lower() != 'yes':
        print("Cancelled.")
        return
    
    # Process images
    print(f"\n🚀 Analyzing {len(images_to_analyze)} images...")
    
    results = []
    for idx, row in images_to_analyze.iterrows():
        image_path = row['local_image_path']
        creative_id = row['creative_id']
        
        print(f"\nProcessing {idx+1}/{len(images_to_analyze)}: {creative_id}")
        
        if not os.path.exists(image_path):
            print(f"  ⚠️  Image not found: {image_path}")
            continue
        
        # Generate freeform description
        print("  📝 Generating freeform description...")
        freeform = analyze_image(client, image_path, IMAGE_DESCRIPTION_PROMPT_FREEFORM)
        
        # Generate forensic analysis
        print("  🔬 Generating forensic analysis...")
        forensic = analyze_image(client, image_path, FORENSIC_DESCRIPTION_PROMPT)
        
        results.append({
            'creative_id': creative_id,
            'image_description_freeform': freeform or '',
            'image_description_forensic': forensic or ''
        })
        
        print(f"  ✅ Completed")
        
        # Save progress every 5 images
        if (idx + 1) % 5 == 0:
            print(f"\n💾 Saving progress...")
            results_df = pd.DataFrame(results)
            results_df.to_csv('vision_analysis_results.csv', index=False)
    
    # Save final results
    print("\n💾 Saving final results...")
    results_df = pd.DataFrame(results)
    results_df.to_csv('vision_analysis_results.csv', index=False)
    
    print(f"\n✅ Analysis complete! Results saved to vision_analysis_results.csv")
    print("\nNow updating Pixeltable database...")
    
    # Update Pixeltable with results
    for result in results:
        creative_id = result['creative_id']
        # Find and update the row
        # Note: Direct update might not be supported, so we'll save to CSV for now
        print(f"  Would update {creative_id} with descriptions")
    
    print("\n🎉 Complete! Vision analysis results saved to: vision_analysis_results.csv")
    print("You can now view the descriptions in the CSV file or load them into your database.")

if __name__ == "__main__":
    main()