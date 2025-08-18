#!/usr/bin/env python3
"""
Demo Generated Images Analysis

Demonstrates AI analysis of a few selected generated images to show the functionality.
"""

import os
import json
from pathlib import Path
from datetime import datetime
from openai import OpenAI

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Image analysis prompts
FREEFORM_PROMPT = """
Analyze this generated image and provide a comprehensive description. Focus on:
1. Visual elements and composition
2. Style and aesthetic qualities  
3. Creative approach and concept
4. Colors, mood, and tone
5. Potential use cases or applications

Provide a detailed, insightful analysis in 2-3 paragraphs.
"""

FORENSIC_PROMPT = """
Provide a forensic technical analysis of this generated image:
1. Generation artifacts or technical quality indicators
2. Detailed visual inventory (objects, text, people, colors)
3. Composition and spatial analysis
4. Technical specifications visible
5. Professional quality assessment

Be specific and factual in your observations. Limit to 2-3 paragraphs.
"""

def encode_image_to_base64(image_path: str) -> str:
    """Encode image to base64 for OpenAI API."""
    import base64
    with open(image_path, 'rb') as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_image_with_gpt4o(image_path: str, prompt: str) -> str:
    """Analyze image using GPT-4o vision model."""
    try:
        image_data = encode_image_to_base64(image_path)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}},
                    ],
                }
            ],
            max_tokens=800,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image: {e}"

def main():
    """Demo analysis of selected generated images."""
    print("🎨 Generated Images AI Analysis Demo")
    print("=====================================\n")
    
    # Load the catalog
    with open('generated_images_catalog.json', 'r') as f:
        catalog = json.load(f)
    
    # Select a few interesting images for demo
    demo_images = []
    for record in catalog:
        filename = record['filename']
        # Select images with identifiable features
        if ('vib_' in filename or 'pattern' in filename or 
            'handwritten' in filename or 'water' in filename):
            demo_images.append(record)
        
        # Limit to 4 images for demo
        if len(demo_images) >= 4:
            break
    
    # If we don't have enough themed images, add some random ones
    if len(demo_images) < 4:
        for record in catalog[:4-len(demo_images)]:
            if record not in demo_images:
                demo_images.append(record)
    
    print(f"Analyzing {len(demo_images)} selected images for demonstration:\n")
    
    analyzed_images = []
    
    for i, record in enumerate(demo_images):
        print(f"🔍 Analyzing {i+1}/{len(demo_images)}: {record['filename']}")
        
        if not Path(record['file_path']).exists():
            print(f"  ❌ File not found: {record['file_path']}")
            continue
        
        # Create analysis record
        analysis_record = record.copy()
        
        # Freeform analysis
        print("  📝 Running freeform description analysis...")
        freeform_analysis = analyze_image_with_gpt4o(record['file_path'], FREEFORM_PROMPT)
        
        # Forensic analysis  
        print("  🔬 Running forensic technical analysis...")
        forensic_analysis = analyze_image_with_gpt4o(record['file_path'], FORENSIC_PROMPT)
        
        # Add AI analysis to record
        analysis_record['ai_analysis'] = {
            'freeform_description': freeform_analysis,
            'forensic_analysis': forensic_analysis,
            'analysis_date': datetime.now().isoformat(),
            'analysis_model': 'gpt-4o'
        }
        
        analyzed_images.append(analysis_record)
        print(f"  ✅ Analysis complete for {record['filename']}\n")
    
    # Save demo results
    demo_file = 'generated_images_ai_demo.json'
    with open(demo_file, 'w') as f:
        json.dump(analyzed_images, f, indent=2, default=str)
    
    print(f"🎉 Demo Analysis Complete!")
    print(f"📁 Results saved to: {demo_file}")
    print(f"📊 Images analyzed: {len(analyzed_images)}")
    
    # Print summary of results
    print("\n📋 Analysis Summary:")
    print("=" * 50)
    
    for record in analyzed_images:
        print(f"\n🖼️  {record['filename']}")
        print(f"   Generation Tool: {record['generation_tool']}")
        print(f"   Themes: {', '.join(record['themes']) if record['themes'] else 'None detected'}")
        print(f"   File Size: {record['file_size_bytes']:,} bytes")
        
        if 'ai_analysis' in record:
            freeform = record['ai_analysis']['freeform_description']
            # Show first 100 characters of analysis
            preview = freeform[:100] + "..." if len(freeform) > 100 else freeform
            print(f"   Description Preview: {preview}")
    
    print(f"\n✨ Full analyses available in {demo_file}")
    
    return analyzed_images

if __name__ == "__main__":
    main()