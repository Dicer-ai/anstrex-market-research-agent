#!/usr/bin/env python3
"""
Add computed columns to Pixeltable for image analysis
Using configurable model (default to gpt-4o, ready for gpt-5 when available)
"""

import os
import pixeltable as pxt
from pixeltable.functions import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Model configuration - UPDATE THIS when GPT-5 is released
VISION_MODEL = "gpt-4o"  # Change to "gpt-5" when available
# VISION_MODEL = "gpt-5"  # Uncomment when GPT-5 is released

print(f"🤖 Configuring computed columns with model: {VISION_MODEL}")
print("Note: GPT-5 is not yet available. Using GPT-4o (latest available vision model)")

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

OUTPUT FORMAT: Provide observations in the exact structure above. Use [N/A] for sections with nothing to observe. Do not add summaries, insights, or evaluative statements. Record only what is visibly present.
"""

def main():
    # Check for OpenAI API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ OPENAI_API_KEY not found in environment variables")
        print("Please set your OpenAI API key in .env file to enable vision analysis")
        return
    
    print("✅ OpenAI API key found")
    
    # Initialize Pixeltable
    pxt.init()
    
    # Get the ads table
    try:
        ads = pxt.get_table('competitive_research.ads')
        print(f"✅ Found ads table with {ads.count()} records")
    except Exception as e:
        print(f"❌ Error accessing ads table: {e}")
        return
    
    # Add image column if it doesn't exist
    if 'image' not in ads.column_names():
        print("📸 Adding image column...")
        ads.add_column('image', pxt.Image)
        print("✅ Image column added")
    
    # Add computed columns for image analysis
    print(f"\n🔄 Adding computed columns using {VISION_MODEL}...")
    
    try:
        # Add freeform description column
        if 'image_description_freeform' not in ads.column_names():
            print("Adding freeform description column...")
            ads.add_column(
                'image_description_freeform',
                openai.chat_completions(
                    messages=[{
                        'role': 'user',
                        'content': [
                            {'type': 'text', 'text': IMAGE_DESCRIPTION_PROMPT_FREEFORM},
                            {'type': 'image', 'image': ads.image}
                        ]
                    }],
                    model=VISION_MODEL,
                    max_tokens=500
                ).choices[0].message.content
            )
            print("✅ Freeform description column added")
        else:
            print("⚠️  Freeform description column already exists")
        
        # Add forensic analysis column
        if 'image_description_forensic' not in ads.column_names():
            print("Adding forensic analysis column...")
            ads.add_column(
                'image_description_forensic',
                openai.chat_completions(
                    messages=[{
                        'role': 'user',
                        'content': [
                            {'type': 'text', 'text': FORENSIC_DESCRIPTION_PROMPT},
                            {'type': 'image', 'image': ads.image}
                        ]
                    }],
                    model=VISION_MODEL,
                    max_tokens=2000
                ).choices[0].message.content
            )
            print("✅ Forensic analysis column added")
        else:
            print("⚠️  Forensic analysis column already exists")
        
        print(f"\n🎉 Successfully configured computed columns with {VISION_MODEL}!")
        print("\n📝 Note: When GPT-5 is released, update VISION_MODEL in this script")
        print("     and re-run to use the new model.")
        
    except Exception as e:
        print(f"❌ Error adding computed columns: {e}")
        print("\nPossible issues:")
        print("1. Invalid OpenAI API key")
        print("2. Model name not recognized (GPT-5 not yet available)")
        print("3. Insufficient API credits")
        
        if "gpt-5" in str(e).lower():
            print("\n⚠️  GPT-5 is not yet available. Please use 'gpt-4o' instead.")

if __name__ == "__main__":
    main()