#!/usr/bin/env python3
"""
Manual insertion of generated images into a Pixeltable table.
This approach bypasses the table creation issues by working with files directly.
"""

import os
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
import uuid
import json

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def catalog_images_directory(directory_path: str) -> List[Dict]:
    """Catalog all images in the directory and return metadata."""
    directory = Path(directory_path)
    if not directory.exists():
        raise ValueError(f"Directory does not exist: {directory_path}")
    
    # Supported image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp', '.tiff'}
    
    # Find all image files
    image_files = []
    for ext in image_extensions:
        image_files.extend(directory.glob(f"*{ext}"))
        image_files.extend(directory.glob(f"*{ext.upper()}"))
    
    logger.info(f"Found {len(image_files)} image files in {directory_path}")
    
    catalog = []
    for image_path in image_files:
        try:
            # Get file stats
            stat = image_path.stat()
            
            # Generate unique image ID
            image_id = str(uuid.uuid4())
            
            # Infer generation tool
            filename_lower = image_path.name.lower()
            if 'flux' in filename_lower:
                generation_tool = 'Flux'
            elif 'gpt-image' in filename_lower or 'dall' in filename_lower:
                generation_tool = 'DALL-E'
            elif 'midjourney' in filename_lower:
                generation_tool = 'Midjourney'
            elif 'stable' in filename_lower or 'sd' in filename_lower:
                generation_tool = 'Stable Diffusion'
            elif 'vib_' in filename_lower:
                generation_tool = 'Vibriance'
            else:
                generation_tool = 'Unknown'
            
            # Extract themes from filename
            themes = []
            if 'texture' in filename_lower:
                themes.append('texture')
            if 'pattern' in filename_lower:
                themes.append('pattern_interrupt')
            if 'handwritten' in filename_lower:
                themes.append('handwritten')
            if 'water' in filename_lower:
                themes.append('water_splash')
            if 'vib_' in filename_lower:
                themes.append('vibriance_style')
            
            # Create image record
            image_record = {
                'image_id': image_id,
                'filename': image_path.name,
                'file_path': str(image_path),
                'file_size_bytes': stat.st_size,
                'file_extension': image_path.suffix.lower(),
                'creation_date': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'collection_date': datetime.now().isoformat(),
                'generation_tool': generation_tool,
                'themes': themes,
                'status': 'active',
                'metadata': {
                    'import_timestamp': datetime.now().isoformat(),
                    'import_source': 'vibriance_share_directory',
                    'original_directory': str(directory),
                    'batch_name': f"vibriance_batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                }
            }
            
            catalog.append(image_record)
            logger.info(f"Cataloged image: {image_path.name}")
            
        except Exception as e:
            logger.error(f"Error cataloging {image_path.name}: {e}")
            continue
    
    logger.info(f"Successfully cataloged {len(catalog)} images")
    return catalog


def save_catalog_to_json(catalog: List[Dict], output_file: str):
    """Save the catalog to a JSON file."""
    with open(output_file, 'w') as f:
        json.dump(catalog, f, indent=2, default=str)
    logger.info(f"Saved catalog to {output_file}")


def analyze_catalog(catalog: List[Dict]) -> Dict:
    """Analyze the catalog and provide statistics."""
    stats = {
        'total_images': len(catalog),
        'generation_tools': {},
        'themes': {},
        'file_extensions': {},
        'file_sizes': {
            'total_bytes': 0,
            'average_bytes': 0,
            'min_bytes': float('inf'),
            'max_bytes': 0
        },
        'files_by_tool': {}
    }
    
    total_size = 0
    for record in catalog:
        # Generation tools
        tool = record['generation_tool']
        stats['generation_tools'][tool] = stats['generation_tools'].get(tool, 0) + 1
        
        # Themes
        for theme in record['themes']:
            stats['themes'][theme] = stats['themes'].get(theme, 0) + 1
        
        # File extensions
        ext = record['file_extension']
        stats['file_extensions'][ext] = stats['file_extensions'].get(ext, 0) + 1
        
        # File sizes
        size = record['file_size_bytes']
        total_size += size
        stats['file_sizes']['min_bytes'] = min(stats['file_sizes']['min_bytes'], size)
        stats['file_sizes']['max_bytes'] = max(stats['file_sizes']['max_bytes'], size)
        
        # Files by tool
        if tool not in stats['files_by_tool']:
            stats['files_by_tool'][tool] = []
        stats['files_by_tool'][tool].append(record['filename'])
    
    stats['file_sizes']['total_bytes'] = total_size
    stats['file_sizes']['average_bytes'] = total_size / len(catalog) if catalog else 0
    
    if stats['file_sizes']['min_bytes'] == float('inf'):
        stats['file_sizes']['min_bytes'] = 0
    
    return stats


def create_ai_analysis_script(catalog: List[Dict], output_file: str):
    """Create a script for AI analysis of the images."""
    script_content = f'''#!/usr/bin/env python3
"""
AI Analysis script for generated images.
This script can be run separately to add AI analysis to the cataloged images.
"""

import os
from pathlib import Path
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

Provide a detailed, insightful analysis.
"""

FORENSIC_PROMPT = """
Provide a forensic technical analysis of this generated image:
1. Generation artifacts or technical quality indicators
2. Detailed visual inventory (objects, text, people, colors)
3. Composition and spatial analysis
4. Technical specifications visible
5. Professional quality assessment

Be specific and factual in your observations.
"""

def analyze_image_with_gpt4o(image_path: str, prompt: str) -> str:
    """Analyze image using GPT-4o vision model."""
    try:
        with open(image_path, 'rb') as image_file:
            import base64
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {{
                    "role": "user",
                    "content": [
                        {{"type": "text", "text": prompt}},
                        {{"type": "image_url", "image_url": {{"url": f"data:image/jpeg;base64,{{image_data}}"}}}},
                    ],
                }}
            ],
            max_tokens=1000,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image: {{e}}"

# Catalog of images to analyze
images_to_analyze = {catalog}

if __name__ == "__main__":
    print("Starting AI analysis of generated images...")
    
    for i, record in enumerate(images_to_analyze):
        print(f"\\nAnalyzing {{i+1}}/{{len(images_to_analyze)}}: {{record['filename']}}")
        
        if not Path(record['file_path']).exists():
            print(f"  File not found: {{record['file_path']}}")
            continue
        
        # Freeform analysis
        freeform_analysis = analyze_image_with_gpt4o(record['file_path'], FREEFORM_PROMPT)
        record['ai_analysis'] = {{
            'freeform_description': freeform_analysis,
            'analysis_date': datetime.now().isoformat()
        }}
        
        # Forensic analysis  
        forensic_analysis = analyze_image_with_gpt4o(record['file_path'], FORENSIC_PROMPT)
        record['ai_analysis']['forensic_analysis'] = forensic_analysis
        
        print(f"  ✅ Analysis complete for {{record['filename']}}")
    
    # Save updated catalog with AI analysis
    import json
    with open('generated_images_with_ai_analysis.json', 'w') as f:
        json.dump(images_to_analyze, f, indent=2, default=str)
    
    print("\\n🎉 AI analysis complete! Results saved to generated_images_with_ai_analysis.json")
'''
    
    with open(output_file, 'w') as f:
        f.write(script_content)
    
    logger.info(f"Created AI analysis script: {output_file}")


def main():
    """Main function."""
    logger.info("Starting Generated Images Catalog Creation")
    
    try:
        # Catalog images
        images_dir = "/Users/aj/Desktop/vibriance/share"
        catalog = catalog_images_directory(images_dir)
        
        # Save catalog
        catalog_file = "generated_images_catalog.json"
        save_catalog_to_json(catalog, catalog_file)
        
        # Analyze catalog
        stats = analyze_catalog(catalog)
        logger.info("Catalog Statistics:")
        for key, value in stats.items():
            logger.info(f"  {key}: {value}")
        
        # Save stats
        stats_file = "generated_images_stats.json"
        save_catalog_to_json(stats, stats_file)
        
        # Create AI analysis script
        ai_script_file = "analyze_generated_images_ai.py"
        create_ai_analysis_script(catalog, ai_script_file)
        
        logger.info("✅ Generated Images Catalog completed successfully!")
        logger.info(f"📁 Catalog saved to: {catalog_file}")
        logger.info(f"📊 Statistics saved to: {stats_file}")
        logger.info(f"🤖 AI analysis script created: {ai_script_file}")
        logger.info(f"📈 Total images cataloged: {len(catalog)}")
        
        return catalog, stats
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        raise


if __name__ == "__main__":
    main()