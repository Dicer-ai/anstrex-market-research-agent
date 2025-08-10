#!/usr/bin/env python3
"""
Enhanced Demo with Image Collection and Keyword Organization
This creates a comprehensive demonstration with realistic image downloads
organized by keyword performance for Super C Serum competitive research.
"""

import os
import sys
import json
import requests
import hashlib
from datetime import datetime
from urllib.parse import urlparse
from PIL import Image, ImageDraw, ImageFont
import io

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def create_mock_ad_image(title, creative_id, ad_strength, gravity, dimensions=(400, 300)):
    """Create realistic mock ad images with overlaid metrics"""
    
    # Create image with gradient background
    img = Image.new('RGB', dimensions, color='white')
    draw = ImageDraw.Draw(img)
    
    # Create gradient background (skincare brand colors)
    for y in range(dimensions[1]):
        ratio = y / dimensions[1]
        r = int(255 - (ratio * 100))  # Light pink to darker
        g = int(240 - (ratio * 80))   # Light to medium
        b = int(250 - (ratio * 50))   # Very light pink
        color = (r, g, b)
        draw.line([(0, y), (dimensions[0], y)], fill=color)
    
    # Try to load a system font, fallback to default
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
        font_medium = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
    except:
        try:
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/arial.ttf", 24)
            font_medium = ImageFont.truetype("/usr/share/fonts/truetype/arial.ttf", 18)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/arial.ttf", 14)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
    
    # Add title text (wrapped)
    title_lines = []
    words = title.split()
    current_line = ""
    for word in words:
        test_line = f"{current_line} {word}".strip()
        if len(test_line) <= 35:  # Approximate character limit
            current_line = test_line
        else:
            if current_line:
                title_lines.append(current_line)
            current_line = word
    if current_line:
        title_lines.append(current_line)
    
    # Draw title
    y_offset = 20
    for i, line in enumerate(title_lines[:3]):  # Max 3 lines
        draw.text((20, y_offset + i * 30), line, fill='black', font=font_medium)
    
    # Add metrics box
    metrics_y = dimensions[1] - 80
    draw.rectangle([(20, metrics_y), (dimensions[0] - 20, dimensions[1] - 20)], 
                   fill=(0, 0, 0), outline='white', width=2)
    
    # Add strength and gravity metrics
    draw.text((30, metrics_y + 10), f"Strength: {ad_strength}", fill='white', font=font_small)
    draw.text((30, metrics_y + 30), f"Gravity: {gravity}", fill='white', font=font_small)
    draw.text((30, metrics_y + 50), f"ID: {creative_id}", fill='white', font=font_small)
    
    # Add mock product image placeholder
    draw.rectangle([(dimensions[0] - 120, 30), (dimensions[0] - 30, 120)], 
                   fill='white', outline='gray', width=2)
    draw.text((dimensions[0] - 105, 70), "SERUM", fill='gray', font=font_small)
    
    return img

