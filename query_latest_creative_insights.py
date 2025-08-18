#!/usr/bin/env python3
"""
Latest Creative Insights Query Script

Queries the most recent data from Pixeltable tables to understand:
1. Latest batch of generated images and their AI descriptions
2. Vision analysis and computed columns on recent images  
3. Creative strategies and themes that were used
4. Summary of recent creative directions with bright color focus

Focuses on retrieving actionable insights for next batch of creative generation.
"""

import os
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_json_catalog(file_path: str) -> Dict:
    """Load JSON catalog file if it exists."""
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
    except Exception as e:
        logger.warning(f"Could not load {file_path}: {e}")
    return {}

def analyze_recent_themes(catalog: List) -> Dict[str, Any]:
    """Analyze themes from the catalog data."""
    themes = {}
    generation_tools = {}
    color_patterns = {}
    
    # Handle list structure
    images = catalog if isinstance(catalog, list) else catalog.get('images', [])
    
    for image_data in images:
        # Track themes from themes list
        image_themes = image_data.get('themes', [])
        for theme in image_themes:
            themes[theme] = themes.get(theme, 0) + 1
        
        # If no themes, mark as unknown
        if not image_themes:
            themes['unknown'] = themes.get('unknown', 0) + 1
        
        # Track generation tools
        tool = image_data.get('generation_tool', 'unknown')
        generation_tools[tool] = generation_tools.get(tool, 0) + 1
        
        # Analyze filename for color/style indicators
        filename = image_data.get('filename', '').lower()
        
        # Look for bright color indicators
        bright_colors = ['bright', 'vibrant', 'neon', 'electric', 'luminous', 'glowing']
        color_keywords = ['blue', 'green', 'yellow', 'pink', 'purple', 'orange', 'red']
        
        for color in bright_colors + color_keywords:
            if color in filename:
                color_patterns[color] = color_patterns.get(color, 0) + 1
    
    return {
        'themes': dict(sorted(themes.items(), key=lambda x: x[1], reverse=True)),
        'generation_tools': dict(sorted(generation_tools.items(), key=lambda x: x[1], reverse=True)),
        'color_patterns': dict(sorted(color_patterns.items(), key=lambda x: x[1], reverse=True)),
        'total_images': len(images)
    }

def analyze_ai_descriptions(ai_catalog: List) -> Dict[str, Any]:
    """Analyze AI-generated descriptions for creative insights."""
    creativity_scores = []
    style_categories = {}
    dominant_colors = {}
    commercial_themes = []
    
    # Handle list structure  
    analyses = ai_catalog if isinstance(ai_catalog, list) else ai_catalog.get('analyses', [])
    
    for image_data in analyses:
        ai_analysis = image_data.get('ai_analysis', {})
        freeform = ai_analysis.get('freeform_description', '')
        forensic = ai_analysis.get('forensic_analysis', '')
        
        # Extract style information
        style_keywords = ['photorealistic', 'illustration', 'artistic', 'minimalist', 
                         'textured', 'abstract', 'cinematic', 'professional', 'hyper-realistic']
        
        for style in style_keywords:
            if style.lower() in freeform.lower() or style.lower() in forensic.lower():
                style_categories[style] = style_categories.get(style, 0) + 1
        
        # Extract color mentions
        color_words = ['blue', 'green', 'yellow', 'pink', 'purple', 'orange', 'red', 
                      'bright', 'vibrant', 'warm', 'cool', 'pastel', 'bold', 'white', 'beige']
        
        for color in color_words:
            if color.lower() in freeform.lower():
                dominant_colors[color] = dominant_colors.get(color, 0) + 1
        
        # Extract commercial themes
        commercial_keywords = ['skincare', 'beauty', 'wellness', 'luxury', 'cosmetic',
                             'refreshing', 'clean', 'natural', 'premium', 'elegant', 'spa']
        
        for theme in commercial_keywords:
            if theme.lower() in freeform.lower():
                commercial_themes.append(theme)
    
    return {
        'style_categories': dict(sorted(style_categories.items(), key=lambda x: x[1], reverse=True)),
        'color_mentions': dict(sorted(dominant_colors.items(), key=lambda x: x[1], reverse=True)),
        'commercial_themes': list(set(commercial_themes)),
        'total_analyzed': len([img for img in analyses if img.get('ai_analysis')])
    }

