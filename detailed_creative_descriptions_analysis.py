#!/usr/bin/env python3
"""
Detailed Creative Descriptions Analysis

Deep dive analysis of AI-generated descriptions from your latest creative content.
Extracts specific insights about visual elements, creative strategies, and commercial potential
to inform the next batch of bright color creative generation.
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any
import re

def load_ai_analysis_data() -> List[Dict]:
    """Load the AI analysis data."""
    try:
        with open('generated_images_ai_demo.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ AI analysis file not found. Run the AI analysis first.")
        return []

def extract_detailed_insights(ai_data: List[Dict]) -> Dict[str, Any]:
    """Extract detailed insights from AI descriptions."""
    
    insights = {
        'visual_elements': {},
        'style_attributes': {},
        'color_palettes': {},
        'commercial_applications': {},
        'creative_concepts': {},
        'technical_quality': {},
        'mood_and_tone': {},
        'specific_recommendations': []
    }
    
    for image_data in ai_data:
        if not image_data.get('ai_analysis'):
            continue
            
        filename = image_data.get('filename', '')
        ai_analysis = image_data['ai_analysis']
        freeform = ai_analysis.get('freeform_description', '')
        forensic = ai_analysis.get('forensic_analysis', '')
        
        # Extract visual elements
        visual_keywords = [
            'texture', 'liquid', 'water', 'splash', 'finger', 'hand', 'paper', 'note',
            'fabric', 'surface', 'material', 'skin', 'cream', 'puddle', 'gloss',
            'reflection', 'shadow', 'light', 'background'
        ]
        
        for keyword in visual_keywords:
            if keyword in freeform.lower() or keyword in forensic.lower():
                insights['visual_elements'][keyword] = insights['visual_elements'].get(keyword, [])
                insights['visual_elements'][keyword].append({
                    'filename': filename,
                    'context': extract_context(freeform + ' ' + forensic, keyword)
                })
        
        # Extract style attributes
        style_keywords = [
            'hyper-realistic', 'minimalistic', 'professional', 'intimate', 'personal',
            'clean', 'elegant', 'sophisticated', 'artistic', 'cinematic', 'warm',
            'inviting', 'serene', 'calming', 'mysterious', 'bold'
        ]
        
        for style in style_keywords:
            if style in freeform.lower() or style in forensic.lower():
                insights['style_attributes'][style] = insights['style_attributes'].get(style, [])
                insights['style_attributes'][style].append({
                    'filename': filename,
                    'context': extract_context(freeform + ' ' + forensic, style)
                })
        
        # Extract color information
        color_analysis = extract_color_insights(freeform + ' ' + forensic)
        if color_analysis:
            insights['color_palettes'][filename] = color_analysis
        
        # Extract commercial applications
        commercial_terms = [
            'skincare', 'beauty', 'cosmetic', 'wellness', 'spa', 'luxury',
            'premium', 'marketing', 'advertising', 'branding', 'campaign'
        ]
        
        for term in commercial_terms:
            if term in freeform.lower():
                insights['commercial_applications'][term] = insights['commercial_applications'].get(term, [])
                insights['commercial_applications'][term].append({
                    'filename': filename,
                    'context': extract_context(freeform, term)
                })
        
        # Extract creative concepts
        concept_keywords = [
            'tactile', 'sensory', 'interaction', 'touch', 'intimacy', 'mystery',
            'storytelling', 'narrative', 'concept', 'execution', 'approach'
        ]
        
        for concept in concept_keywords:
            if concept in freeform.lower() or concept in forensic.lower():
                insights['creative_concepts'][concept] = insights['creative_concepts'].get(concept, [])
                insights['creative_concepts'][concept].append({
                    'filename': filename,
                    'context': extract_context(freeform + ' ' + forensic, concept)
                })
        
        # Extract mood and tone
        mood_keywords = [
            'mysterious', 'intriguing', 'curious', 'warm', 'inviting', 'serene',
            'calming', 'refreshing', 'energetic', 'peaceful', 'elegant', 'sophisticated'
        ]
        
        for mood in mood_keywords:
            if mood in freeform.lower():
                insights['mood_and_tone'][mood] = insights['mood_and_tone'].get(mood, [])
                insights['mood_and_tone'][mood].append({
                    'filename': filename,
                    'context': extract_context(freeform, mood)
                })
    
    return insights

def extract_context(text: str, keyword: str, context_length: int = 100) -> str:
    """Extract context around a keyword."""
    text_lower = text.lower()
    keyword_lower = keyword.lower()
    
    index = text_lower.find(keyword_lower)
    if index == -1:
        return ""
    
    start = max(0, index - context_length)
    end = min(len(text), index + len(keyword) + context_length)
    
    context = text[start:end].strip()
    
    # Clean up context
    if start > 0:
        context = "..." + context
    if end < len(text):
        context = context + "..."
    
    return context

def extract_color_insights(text: str) -> Dict[str, Any]:
    """Extract detailed color insights from text."""
    
    color_insights = {
        'dominant_colors': [],
        'color_descriptions': [],
        'color_combinations': []
    }
    
    # Color extraction patterns
    color_patterns = [
        r'(warm|cool|bright|vibrant|muted|soft|bold|rich|deep|pale|dark|light)\s+([\w\s]*(?:blue|green|red|yellow|orange|purple|pink|brown|white|black|beige|cream|gold|silver)[\w\s]*)',
        r'(blue|green|red|yellow|orange|purple|pink|brown|white|black|beige|cream|gold|silver)\s+([\w\s]*(?:tone|shade|hue|tint|color)[\w\s]*)',
        r'color\s+palette\s+(?:is|features|includes)?\s*([\w\s,]+)',
        r'([\w\s]*(?:gradient|ombre|fade|transition)[\w\s]*)',
    ]
    
    for pattern in color_patterns:
        matches = re.finditer(pattern, text.lower())
        for match in matches:
            color_insights['color_descriptions'].append(match.group(0))
    
    # Extract specific colors mentioned
    colors = ['blue', 'green', 'red', 'yellow', 'orange', 'purple', 'pink', 
              'brown', 'white', 'black', 'beige', 'cream', 'gold', 'silver',
              'turquoise', 'coral', 'lime', 'magenta', 'cyan']
    
    for color in colors:
        if color in text.lower():
            color_insights['dominant_colors'].append(color)
    
    return color_insights

def generate_bright_color_creative_brief(insights: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a creative brief for bright color implementations."""
    
    brief = {
        'proven_concepts': [],
        'bright_color_applications': [],
        'technical_execution': [],
        'style_directions': [],
        'commercial_viability': []
    }
    
    # Based on successful tactile concepts
    if 'tactile' in insights.get('creative_concepts', {}):
        brief['proven_concepts'].append({
            'concept': 'Tactile Interaction with Bright Colors',
            'description': 'Finger touching colorful surfaces or products with vibrant lighting',
            'bright_color_application': 'Electric blue or neon green liquids/creams being touched',
            'reasoning': 'Proven tactile interaction concept can be enhanced with bright colors'
        })
    
    # Based on texture concepts
    if 'texture' in insights.get('visual_elements', {}):
        brief['proven_concepts'].append({
            'concept': 'Textural Surfaces with Vibrant Accents',
            'description': 'Material textures highlighted with bright color gradients',
            'bright_color_application': 'Luminous purple or hot pink accent lighting on textures',
            'reasoning': 'Texture focus is proven effective, can be elevated with bright colors'
        })
    
    # Based on water/liquid concepts
    if 'splash' in insights.get('visual_elements', {}) or 'water' in insights.get('visual_elements', {}):
        brief['proven_concepts'].append({
            'concept': 'Liquid Dynamics with Electric Colors',
            'description': 'Water splashes or liquid interactions with vibrant color schemes',
            'bright_color_application': 'Electric blue water, neon green splashes, coral-colored liquids',
            'reasoning': 'Water/splash concepts are validated, bright colors add energy'
        })
    
    # Based on handwritten concepts
    if 'handwritten' in str(insights).lower():
        brief['proven_concepts'].append({
            'concept': 'Personal Messaging with Bright Backgrounds',
            'description': 'Handwritten notes against vibrant color backgrounds',
            'bright_color_application': 'Bright yellow or electric blue backgrounds for handwritten text',
            'reasoning': 'Personal messaging is effective, bright backgrounds increase attention'
        })
    
    # Style directions based on analysis
    if 'professional' in insights.get('style_attributes', {}):
        brief['style_directions'].append({
            'style': 'Professional + Vibrant',
            'description': 'Maintain professional quality while introducing bright accent colors',
            'application': 'Bright colors used strategically for highlights, not overwhelming'
        })
    
    if 'minimalistic' in insights.get('style_attributes', {}):
        brief['style_directions'].append({
            'style': 'Minimal + Electric',
            'description': 'Clean minimalist compositions with one dominant bright color',
            'application': 'White/neutral base with single bright color for maximum impact'
        })
    
    # Commercial applications
    for app, examples in insights.get('commercial_applications', {}).items():
        if examples:
            brief['commercial_viability'].append({
                'application': app,
                'bright_color_opportunity': f"Add vibrant colors to {app} concepts",
                'examples_count': len(examples)
            })
    
    return brief

