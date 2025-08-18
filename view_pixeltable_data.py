#!/usr/bin/env python3
"""
View and query Pixeltable database contents
"""

import pixeltable as pxt

def main():
    print("🔍 Viewing Pixeltable Database")
    print("=" * 60)
    
    # Initialize Pixeltable
    pxt.init()
    
    # Get the ads table
    ads = pxt.get_table('competitive_research.ads')
    
    # 1. Database Statistics
    print("\n📊 DATABASE STATISTICS:")
    print(f"Total ads in database: {ads.count()}")
    
    # 2. Top Performers by Ad Strength
    print("\n🏆 TOP 10 ADS BY AD STRENGTH:")
    top_strength = ads.select(
        ads.creative_id,
        ads.creative_title,
        ads.ad_strength,
        ads.gravity,
        ads.category
    ).order_by(ads.ad_strength, asc=False).limit(10).collect()
    
    for i, row in enumerate(top_strength, 1):
        title = row['creative_title'][:50] + '...' if len(row['creative_title']) > 50 else row['creative_title']
        print(f"{i:2}. {title}")
        print(f"    Strength: {row['ad_strength']:.0f} | Gravity: {row['gravity']:.0f} | Category: {row['category']}")
    
    # 3. Top Performers by Gravity
    print("\n🎯 TOP 10 ADS BY GRAVITY:")
    top_gravity = ads.select(
        ads.creative_id,
        ads.creative_title,
        ads.ad_strength,
        ads.gravity
    ).order_by(ads.gravity, asc=False).limit(10).collect()
    
    for i, row in enumerate(top_gravity, 1):
        title = row['creative_title'][:50] + '...' if len(row['creative_title']) > 50 else row['creative_title']
        print(f"{i:2}. {title}")
        print(f"    Gravity: {row['gravity']:.0f} | Strength: {row['ad_strength']:.0f}")
    
    # 4. Category Distribution
    print("\n📂 CATEGORY DISTRIBUTION:")
    categories = {}
    all_ads = ads.select(ads.category).collect()
    for row in all_ads:
        cat = row['category'] or 'Unknown'
        categories[cat] = categories.get(cat, 0) + 1
    
    for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {cat}: {count} ads")
    
    # 5. Landing Page Domains
    print("\n🌐 TOP LANDING PAGE DOMAINS:")
    domains = {}
    domain_data = ads.select(ads.landing_page_domain).collect()
    for row in domain_data:
        domain = row['landing_page_domain']
        if domain:
            domains[domain] = domains.get(domain, 0) + 1
    
    for domain, count in sorted(domains.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {domain}: {count} ads")
    
    # 6. Search Examples
    print("\n🔍 SEARCH EXAMPLES:")
    print("Search for 'wrinkle' in titles:")
    wrinkle_ads = ads.where(ads.creative_title.contains('wrinkle')).select(
        ads.creative_title,
        ads.ad_strength
    ).limit(3).collect()
    
    for row in wrinkle_ads:
        title = row['creative_title'][:60] + '...' if len(row['creative_title']) > 60 else row['creative_title']
        print(f"  - {title} (Strength: {row['ad_strength']:.0f})")
    
    print("\nSearch for 'skin' in titles:")
    skin_ads = ads.where(ads.creative_title.contains('skin')).select(
        ads.creative_title,
        ads.ad_strength
    ).limit(3).collect()
    
    for row in skin_ads:
        title = row['creative_title'][:60] + '...' if len(row['creative_title']) > 60 else row['creative_title']
        print(f"  - {title} (Strength: {row['ad_strength']:.0f})")
    
    # 7. Export to DataFrame
    print("\n💾 EXPORT OPTIONS:")
    print("To export to pandas DataFrame:")
    print("  df = ads.to_pandas()")
    print("  df.to_csv('ads_data.csv')")
    
    # 8. Interactive queries
    print("\n📝 INTERACTIVE QUERY EXAMPLES:")
    print("""
# Get ads with both high strength AND gravity:
high_performers = ads.where(
    (ads.ad_strength > 10000) & (ads.gravity > 100)
).select(ads.creative_title, ads.ad_strength, ads.gravity).collect()

# Get ads by specific category:
beauty_ads = ads.where(ads.category == 'Beauty').collect()

# Get ads from specific domains:
specific_domains = ads.where(
    ads.landing_page_domain.isin(['example.com', 'test.com'])
).collect()

# Complex filtering with multiple conditions:
filtered = ads.where(
    (ads.ad_strength > 5000) & 
    (ads.creative_title.contains('cream') | ads.creative_title.contains('serum'))
).collect()
    """)
    
    print("\n✅ Data successfully loaded and queryable in Pixeltable!")

if __name__ == "__main__":
    main()