def query_pixeltable_if_available() -> Dict[str, Any]:
    """Try to query Pixeltable directly if available."""
    try:
        import pixeltable as pxt
        
        # Initialize Pixeltable
        pxt.init()
        
        pixeltable_data = {
            'available': True,
            'competitive_ads': {},
            'generated_images': {}
        }
        
        # Check competitive research data
        try:
            if 'competitive_research' in pxt.list_dirs():
                tables = pxt.list_tables('competitive_research')
                
                if 'ads' in tables:
                    ads_table = pxt.get_table('competitive_research.ads')
                    total_ads = ads_table.count()
                    
                    # Get recent ads (last 30 days)
                    recent_cutoff = datetime.now() - timedelta(days=30)
                    
                    # Get sample of recent ads with descriptions if available
                    sample_ads = list(ads_table.order_by(ads_table.collection_date, asc=False).limit(10))
                    
                    pixeltable_data['competitive_ads'] = {
                        'total_count': total_ads,
                        'recent_sample': len(sample_ads),
                        'columns': [col.name for col in ads_table.list_columns()],
                        'has_descriptions': 'image_description' in [col.name for col in ads_table.list_columns()],
                        'has_forensic': 'forensic_analysis' in [col.name for col in ads_table.list_columns()]
                    }
                
                if 'generated_images' in tables:
                    gen_table = pxt.get_table('competitive_research.generated_images')
                    total_generated = gen_table.count()
                    
                    # Get recent generated images
                    sample_generated = list(gen_table.order_by(gen_table.collection_date, asc=False).limit(10))
                    
                    pixeltable_data['generated_images'] = {
                        'total_count': total_generated,
                        'recent_sample': len(sample_generated),
                        'columns': [col.name for col in gen_table.list_columns()],
                        'has_descriptions': 'freeform_description' in [col.name for col in gen_table.list_columns()],
                        'has_forensic': 'forensic_analysis' in [col.name for col in gen_table.list_columns()]
                    }
        
        except Exception as e:
            logger.warning(f"Error querying Pixeltable tables: {e}")
        
        return pixeltable_data
        
    except ImportError:
        return {'available': False, 'reason': 'Pixeltable not installed'}
    except Exception as e:
        return {'available': False, 'reason': str(e)}

def get_bright_color_recommendations() -> List[str]:
    """Generate recommendations for bright color directions."""
    return [
        "Electric Blues & Turquoise: High-energy, tech-forward aesthetic with vibrant blue gradients",
        "Neon Greens & Lime: Fresh, organic, and energetic - perfect for wellness and natural products", 
        "Vibrant Coral & Orange: Warm, inviting, and optimistic - great for lifestyle and beauty",
        "Hot Pink & Magenta: Bold, confident, and attention-grabbing - ideal for fashion and luxury",
        "Bright Yellow & Gold: Energetic, premium, and memorable - effective for premium positioning",
        "Electric Purple & Violet: Creative, mysterious, and sophisticated - perfect for innovative products",
        "Luminous White & Silver: Clean, premium, and versatile - excellent for minimalist approaches"
    ]

def generate_creative_strategy_recommendations(analysis_results: Dict) -> List[str]:
    """Generate strategic recommendations based on analysis."""
    recommendations = []
    
    # Based on themes
    top_themes = list(analysis_results.get('themes', {}).keys())[:3]
    if 'handwritten' in top_themes:
        recommendations.append("Expand handwritten/personal messaging approach - test with bright color backgrounds")
    if 'texture' in top_themes:
        recommendations.append("Develop more tactile interaction concepts with vibrant color palettes")
    if 'water_splash' in top_themes:
        recommendations.append("Create water/liquid interaction series with electric blue and cyan tones")
    
    # Based on tools
    top_tools = list(analysis_results.get('generation_tools', {}).keys())[:2]
    if 'Flux' in top_tools:
        recommendations.append("Leverage Flux's photorealistic capabilities for bright color product shots")
    if 'DALL-E' in top_tools:
        recommendations.append("Use DALL-E for clean, minimalist bright color compositions")
    
    # Bright color specific
    recommendations.extend([
        "Test neon accent colors on white/minimal backgrounds for maximum impact",
        "Explore gradient combinations: bright to white fades for elegant appeal",
        "Create pattern interrupt designs using unexpected bright color combinations",
        "Develop product interaction shots with vibrant environmental lighting"
    ])
    
    return recommendations

