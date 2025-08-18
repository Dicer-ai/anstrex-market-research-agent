#!/usr/bin/env python3
"""
Interactive Pixeltable Explorer

Provides various query functions to explore your creative content and competitive research data.
Includes semantic search, filtering, and analysis capabilities for both generated images and competitive ads.
"""

import os
import sys
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def try_pixeltable_connection():
    """Attempt to connect to Pixeltable and return connection info."""
    try:
        import pixeltable as pxt
        pxt.init()
        
        dirs = pxt.list_dirs()
        connection_info = {
            'available': True,
            'directories': dirs,
            'competitive_research': 'competitive_research' in dirs
        }
        
        if 'competitive_research' in dirs:
            tables = pxt.list_tables('competitive_research')
            connection_info['tables'] = tables
            
            # Get table info
            for table_name in tables:
                try:
                    table = pxt.get_table(f'competitive_research.{table_name}')
                    connection_info[f'{table_name}_info'] = {
                        'count': table.count(),
                        'columns': [col.name for col in table.list_columns()],
                        'indexes': [idx.name for idx in table.list_indexes()]
                    }
                except Exception as e:
                    connection_info[f'{table_name}_error'] = str(e)
        
        return connection_info
        
    except ImportError:
        return {'available': False, 'reason': 'Pixeltable not installed'}
    except Exception as e:
        return {'available': False, 'reason': str(e)}

def query_latest_generated_images(limit: int = 10):
    """Query latest generated images from Pixeltable or JSON."""
    try:
        import pixeltable as pxt
        pxt.init()
        
        gen_table = pxt.get_table('competitive_research.generated_images')
        
        # Get latest images
        latest = list(
            gen_table.order_by(gen_table.collection_date, asc=False)
            .limit(limit)
        )
        
        results = []
        for row in latest:
            row_dict = dict(row)
            results.append({
                'source': 'pixeltable',
                'filename': row_dict.get('filename'),
                'collection_date': row_dict.get('collection_date'),
                'generation_tool': row_dict.get('generation_tool'),
                'themes': row_dict.get('tags', []),
                'freeform_description': row_dict.get('freeform_description'),
                'style_category': row_dict.get('style_category'),
                'dominant_colors': row_dict.get('dominant_colors'),
                'creative_score': row_dict.get('creative_score'),
                'brand_suitability': row_dict.get('brand_suitability')
            })
        
        return results
        
    except Exception as e:
        # Fallback to JSON data
        logger.warning(f"Pixeltable query failed: {e}, falling back to JSON")
        return query_latest_from_json(limit)

def query_latest_from_json(limit: int = 10):
    """Query latest from JSON files."""
    try:
        # Load generated images catalog
        with open('generated_images_catalog.json', 'r') as f:
            catalog = json.load(f)
        
        # Load AI analysis if available
        ai_data = {}
        try:
            with open('generated_images_ai_demo.json', 'r') as f:
                ai_list = json.load(f)
                for item in ai_list:
                    if item.get('ai_analysis'):
                        ai_data[item['filename']] = item['ai_analysis']
        except FileNotFoundError:
            pass
        
        # Sort by collection date and limit
        sorted_images = sorted(
            catalog, 
            key=lambda x: x.get('collection_date', ''), 
            reverse=True
        )[:limit]
        
        results = []
        for img in sorted_images:
            filename = img.get('filename')
            ai_analysis = ai_data.get(filename, {})
            
            results.append({
                'source': 'json',
                'filename': filename,
                'collection_date': img.get('collection_date'),
                'generation_tool': img.get('generation_tool'),
                'themes': img.get('themes', []),
                'freeform_description': ai_analysis.get('freeform_description'),
                'forensic_analysis': ai_analysis.get('forensic_analysis'),
                'file_size_bytes': img.get('file_size_bytes'),
                'creation_date': img.get('creation_date')
            })
        
        return results
        
    except Exception as e:
        logger.error(f"Error querying JSON data: {e}")
        return []

def search_by_theme(theme: str):
    """Search images by theme."""
    try:
        import pixeltable as pxt
        pxt.init()
        
        gen_table = pxt.get_table('competitive_research.generated_images')
        
        # Search in tags or other theme fields
        results = list(
            gen_table.where(gen_table.tags.contains(theme))
            .order_by(gen_table.collection_date, asc=False)
        )
        
        return [dict(row) for row in results]
        
    except Exception:
        # Fallback to JSON search
        return search_theme_json(theme)

def search_theme_json(theme: str):
    """Search themes in JSON data."""
    try:
        with open('generated_images_catalog.json', 'r') as f:
            catalog = json.load(f)
        
        results = []
        for img in catalog:
            themes = img.get('themes', [])
            if theme.lower() in [t.lower() for t in themes]:
                results.append(img)
        
        return results
        
    except Exception as e:
        logger.error(f"Error searching JSON themes: {e}")
        return []