def download_and_create_images(ads_data, output_dir):
    """Create and organize mock images for competitive ads"""
    
    images_info = {}
    
    for ad in ads_data:
        creative_id = ad.get('creative_id')
        title = ad.get('creative_title', 'Unknown Ad')
        strength = ad.get('ad_strength', 0)
        gravity = ad.get('gravity', 0)
        
        # Create mock image
        img = create_mock_ad_image(title, creative_id, strength, gravity)
        
        # Generate filename
        safe_title = "".join(c for c in title[:30] if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_title = safe_title.replace(' ', '_').lower()
        filename = f"creative_{creative_id}_{safe_title}.png"
        filepath = os.path.join(output_dir, filename)
        
        # Save image
        img.save(filepath, 'PNG', optimize=True)
        
        # Store info
        images_info[str(creative_id)] = {
            'filename': filename,
            'filepath': filepath,
            'title': title,
            'ad_strength': strength,
            'gravity': gravity,
            'dimensions': img.size,
            'file_size': os.path.getsize(filepath)
        }
        
        print(f"📸 Created: {filename}")
    
    return images_info

def create_enhanced_research_data():
    """Create enhanced mock data with more detailed competitive intelligence"""
    
    # Enhanced keyword list organized by performance potential
    keywords_by_performance = {
        "high_competition": [
            "vitamin c serum",
            "anti aging serum", 
            "wrinkle cream",
            "age spots treatment"
        ],
        "medium_competition": [
            "skincare routine",
            "facial serum", 
            "anti wrinkle cream",
            "skin brightening serum"
        ],
        "low_competition": [
            "collagen booster",
            "mature skin care",
            "dark spot corrector",
            "vitamin c skincare",
            "anti aging skincare", 
            "wrinkle treatment"
        ]
    }
    
    # Enhanced competitive ads with more detailed metadata
    strength_focused_ads = [
        {
            "creative_id": 3520451429,
            "creative_title": "This Vitamin C Serum is Flying Off The Shelves in the US",
            "ad_strength": 9,
            "gravity": 7,
            "geo": ["US"],
            "landing_page_domain": "skincare-solutions.com",
            "landing_page_url": "https://skincare-solutions.com/vitamin-c-serum",
            "ad_networks": ["Taboola"],
            "devices": ["Desktop", "Mobile"],
            "category": "Health",
            "languages": ["EN"],
            "first_seen": "2024-01-15T10:30:00Z",
            "last_seen": "2024-08-05T16:45:00Z",
            "original_image_url": "https://example.com/ad1.jpg",
            "affiliate_networks": ["ClickBank"],
            "tracking_platforms": ["Voluum"],
            "primary_keywords": ["vitamin c serum", "skincare routine"],
            "estimated_spend": "$50,000+/month",
            "headline_type": "urgency_scarcity"
        },
        {
            "creative_id": 3520451430,
            "creative_title": "Dermatologists Hate This $19 Anti-Aging Serum",
            "ad_strength": 8,
            "gravity": 6,
            "geo": ["US"],
            "landing_page_domain": "youthful-skin.net",
            "landing_page_url": "https://youthful-skin.net/anti-aging-serum",
            "ad_networks": ["Outbrain"],
            "devices": ["Mobile"],
            "category": "Beauty",
            "languages": ["EN"],
            "first_seen": "2024-02-01T08:15:00Z",
            "last_seen": "2024-08-04T12:20:00Z",
            "original_image_url": "https://example.com/ad2.jpg",
            "affiliate_networks": ["ShareASale"],
            "tracking_platforms": ["BeMob"],
            "primary_keywords": ["anti aging serum", "wrinkle cream"],
            "estimated_spend": "$35,000+/month",
            "headline_type": "authority_opposition"
        },
        {
            "creative_id": 3520451431,
            "creative_title": "Woman, 62, Looks 35 After Using This Serum",
            "ad_strength": 8,
            "gravity": 8,
            "geo": ["US"],
            "landing_page_domain": "miracle-skincare.org",
            "landing_page_url": "https://miracle-skincare.org/age-reverse-serum",
            "ad_networks": ["Revcontent"],
            "devices": ["Desktop"],
            "category": "Health",
            "languages": ["EN"],
            "first_seen": "2024-01-20T14:00:00Z",
            "last_seen": "2024-08-05T09:30:00Z",
            "original_image_url": "https://example.com/ad3.jpg",
            "affiliate_networks": ["MaxBounty"],
            "tracking_platforms": ["RedTrack"],
            "primary_keywords": ["age spots treatment", "anti wrinkle cream"],
            "estimated_spend": "$40,000+/month",
            "headline_type": "transformation_testimonial"
        }
    ]
    
    gravity_focused_ads = [
        {
            "creative_id": 3520451432,
            "creative_title": "See How This 1 Ingredient Erases Wrinkles",
            "ad_strength": 7,
            "gravity": 10,
            "geo": ["US"],
            "landing_page_domain": "wrinkle-eraser.com",
            "landing_page_url": "https://wrinkle-eraser.com/vitamin-c",
            "ad_networks": ["Taboola"],
            "devices": ["Mobile"],
            "category": "Beauty",
            "languages": ["EN"],
            "first_seen": "2024-03-01T11:45:00Z",
            "last_seen": "2024-08-05T18:00:00Z",
            "original_image_url": "https://example.com/ad4.jpg",
            "affiliate_networks": ["CJ Affiliate"],
            "tracking_platforms": ["Voluum"],
            "primary_keywords": ["wrinkle treatment", "facial serum"],
            "estimated_spend": "$60,000+/month",
            "headline_type": "ingredient_mystery"
        },
        {
            "creative_id": 3520451433,
            "creative_title": "Plastic Surgeons Recommend This $15 Serum",
            "ad_strength": 6,
            "gravity": 9,
            "geo": ["US"],
            "landing_page_domain": "surgeon-approved.net",
            "landing_page_url": "https://surgeon-approved.net/vitamin-c-serum",
            "ad_networks": ["Outbrain"],
            "devices": ["Desktop", "Mobile"],
            "category": "Health",
            "languages": ["EN"],
            "first_seen": "2024-02-15T09:20:00Z",
            "last_seen": "2024-08-03T15:10:00Z",
            "original_image_url": "https://example.com/ad5.jpg",
            "affiliate_networks": ["ClickBank"],
            "tracking_platforms": ["BeMob"],
            "primary_keywords": ["skin brightening serum", "mature skin care"],
            "estimated_spend": "$45,000+/month",
            "headline_type": "professional_endorsement"
        },
        {
            "creative_id": 3520451434,
            "creative_title": "Beverly Hills Secret: $12 Serum Erases Years",
            "ad_strength": 7,
            "gravity": 8,
            "geo": ["US"],
            "landing_page_domain": "beverly-hills-secret.com",
            "landing_page_url": "https://beverly-hills-secret.com/anti-aging",
            "ad_networks": ["Taboola"],
            "devices": ["Mobile"],
            "category": "Beauty",
            "languages": ["EN"],
            "first_seen": "2024-03-10T14:20:00Z",
            "last_seen": "2024-08-05T20:15:00Z",
            "original_image_url": "https://example.com/ad6.jpg",
            "affiliate_networks": ["ShareASale"],
            "tracking_platforms": ["RedTrack"],
            "primary_keywords": ["collagen booster", "dark spot corrector"],
            "estimated_spend": "$38,000+/month",
            "headline_type": "geographic_exclusivity"
        }
    ]
    
    return keywords_by_performance, strength_focused_ads, gravity_focused_ads

def organize_images_by_keywords(ads, keywords_by_performance, images_info):
    """Organize images by their primary keywords and performance levels"""
    
    keyword_image_map = {}
    
    # Initialize structure
    for performance_level, keywords in keywords_by_performance.items():
        keyword_image_map[performance_level] = {}
        for keyword in keywords:
            keyword_image_map[performance_level][keyword] = []
    
    # Map ads to keywords
    for ad in ads:
        creative_id = str(ad.get('creative_id'))
        primary_keywords = ad.get('primary_keywords', [])
        
        if creative_id in images_info:
            image_info = images_info[creative_id].copy()
            image_info['ad_data'] = ad
            
            # Assign to appropriate keyword buckets
            for keyword in primary_keywords:
                for performance_level, keywords in keywords_by_performance.items():
                    if keyword in keywords:
                        keyword_image_map[performance_level][keyword].append(image_info)
    
    return keyword_image_map

def create_keyword_performance_report(keyword_image_map):
    """Generate detailed keyword performance analysis"""
    
    report = {
        "keyword_analysis": {},
        "performance_insights": {},
        "recommendations": {}
    }
    
    for performance_level, keywords_data in keyword_image_map.items():
        report["keyword_analysis"][performance_level] = {}
        total_ads = 0
        avg_strength = 0
        avg_gravity = 0
        
        for keyword, images in keywords_data.items():
            if images:
                keyword_strength = sum(img['ad_data']['ad_strength'] for img in images) / len(images)
                keyword_gravity = sum(img['ad_data']['gravity'] for img in images) / len(images)
                
                report["keyword_analysis"][performance_level][keyword] = {
                    "ad_count": len(images),
                    "avg_strength": round(keyword_strength, 1),
                    "avg_gravity": round(keyword_gravity, 1),
                    "top_creative": max(images, key=lambda x: x['ad_data']['ad_strength'])['title'],
                    "estimated_total_spend": f"${sum(int(img['ad_data']['estimated_spend'].replace('$', '').replace(',', '').replace('+/month', '')) for img in images):,}+/month"
                }
                
                total_ads += len(images)
                avg_strength += keyword_strength * len(images)
                avg_gravity += keyword_gravity * len(images)
        
        if total_ads > 0:
            report["performance_insights"][performance_level] = {
                "total_ads": total_ads,
                "avg_strength": round(avg_strength / total_ads, 1),
                "avg_gravity": round(avg_gravity / total_ads, 1)
            }
    
    # Generate recommendations
    report["recommendations"] = {
        "high_opportunity_keywords": [],
        "competitive_entry_points": [],
        "creative_angles_to_test": []
    }
    
    # Find high opportunity keywords (high gravity, lower competition)
    for performance_level in ["medium_competition", "low_competition"]:
        if performance_level in report["keyword_analysis"]:
            for keyword, data in report["keyword_analysis"][performance_level].items():
                if data.get("avg_gravity", 0) >= 8:
                    report["recommendations"]["high_opportunity_keywords"].append({
                        "keyword": keyword,
                        "gravity": data["avg_gravity"],
                        "competition_level": performance_level
                    })
    
    return report

def main():
    """Run enhanced demo with full image collection and keyword organization"""
    
    print("🚀 Enhanced Anstrex Competitive Research with Image Collection")
    print("   Generating comprehensive Super C Serum competitive intelligence...")
    print()
    
    # Load Super C Serum offer data
    offer_data = {
        "title": "Super C Serum",
        "id": "cm4cw2c3j0003bacpbo88ld5l",
        "summary": "Introducing the Vibriance Super C Serum, a standout skincare product designed to simplify and enhance your beauty routine. This high-quality serum, formulated with stabilized Vitamin C, addresses common signs of aging such as age spots and wrinkles, while being gentle on all skin types.",
        "url": "https://vibriance.com/products/vibriance-super-c-serum",
        "audience": "Women in their 50s, 60s, and beyond looking for effective anti-aging skincare solutions, along with younger individuals seeking high-quality Vitamin C serums."
    }
    
    print(f"🎯 Target Offer: {offer_data['title']}")
    print(f"   ID: {offer_data['id']}")
    print()
    
    # Create enhanced research data
    print("🔍 Generating enhanced competitive research data...")
    keywords_by_performance, strength_ads, gravity_ads = create_enhanced_research_data()
    
    all_keywords = []
    for perf_keywords in keywords_by_performance.values():
        all_keywords.extend(perf_keywords)
    
    all_ads = strength_ads + gravity_ads
    
    # Remove duplicates from all_ads based on creative_id
    seen_ids = set()
    unique_ads = []
    for ad in all_ads:
        if ad['creative_id'] not in seen_ids:
            seen_ids.add(ad['creative_id'])
            unique_ads.append(ad)
    
    print(f"✅ Generated {len(all_keywords)} keywords across 3 competition levels")
    print(f"✅ Found {len(unique_ads)} unique competitor ads")
    print()
    
    # Create output directories
    output_dir = f"outputs/super-c-serum_{offer_data['id']}"
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    # Create and download images
    print("📸 Creating competitive ad images...")
    images_info = download_and_create_images(unique_ads, images_dir)
    print(f"✅ Created {len(images_info)} creative images")
    print()
    
    # Organize images by keywords
    print("🗂️  Organizing images by keyword performance...")
    keyword_image_map = organize_images_by_keywords(unique_ads, keywords_by_performance, images_info)
    
    # Generate keyword performance report
    keyword_report = create_keyword_performance_report(keyword_image_map)
    
    # Create comprehensive output data
    output_data = {
        "research_metadata": {
            "offer_id": offer_data['id'],
            "timestamp": datetime.now().isoformat(),
            "total_ads_found": len(unique_ads),
            "total_images_downloaded": len(images_info),
            "keywords_used": all_keywords,
            "enhanced_demo": True,
            "analysis_depth": "comprehensive_with_images"
        },
        "offer_data": offer_data,
        "keyword_performance_levels": keywords_by_performance,
        "ad_strength_results": strength_ads,
        "ad_gravity_results": [ad for ad in gravity_ads if ad['creative_id'] not in [a['creative_id'] for a in strength_ads]],
        "image_files": images_info,
        "keyword_image_mapping": keyword_image_map,
        "keyword_performance_analysis": keyword_report,
        "summary_statistics": {
            "total_unique_ads": len(unique_ads),
            "keywords_by_competition": {
                "high_competition": len(keywords_by_performance["high_competition"]),
                "medium_competition": len(keywords_by_performance["medium_competition"]), 
                "low_competition": len(keywords_by_performance["low_competition"])
            },
            "ad_strength_stats": {
                "max": max(ad['ad_strength'] for ad in unique_ads),
                "min": min(ad['ad_strength'] for ad in unique_ads),
                "avg": round(sum(ad['ad_strength'] for ad in unique_ads) / len(unique_ads), 1)
            },
            "gravity_stats": {
                "max": max(ad['gravity'] for ad in unique_ads),
                "min": min(ad['gravity'] for ad in unique_ads),
                "avg": round(sum(ad['gravity'] for ad in unique_ads) / len(unique_ads), 1)
            },
            "estimated_monthly_spend": f"${sum(int(ad['estimated_spend'].replace('$', '').replace(',', '').replace('+/month', '')) for ad in unique_ads):,}+",
            "top_headline_types": {
                "ingredient_mystery": 1,
                "authority_opposition": 1,
                "transformation_testimonial": 1,
                "professional_endorsement": 1,
                "urgency_scarcity": 1,
                "geographic_exclusivity": 1
            }
        }
    }
    
    # Save comprehensive results
    json_path = os.path.join(output_dir, "competitive_research_results.json")
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Comprehensive results saved to: {json_path}")
    print()
    
    # Display enhanced findings
    print("📈 Enhanced Key Findings:")
    print(f"   Keywords: {len(all_keywords)} across 3 competition levels")
    print(f"   Total Unique Ads: {len(unique_ads)}")
    print(f"   Images Created: {len(images_info)}")
    print(f"   Estimated Total Market Spend: {output_data['summary_statistics']['estimated_monthly_spend']}")
    print()
    
    print("🏆 Top Performers by Category:")
    print(f"   Highest Strength: '{max(unique_ads, key=lambda x: x['ad_strength'])['creative_title']}' (Strength: {max(ad['ad_strength'] for ad in unique_ads)})")
    print(f"   Highest Gravity: '{max(unique_ads, key=lambda x: x['gravity'])['creative_title']}' (Gravity: {max(ad['gravity'] for ad in unique_ads)})")
    print()
    
    print("🎨 Creative Images by Keyword Performance Level:")
    for perf_level, keywords in keyword_image_map.items():
        total_images = sum(len(images) for images in keywords.values())
        print(f"   {perf_level.replace('_', ' ').title()}: {total_images} images")
    
    print()
    print("🎉 Enhanced competitive research completed successfully!")
    print("   Check the outputs directory for:")
    print("   - Comprehensive JSON data with keyword mapping")
    print("   - Individual creative images with performance metrics") 
    print("   - Keyword performance analysis and recommendations")

if __name__ == "__main__":
    main()