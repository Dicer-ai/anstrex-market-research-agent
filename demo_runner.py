#!/usr/bin/env python3
"""
Demo runner for Anstrex Competitive Research MVP
This creates a demonstration with mock data to show the system functionality
without requiring real API keys.
"""

import os
import sys
import json
from datetime import datetime

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from image_downloader import ImageDownloader

def create_mock_research_results():
    """Create realistic mock data for Super C Serum competitive research"""
    
    # Mock keywords that would be generated for Super C Serum
    mock_keywords = [
        "vitamin c serum",
        "anti aging serum", 
        "wrinkle cream",
        "age spots treatment",
        "skincare routine",
        "facial serum",
        "anti wrinkle cream",
        "skin brightening serum",
        "collagen booster",
        "mature skin care",
        "dark spot corrector",
        "vitamin c skincare",
        "anti aging skincare",
        "wrinkle treatment"
    ]
    
    # Mock competitive ads data
    mock_ad_strength_results = [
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
            "tracking_platforms": ["Voluum"]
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
            "tracking_platforms": ["BeMob"]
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
            "tracking_platforms": ["RedTrack"]
        }
    ]
    
    # Mock gravity-sorted results (different order/selection)
    mock_ad_gravity_results = [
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
            "tracking_platforms": ["Voluum"]
        },
        # Include one duplicate to show deduplication
        mock_ad_strength_results[2],  # Woman, 62, Looks 35...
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
            "tracking_platforms": ["BeMob"]
        }
    ]
    
    return mock_keywords, mock_ad_strength_results, mock_ad_gravity_results

def calculate_summary_stats(strength_results, gravity_results):
    """Calculate summary statistics for mock data"""
    
    # Combine and deduplicate
    all_ads = strength_results + gravity_results
    unique_ads = []
    seen_ids = set()
    
    for ad in all_ads:
        creative_id = ad.get('creative_id')
        if creative_id not in seen_ids:
            seen_ids.add(creative_id)
            unique_ads.append(ad)
    
    # Calculate stats
    ad_strengths = [ad.get('ad_strength', 0) for ad in unique_ads]
    gravities = [ad.get('gravity', 0) for ad in unique_ads]
    
    # Category distribution
    category_counts = {}
    network_counts = {}
    geo_counts = {}
    
    for ad in unique_ads:
        # Categories
        category = ad.get('category')
        if category:
            category_counts[category] = category_counts.get(category, 0) + 1
        
        # Networks
        for network in ad.get('ad_networks', []):
            network_counts[network] = network_counts.get(network, 0) + 1
        
        # Geography
        for geo in ad.get('geo', []):
            geo_counts[geo] = geo_counts.get(geo, 0) + 1
    
    return {
        "total_unique_ads": len(unique_ads),
        "keywords_searched": 14,
        "ad_strength_stats": {
            "max": max(ad_strengths),
            "min": min(ad_strengths), 
            "avg": sum(ad_strengths) / len(ad_strengths)
        },
        "gravity_stats": {
            "max": max(gravities),
            "min": min(gravities),
            "avg": sum(gravities) / len(gravities)
        },
        "top_categories": [
            {"category": cat, "count": count} 
            for cat, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True)
        ],
        "top_ad_networks": [
            {"network": net, "count": count} 
            for net, count in sorted(network_counts.items(), key=lambda x: x[1], reverse=True)
        ],
        "geographic_distribution": [
            {"country": geo, "count": count} 
            for geo, count in sorted(geo_counts.items(), key=lambda x: x[1], reverse=True)
        ]
    }

def main():
    """Run the demo"""
    
    print("🚀 Anstrex Competitive Research MVP - DEMO MODE")
    print("   (Using mock data to demonstrate functionality)")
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
    print(f"   Summary: {offer_data['summary'][:100]}...")
    print()
    
    # Create mock research results
    print("🔍 Generating competitive research (mock data)...")
    keywords, strength_results, gravity_results = create_mock_research_results()
    
    print(f"✅ Generated {len(keywords)} keywords")
    print(f"✅ Found {len(strength_results)} ads by strength ranking")
    print(f"✅ Found {len(gravity_results)} ads by gravity ranking")
    print()
    
    # Create output directory
    output_dir = f"outputs/super-c-serum_{offer_data['id']}"
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(images_dir, exist_ok=True)
    
    # Calculate stats
    stats = calculate_summary_stats(strength_results, gravity_results)
    
    # Create comprehensive output JSON
    output_data = {
        "research_metadata": {
            "offer_id": offer_data['id'],
            "timestamp": datetime.now().isoformat(),
            "total_ads_found": stats['total_unique_ads'],
            "total_images_downloaded": 0,  # No real images in demo
            "keywords_used": keywords,
            "demo_mode": True,
            "note": "This is demonstration data showing system functionality"
        },
        "offer_data": offer_data,
        "ad_strength_results": strength_results,
        "ad_gravity_results": gravity_results,
        "image_files": {},  # Empty in demo mode
        "summary_statistics": stats
    }
    
    # Save results
    json_path = os.path.join(output_dir, "competitive_research_results.json")
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Results saved to: {json_path}")
    print()
    
    # Display key findings
    print("📈 Key Findings:")
    print(f"   Keywords: {', '.join(keywords[:5])}...")
    print(f"   Total Unique Ads: {stats['total_unique_ads']}")
    print(f"   Ad Strength Range: {stats['ad_strength_stats']['min']}-{stats['ad_strength_stats']['max']} (avg: {stats['ad_strength_stats']['avg']:.1f})")
    print(f"   Ad Gravity Range: {stats['gravity_stats']['min']}-{stats['gravity_stats']['max']} (avg: {stats['gravity_stats']['avg']:.1f})")
    print()
    
    print("🏆 Top Performing Ads:")
    print(f"   By Strength: '{strength_results[0]['creative_title']}' (Strength: {strength_results[0]['ad_strength']})")
    print(f"   By Gravity: '{gravity_results[0]['creative_title']}' (Gravity: {gravity_results[0]['gravity']})")
    print()
    
    print("📊 Market Analysis:")
    print(f"   Top Categories: {', '.join([cat['category'] for cat in stats['top_categories']])}")
    print(f"   Top Networks: {', '.join([net['network'] for net in stats['top_ad_networks']])}")
    print()
    
    print("🎉 Demo completed successfully!")
    print("   This demonstrates the full competitive research pipeline.")
    print("   For live data, configure your Anstrex and OpenAI API keys and run main.py")

if __name__ == "__main__":
    main()