def main():
    """Main analysis function."""
    
    print("🔍 DETAILED CREATIVE DESCRIPTIONS ANALYSIS")
    print("=" * 60)
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Load AI analysis data
    ai_data = load_ai_analysis_data()
    
    if not ai_data:
        print("❌ No AI analysis data found. Please run AI analysis first.")
        return
    
    print(f"📊 Analyzing {len(ai_data)} images with AI descriptions...")
    print()
    
    # Extract detailed insights
    insights = extract_detailed_insights(ai_data)
    
    # 1. Visual Elements Analysis
    print("👁️  VISUAL ELEMENTS ANALYSIS")
    print("-" * 40)
    
    for element, occurrences in sorted(insights['visual_elements'].items(), 
                                     key=lambda x: len(x[1]), reverse=True):
        if occurrences:
            print(f"🔸 {element.upper()}: {len(occurrences)} mentions")
            # Show one example context
            example = occurrences[0]
            context = example['context'][:100] + "..." if len(example['context']) > 100 else example['context']
            print(f"   Example: {context}")
            print()
    
    # 2. Style Attributes
    print("🎨 STYLE ATTRIBUTES ANALYSIS")
    print("-" * 40)
    
    for style, occurrences in sorted(insights['style_attributes'].items(),
                                   key=lambda x: len(x[1]), reverse=True):
        if occurrences:
            print(f"🔸 {style.upper()}: {len(occurrences)} mentions")
            files = [occ['filename'][:30] + "..." for occ in occurrences]
            print(f"   Found in: {', '.join(files)}")
            print()
    
    # 3. Color Analysis
    print("🌈 COLOR PALETTE ANALYSIS")
    print("-" * 40)
    
    all_colors = []
    for filename, color_data in insights['color_palettes'].items():
        colors = color_data.get('dominant_colors', [])
        all_colors.extend(colors)
        
        if colors:
            print(f"🔸 {filename[:40]}...")
            print(f"   Colors: {', '.join(colors)}")
            if color_data.get('color_descriptions'):
                print(f"   Descriptions: {color_data['color_descriptions'][0][:60]}...")
            print()
    
    # Color frequency
    color_freq = {}
    for color in all_colors:
        color_freq[color] = color_freq.get(color, 0) + 1
    
    print("📈 Most Mentioned Colors:")
    for color, count in sorted(color_freq.items(), key=lambda x: x[1], reverse=True)[:8]:
        print(f"   - {color}: {count} mentions")
    print()
    
    # 4. Commercial Applications
    print("💼 COMMERCIAL APPLICATIONS")
    print("-" * 40)
    
    for app, occurrences in sorted(insights['commercial_applications'].items(),
                                 key=lambda x: len(x[1]), reverse=True):
        if occurrences:
            print(f"🔸 {app.upper()}: {len(occurrences)} mentions")
            for occ in occurrences[:2]:  # Show first 2 examples
                context = occ['context'][:80] + "..." if len(occ['context']) > 80 else occ['context']
                print(f"   - {context}")
            print()
    
    # 5. Creative Concepts
    print("💡 CREATIVE CONCEPTS ANALYSIS")
    print("-" * 40)
    
    for concept, occurrences in sorted(insights['creative_concepts'].items(),
                                     key=lambda x: len(x[1]), reverse=True):
        if occurrences:
            print(f"🔸 {concept.upper()}: {len(occurrences)} mentions")
            example = occurrences[0]
            context = example['context'][:100] + "..." if len(example['context']) > 100 else example['context']
            print(f"   Context: {context}")
            print()
    
    # 6. Mood and Tone
    print("🎭 MOOD & TONE ANALYSIS")
    print("-" * 40)
    
    for mood, occurrences in sorted(insights['mood_and_tone'].items(),
                                  key=lambda x: len(x[1]), reverse=True):
        if occurrences:
            print(f"🔸 {mood.upper()}: {len(occurrences)} mentions")
            files = [occ['filename'][:25] + "..." for occ in occurrences]
            print(f"   Images: {', '.join(files)}")
            print()
    
    # 7. Generate Bright Color Creative Brief
    print("🌈 BRIGHT COLOR CREATIVE BRIEF")
    print("=" * 60)
    
    creative_brief = generate_bright_color_creative_brief(insights)
    
    print("✨ PROVEN CONCEPTS FOR BRIGHT COLOR ADAPTATION:")
    for i, concept in enumerate(creative_brief['proven_concepts'], 1):
        print(f"\n{i}. {concept['concept']}")
        print(f"   Description: {concept['description']}")
        print(f"   🌈 Bright Color Application: {concept['bright_color_application']}")
        print(f"   💡 Reasoning: {concept['reasoning']}")
    
    print("\n🎨 RECOMMENDED STYLE DIRECTIONS:")
    for i, style in enumerate(creative_brief['style_directions'], 1):
        print(f"\n{i}. {style['style']}")
        print(f"   Description: {style['description']}")
        print(f"   Application: {style['application']}")
    
    print("\n💼 COMMERCIAL VIABILITY ASSESSMENT:")
    for app in creative_brief['commercial_viability']:
        print(f"   - {app['application']}: {app['bright_color_opportunity']} ({app['examples_count']} examples)")
    
    # 8. Specific Recommendations
    print("\n🎯 SPECIFIC BRIGHT COLOR RECOMMENDATIONS:")
    
    recommendations = [
        "🔥 HIGH PRIORITY: Create tactile interaction shots with electric blue or neon green products",
        "✨ PROVEN CONCEPT: Handwritten messaging on bright yellow or coral backgrounds",
        "💧 WATER SERIES: Electric blue water splashes with white/silver accents",
        "🌸 TEXTURE FOCUS: Material surfaces with hot pink or purple gradient lighting",
        "⚡ PATTERN INTERRUPT: Unexpected bright color combinations in minimal compositions",
        "🏆 PREMIUM POSITIONING: Luminous white base with single vibrant accent color",
        "🧘 WELLNESS ANGLE: Neon green elements in clean, spa-like environments",
        "💎 LUXURY APPEAL: Gold and electric purple combinations for premium feel"
    ]
    
    for rec in recommendations:
        print(f"   {rec}")
    
    # Save detailed analysis
    analysis_results = {
        'timestamp': datetime.now().isoformat(),
        'insights': insights,
        'creative_brief': creative_brief,
        'recommendations': recommendations,
        'summary': {
            'total_images_analyzed': len(ai_data),
            'visual_elements_identified': len(insights['visual_elements']),
            'style_attributes_found': len(insights['style_attributes']),
            'commercial_applications': len(insights['commercial_applications']),
            'creative_concepts': len(insights['creative_concepts'])
        }
    }
    
    with open('detailed_creative_analysis.json', 'w') as f:
        json.dump(analysis_results, f, indent=2)
    
    print(f"\n💾 Detailed analysis saved to: detailed_creative_analysis.json")
    print(f"🎨 Analysis completed at {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 60)

if __name__ == "__main__":
    main()