#!/usr/bin/env python3
"""
Pixeltable Demo for Anstrex Market Research Agent

This demo shows how to use the new Pixeltable integration to store and analyze
competitive research data with automatic AI-powered image analysis.

Key Features Demonstrated:
1. Storing ad data with multimodal content (images + metadata)
2. Automatic image analysis using OpenAI's GPT-4o vision model
3. Semantic search capabilities using embedding indexes
4. Querying and filtering data
5. Backward compatibility with JSON exports
"""

import os
import sys
import json
from datetime import datetime

# Add src directory to Python path
sys.path.append('./src')

from competitive_research import CompetitiveResearcher
from pixeltable_integration import PixeltableResearchDatabase


def demo_pixeltable_workflow():
    """Demonstrate the complete Pixeltable workflow."""
    
    print("=== Pixeltable + Anstrex Market Research Demo ===\n")
    
    # Check environment variables
    anstrex_api_key = os.getenv('ANSTREX_API_KEY')
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    if not anstrex_api_key:
        print("❌ ANSTREX_API_KEY environment variable required")
        print("Please set your Anstrex API key: export ANSTREX_API_KEY=your_key_here")
        return
    
    if not openai_api_key:
        print("⚠️  OPENAI_API_KEY not set - image analysis will be disabled")
        print("To enable AI image analysis: export OPENAI_API_KEY=your_key_here")
    
    # Initialize researcher with Pixeltable support
    print("🚀 Initializing researcher with Pixeltable database...")
    researcher = CompetitiveResearcher(
        anstrex_api_key=anstrex_api_key,
        openai_api_key=openai_api_key,
        use_pixeltable=True,
        pixeltable_db_name="anstrex_research_demo"
    )
    
    # Sample offer for testing (or you can use real offer data)
    sample_offer = {
        "id": "demo_offer_001",
        "title": "Health Supplement Demo",
        "description": "Sample health supplement offer for demo purposes",
        "category": "Health & Wellness",
        "target_audience": "Adults interested in health supplements"
    }
    
    print(f"📦 Sample Offer: {sample_offer['title']}")
    
    # Option 1: Use existing data if available
    print("\n=== Option 1: Load Existing Data ===")
    existing_sessions = researcher.get_recent_research_sessions(5)
    
    if existing_sessions:
        print(f"📊 Found {len(existing_sessions)} existing research sessions:")
        for session in existing_sessions[:3]:  # Show first 3
            print(f"  • Session {session.get('session_id', 'N/A')[:8]}... - "
                  f"{session.get('total_ads_found', 0)} ads - "
                  f"Offer: {session.get('offer_id', 'N/A')}")
        
        # Show database stats
        stats = researcher.get_database_stats()
        print(f"\n📈 Database Statistics:")
        print(f"  • Total Research Sessions: {stats.get('total_research_sessions', 0)}")
        print(f"  • Total Offers: {stats.get('total_offers', 0)}")
        print(f"  • Total Ads: {stats.get('total_ads', 0)}")
        print(f"  • Ads with Images: {stats.get('ads_with_images', 0)}")
        
        # Demonstrate query capabilities
        print("\n=== Query Capabilities Demo ===")
        
        # Get top performing ads
        top_ads = researcher.get_top_performing_ads('ad_strength', 3)
        if top_ads:
            print(f"🏆 Top 3 Performing Ads (by ad strength):")
            for ad in top_ads:
                print(f"  • ID: {ad.get('creative_id', 'N/A')[:12]}... - "
                      f"Strength: {ad.get('ad_strength', 'N/A')} - "
                      f"Title: {ad.get('creative_title', 'N/A')[:50]}...")
        
        # Get ads with people
        people_ads = researcher.get_ads_with_people(3)
        if people_ads:
            print(f"\n👥 Ads with People ({len(people_ads)} found):")
            for ad in people_ads[:3]:
                print(f"  • ID: {ad.get('creative_id', 'N/A')[:12]}... - "
                      f"Has People: {ad.get('has_people', 'N/A')} - "
                      f"Title: {ad.get('creative_title', 'N/A')[:50]}...")
        
        # Semantic search demo
        if openai_api_key:
            print("\n🔍 Semantic Search Demo:")
            search_queries = [
                "bottle supplement vitamins",
                "people holding product",
                "before and after results"
            ]
            
            for query in search_queries:
                results = researcher.search_ads_by_description(query, 2)
                print(f"  Query: '{query}' -> {len(results)} matches")
                if results:
                    for result in results[:1]:  # Show first match
                        print(f"    • ID: {result.get('creative_id', 'N/A')[:12]}... - "
                              f"Title: {result.get('creative_title', 'N/A')[:40]}...")
        
    else:
        print("📝 No existing data found. You can run a research session to populate the database.")
        print("Example command: python main.py --offer-id demo_offer_001")
    
    print("\n=== Option 2: Run New Research (Commented) ===")
    print("# To run new research and automatically store in Pixeltable:")
    print("# result = researcher.research_offer(")
    print("#     offer_data=sample_offer,")
    print("#     max_keywords=5,")
    print("#     max_ads_per_sort=5,")
    print("#     geo='US'")
    print("# )")
    print("# print(f'✅ Research completed! Pixeltable stored: {result.pixeltable_stored}')")
    
    print(f"\n=== Key Pixeltable Features ===")
    print("🎯 Declarative Multimodal AI Infrastructure:")
    print("  • Native image storage with automatic analysis")
    print("  • Computed columns using GPT-4o vision model")
    print("  • Embedding indexes for semantic search")
    print("  • Incremental updates and dependency tracking")
    print("  • Version control and lineage built-in")
    
    print(f"\n🧠 AI Analysis Available:")
    print("  • Freeform image descriptions")
    print("  • Forensic detailed image analysis")
    print("  • People detection")
    print("  • Dominant color extraction")
    print("  • Semantic similarity search")
    
    print(f"\n💾 Data Storage:")
    print("  • Structured metadata (performance, targeting)")
    print("  • Multimodal content (images, text)")
    print("  • Research session tracking")
    print("  • Automatic deduplication")
    print("  • JSON export for backward compatibility")
    
    print(f"\n🔧 Usage Pattern:")
    print("  1. Initialize CompetitiveResearcher with use_pixeltable=True")
    print("  2. Run research_offer() - data automatically stored")
    print("  3. Query data using semantic search and filters")
    print("  4. Access AI-generated insights via computed columns")
    print("  5. Export to JSON anytime for external tools")
    
    if not openai_api_key:
        print(f"\n⚠️  To enable full AI capabilities:")
        print("  export OPENAI_API_KEY=your_openai_api_key")
        print("  This will activate automated image analysis and semantic search")


if __name__ == "__main__":
    demo_pixeltable_workflow()