def main():
    """Main function to query and analyze latest creative insights."""
    
    print("🎨 LATEST CREATIVE INSIGHTS QUERY")
    print("=" * 60)
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 1. Load local JSON catalogs
    print("📁 LOADING LOCAL DATA CATALOGS...")
    
    catalog_files = {
        'generated_images': 'generated_images_catalog.json',
        'ai_analysis': 'generated_images_ai_demo.json',
        'stats': 'generated_images_stats.json'
    }
    
    catalogs = {}
    for name, filename in catalog_files.items():
        catalogs[name] = load_json_catalog(filename)
        status = "✅ Found" if catalogs[name] else "❌ Missing"
        print(f"  {status} {filename}")
    
    # 2. Query Pixeltable if available
    print("\n🗄️  QUERYING PIXELTABLE DATABASE...")
    pixeltable_data = query_pixeltable_if_available()
    
    if pixeltable_data['available']:
        print("  ✅ Pixeltable connection successful")
        print(f"  📊 Competitive ads: {pixeltable_data.get('competitive_ads', {}).get('total_count', 0)}")
        print(f"  🎨 Generated images: {pixeltable_data.get('generated_images', {}).get('total_count', 0)}")
    else:
        print(f"  ❌ Pixeltable unavailable: {pixeltable_data.get('reason', 'Unknown')}")
    
    # 3. Analyze recent themes and patterns
    print("\n🔍 ANALYZING RECENT CREATIVE THEMES...")
    
    if catalogs['generated_images']:
        theme_analysis = analyze_recent_themes(catalogs['generated_images'])
        
        print(f"  📈 Total Generated Images: {theme_analysis['total_images']}")
        print("  🎯 Top Themes:")
        for theme, count in list(theme_analysis['themes'].items())[:5]:
            print(f"    - {theme}: {count} images")
        
        print("  🛠️  Generation Tools:")
        for tool, count in theme_analysis['generation_tools'].items():
            percentage = (count / theme_analysis['total_images']) * 100
            print(f"    - {tool}: {count} images ({percentage:.1f}%)")
        
        if theme_analysis['color_patterns']:
            print("  🌈 Color Pattern Indicators:")
            for color, count in list(theme_analysis['color_patterns'].items())[:5]:
                print(f"    - {color}: {count} mentions")
    
    # 4. Analyze AI descriptions for insights
    print("\n🧠 AI ANALYSIS INSIGHTS...")
    
    if catalogs['ai_analysis']:
        ai_analysis = analyze_ai_descriptions(catalogs['ai_analysis'])
        
        print(f"  📊 Images with AI Analysis: {ai_analysis['total_analyzed']}")
        
        if ai_analysis['style_categories']:
            print("  🎨 Identified Styles:")
            for style, count in list(ai_analysis['style_categories'].items())[:5]:
                print(f"    - {style}: {count} mentions")
        
        if ai_analysis['color_mentions']:
            print("  🌈 Color Analysis from Descriptions:")
            for color, count in list(ai_analysis['color_mentions'].items())[:8]:
                print(f"    - {color}: {count} mentions")
        
        if ai_analysis['commercial_themes']:
            print("  💼 Commercial Applications Identified:")
            for theme in ai_analysis['commercial_themes'][:8]:
                print(f"    - {theme}")
    
    # 5. Latest batch insights
    print("\n📅 LATEST BATCH ANALYSIS...")
    
    # Check for most recent images based on timestamps
    if catalogs['generated_images']:
        images = catalogs['generated_images'] if isinstance(catalogs['generated_images'], list) else catalogs['generated_images'].get('images', [])
        if images:
            # Sort by creation date
            sorted_images = sorted(
                images, 
                key=lambda x: x.get('creation_date', ''), 
                reverse=True
            )
            
            print(f"  🕒 Most Recent Image: {sorted_images[0].get('filename', 'Unknown')}")
            print(f"  📁 Latest Batch: {sorted_images[0].get('metadata', {}).get('batch_name', 'Unknown')}")
            
            # Recent images (last 5)
            print("  📸 Latest 5 Images:")
            for i, img_data in enumerate(sorted_images[:5], 1):
                filename = img_data.get('filename', 'Unknown')[:50]
                themes = img_data.get('themes', [])
                theme_str = ', '.join(themes) if themes else 'Unknown'
                print(f"    {i}. {filename} ({theme_str})")
    
    # 6. Bright color focus recommendations
    print("\n🌈 BRIGHT COLOR STRATEGY RECOMMENDATIONS...")
    
    bright_color_recs = get_bright_color_recommendations()
    for i, rec in enumerate(bright_color_recs, 1):
        print(f"  {i}. {rec}")
    
    # 7. Strategic recommendations
    print("\n🎯 NEXT BATCH CREATIVE STRATEGY...")
    
    strategy_recs = generate_creative_strategy_recommendations(
        theme_analysis if catalogs['generated_images'] else {}
    )
    
    for i, rec in enumerate(strategy_recs, 1):
        print(f"  {i}. {rec}")
    
    # 8. Vision analysis summary
    print("\n👁️  COMPUTED COLUMNS & VISION ANALYSIS STATUS...")
    
    if pixeltable_data['available']:
        # Check Pixeltable computed columns
        comp_ads = pixeltable_data.get('competitive_ads', {})
        gen_imgs = pixeltable_data.get('generated_images', {})
        
        print("  📊 Competitive Ads Table:")
        print(f"    - Total rows: {comp_ads.get('total_count', 0)}")
        print(f"    - Has image descriptions: {comp_ads.get('has_descriptions', False)}")
        print(f"    - Has forensic analysis: {comp_ads.get('has_forensic', False)}")
        
        print("  🎨 Generated Images Table:")
        print(f"    - Total rows: {gen_imgs.get('total_count', 0)}")
        print(f"    - Has descriptions: {gen_imgs.get('has_descriptions', False)}")
        print(f"    - Has forensic analysis: {gen_imgs.get('has_forensic', False)}")
    else:
        print("  ℹ️  Using JSON catalog data for analysis")
        if catalogs['ai_analysis']:
            analyses = catalogs['ai_analysis'] if isinstance(catalogs['ai_analysis'], list) else catalogs['ai_analysis'].get('analyses', [])
            ai_analyzed_count = len([img for img in analyses if img.get('ai_analysis')])
            freeform_count = len([img for img in analyses if img.get('ai_analysis', {}).get('freeform_description')])
            forensic_count = len([img for img in analyses if img.get('ai_analysis', {}).get('forensic_analysis')])
            
            print(f"    - Images with AI analysis: {ai_analyzed_count}")
            print(f"    - Freeform descriptions available: {freeform_count}")
            print(f"    - Forensic analyses available: {forensic_count}")
    
    # 9. Next steps and action items
    print("\n✅ RECOMMENDED NEXT STEPS...")
    
    next_steps = [
        "Run full AI analysis on all 20 generated images using analyze_generated_images_ai.py",
        "Create new bright color batch: 10-15 images with electric blues, neon greens, vibrant corals",
        "Test handwritten messaging with bright color backgrounds (high-performing theme)",
        "Develop texture interaction concepts with luminous color lighting",
        "Create water splash variations with electric blue and cyan color schemes",
        "Generate pattern interrupt designs using unexpected bright color combinations",
        "Set up Pixeltable embedding indexes for semantic search across all images",
        "Build performance tracking system to identify which bright colors convert best"
    ]
    
    for i, step in enumerate(next_steps, 1):
        print(f"  {i}. {step}")
    
    print(f"\n🎨 Analysis completed at {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 60)
    
    # Save analysis results
    analysis_summary = {
        'timestamp': datetime.now().isoformat(),
        'data_sources': {
            'local_catalogs': {name: bool(catalog) for name, catalog in catalogs.items()},
            'pixeltable': pixeltable_data['available']
        },
        'theme_analysis': theme_analysis if catalogs['generated_images'] else {},
        'ai_insights': ai_analysis if catalogs['ai_analysis'] else {},
        'bright_color_recommendations': bright_color_recs,
        'strategy_recommendations': strategy_recs,
        'next_steps': next_steps
    }
    
    # Save to file
    with open('latest_creative_insights_analysis.json', 'w') as f:
        json.dump(analysis_summary, f, indent=2)
    
    print(f"\n💾 Analysis saved to: latest_creative_insights_analysis.json")
    
    return analysis_summary

if __name__ == "__main__":
    main()