def semantic_search_descriptions(query: str, limit: int = 10):
    """Semantic search on image descriptions."""
    try:
        import pixeltable as pxt
        pxt.init()
        
        gen_table = pxt.get_table('competitive_research.generated_images')
        
        # Check if embedding index exists
        indexes = [idx.name for idx in gen_table.list_indexes()]
        if 'freeform_embedding_idx' in indexes:
            results = list(
                gen_table.order_by(
                    gen_table.freeform_description.similarity(query),
                    asc=False
                ).limit(limit)
            )
            return [dict(row) for row in results]
        else:
            logger.warning("No embedding index found for semantic search")
            return text_search_descriptions(query, limit)
            
    except Exception:
        return text_search_descriptions(query, limit)

def text_search_descriptions(query: str, limit: int = 10):
    """Text-based search on descriptions."""
    try:
        with open('generated_images_ai_demo.json', 'r') as f:
            ai_data = json.load(f)
        
        results = []
        query_lower = query.lower()
        
        for img in ai_data:
            ai_analysis = img.get('ai_analysis', {})
            freeform = ai_analysis.get('freeform_description', '').lower()
            
            if query_lower in freeform:
                results.append(img)
                if len(results) >= limit:
                    break
        
        return results
        
    except Exception as e:
        logger.error(f"Error in text search: {e}")
        return []

def get_bright_color_candidates():
    """Find images that would work well with bright colors."""
    candidates = []
    
    # Search for images with neutral/minimal color schemes
    neutral_searches = [
        "white", "beige", "minimal", "clean", "simple", "neutral"
    ]
    
    for search_term in neutral_searches:
        results = text_search_descriptions(search_term, 5)
        for result in results:
            if result not in candidates:
                candidates.append(result)
    
    # Score candidates based on suitability for bright colors
    scored_candidates = []
    for candidate in candidates:
        score = 0
        ai_analysis = candidate.get('ai_analysis', {})
        description = ai_analysis.get('freeform_description', '').lower()
        
        # Positive factors for bright color compatibility
        if 'minimal' in description: score += 3
        if 'clean' in description: score += 2
        if 'professional' in description: score += 2
        if 'white' in description: score += 2
        if 'simple' in description: score += 2
        if 'neutral' in description: score += 1
        
        # Negative factors
        if 'complex' in description: score -= 1
        if 'busy' in description: score -= 2
        
        scored_candidates.append({
            'image': candidate,
            'bright_color_score': score,
            'reasoning': f"Score: {score} - suitable for bright color enhancement"
        })
    
    # Sort by score
    scored_candidates.sort(key=lambda x: x['bright_color_score'], reverse=True)
    
    return scored_candidates[:10]

def analyze_color_opportunities():
    """Analyze current color usage and opportunities."""
    try:
        with open('generated_images_ai_demo.json', 'r') as f:
            ai_data = json.load(f)
        
        color_analysis = {
            'current_colors': {},
            'color_contexts': {},
            'bright_color_opportunities': [],
            'style_color_mapping': {}
        }
        
        for img in ai_data:
            ai_analysis = img.get('ai_analysis', {})
            description = ai_analysis.get('freeform_description', '')
            filename = img.get('filename', '')
            
            # Extract colors mentioned
            colors = ['blue', 'green', 'red', 'yellow', 'orange', 'purple', 'pink',
                     'white', 'black', 'beige', 'cream', 'brown', 'gold', 'silver']
            
            for color in colors:
                if color in description.lower():
                    color_analysis['current_colors'][color] = color_analysis['current_colors'].get(color, 0) + 1
                    
                    if color not in color_analysis['color_contexts']:
                        color_analysis['color_contexts'][color] = []
                    
                    # Extract context around color mention
                    sentences = description.split('.')
                    for sentence in sentences:
                        if color in sentence.lower():
                            color_analysis['color_contexts'][color].append({
                                'filename': filename,
                                'context': sentence.strip()
                            })
                            break
            
            # Identify bright color opportunities
            if any(term in description.lower() for term in ['minimal', 'clean', 'simple', 'neutral']):
                color_analysis['bright_color_opportunities'].append({
                    'filename': filename,
                    'current_style': 'minimal/clean',
                    'suggested_bright_colors': ['electric blue', 'neon green', 'bright yellow'],
                    'reasoning': 'Clean, minimal style perfect for bright color accents'
                })
        
        return color_analysis
        
    except Exception as e:
        logger.error(f"Error analyzing colors: {e}")
        return {}

def interactive_menu():
    """Interactive menu for exploring data."""
    
    print("\n🎨 INTERACTIVE PIXELTABLE EXPLORER")
    print("=" * 50)
    
    # Check connection
    connection = try_pixeltable_connection()
    if connection['available']:
        print("✅ Pixeltable: Connected")
        if connection.get('competitive_research'):
            print(f"📊 Tables: {', '.join(connection.get('tables', []))}")
        else:
            print("⚠️  No competitive_research directory found")
    else:
        print(f"❌ Pixeltable: {connection['reason']}")
        print("📁 Using JSON fallback data")
    
    while True:
        print("\n" + "=" * 50)
        print("QUERY OPTIONS:")
        print("1. Latest generated images")
        print("2. Search by theme")
        print("3. Semantic search descriptions")
        print("4. Find bright color candidates")
        print("5. Analyze color opportunities")
        print("6. Show database stats")
        print("7. Export specific query to JSON")
        print("0. Exit")
        
        choice = input("\nEnter your choice (0-7): ").strip()
        
        if choice == '0':
            print("👋 Goodbye!")
            break
            
        elif choice == '1':
            limit = input("How many latest images? (default 10): ").strip()
            limit = int(limit) if limit.isdigit() else 10
            
            results = query_latest_generated_images(limit)
            print(f"\n📸 LATEST {len(results)} GENERATED IMAGES:")
            print("-" * 40)
            
            for i, img in enumerate(results, 1):
                print(f"{i}. {img['filename'][:50]}...")
                print(f"   Tool: {img['generation_tool']} | Themes: {img['themes']}")
                if img.get('freeform_description'):
                    desc = img['freeform_description'][:100] + "..."
                    print(f"   Description: {desc}")
                print()
        
        elif choice == '2':
            theme = input("Enter theme to search: ").strip()
            results = search_by_theme(theme)
            
            print(f"\n🎯 IMAGES WITH THEME '{theme}': {len(results)}")
            print("-" * 40)
            
            for i, img in enumerate(results[:10], 1):
                filename = img.get('filename', 'Unknown')
                themes = img.get('themes', [])
                print(f"{i}. {filename[:50]}...")
                print(f"   Themes: {themes}")
                print()
        
        elif choice == '3':
            query = input("Enter search query: ").strip()
            results = semantic_search_descriptions(query, 5)
            
            print(f"\n🔍 SEMANTIC SEARCH RESULTS FOR '{query}':")
            print("-" * 40)
            
            for i, img in enumerate(results, 1):
                filename = img.get('filename', 'Unknown')
                ai_analysis = img.get('ai_analysis', {})
                desc = ai_analysis.get('freeform_description', 'No description')
                
                print(f"{i}. {filename[:50]}...")
                print(f"   Match: {desc[:100]}...")
                print()
        
        elif choice == '4':
            candidates = get_bright_color_candidates()
            
            print(f"\n🌈 BRIGHT COLOR CANDIDATES: {len(candidates)}")
            print("-" * 40)
            
            for i, candidate in enumerate(candidates[:5], 1):
                img = candidate['image']
                score = candidate['bright_color_score']
                filename = img.get('filename', 'Unknown')
                
                print(f"{i}. {filename[:50]}...")
                print(f"   Bright Color Score: {score}/10")
                print(f"   Reasoning: {candidate['reasoning']}")
                print()
        
        elif choice == '5':
            analysis = analyze_color_opportunities()
            
            print("\n🎨 COLOR OPPORTUNITY ANALYSIS:")
            print("-" * 40)
            
            print("Current Color Usage:")
            for color, count in sorted(analysis.get('current_colors', {}).items(), 
                                     key=lambda x: x[1], reverse=True)[:8]:
                print(f"   {color}: {count} mentions")
            
            print(f"\nBright Color Opportunities: {len(analysis.get('bright_color_opportunities', []))}")
            for opp in analysis.get('bright_color_opportunities', [])[:3]:
                print(f"   - {opp['filename'][:40]}...")
                print(f"     Suggested: {', '.join(opp['suggested_bright_colors'])}")
                print(f"     Reason: {opp['reasoning']}")
                print()
        
        elif choice == '6':
            print("\n📊 DATABASE STATISTICS:")
            print("-" * 40)
            
            if connection['available'] and connection.get('competitive_research'):
                for table_name in connection.get('tables', []):
                    info = connection.get(f'{table_name}_info', {})
                    print(f"{table_name.upper()}:")
                    print(f"   Rows: {info.get('count', 0)}")
                    print(f"   Columns: {len(info.get('columns', []))}")
                    print(f"   Indexes: {len(info.get('indexes', []))}")
                    print()
            else:
                # JSON stats
                try:
                    with open('generated_images_catalog.json', 'r') as f:
                        catalog = json.load(f)
                    print(f"Generated Images (JSON): {len(catalog)} images")
                    
                    with open('generated_images_ai_demo.json', 'r') as f:
                        ai_data = json.load(f)
                    print(f"AI Analysis Data: {len(ai_data)} analyzed images")
                    
                except FileNotFoundError:
                    print("No JSON data files found")
        
        elif choice == '7':
            print("\nExport options:")
            print("1. Latest images")
            print("2. Bright color candidates")
            print("3. Color analysis")
            
            export_choice = input("What to export (1-3): ").strip()
            filename = input("Output filename (without .json): ").strip()
            
            if export_choice == '1':
                data = query_latest_generated_images(20)
                with open(f"{filename}.json", 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"✅ Exported to {filename}.json")
            
            elif export_choice == '2':
                data = get_bright_color_candidates()
                with open(f"{filename}.json", 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"✅ Exported to {filename}.json")
            
            elif export_choice == '3':
                data = analyze_color_opportunities()
                with open(f"{filename}.json", 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"✅ Exported to {filename}.json")
        
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        interactive_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        logger.error(f"Application error: {e}")