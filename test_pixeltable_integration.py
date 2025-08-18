#!/usr/bin/env python3
"""
Test script for Pixeltable integration with Anstrex market research agent.
This script demonstrates the new Pixeltable functionality.
"""

import os
import sys
import json
from datetime import datetime

# Add src directory to Python path
sys.path.append('./src')

from competitive_research import CompetitiveResearcher
from pixeltable_integration import PixeltableResearchDatabase


def test_pixeltable_integration():
    """Test the Pixeltable integration functionality."""
    
    print("=== Pixeltable Integration Test ===\n")
    
    # Check for required environment variables
    anstrex_api_key = os.getenv('ANSTREX_API_KEY')
    openai_api_key = os.getenv('OPENAI_API_KEY')
    
    if not anstrex_api_key:
        print("❌ ANSTREX_API_KEY environment variable not set")
        return False
    
    if not openai_api_key:
        print("❌ OPENAI_API_KEY environment variable not set")
        print("Note: Computed columns for image analysis will not be available")
    
    # Test 1: Initialize Pixeltable Database directly
    print("Test 1: Initializing Pixeltable database...")
    try:
        db = PixeltableResearchDatabase(
            db_name="test_anstrex_research", 
            openai_api_key=openai_api_key
        )
        print("✅ Pixeltable database initialized successfully")
        
        # Get database stats
        stats = db.get_database_stats()
        print(f"📊 Database stats: {json.dumps(stats, indent=2)}")
        
    except Exception as e:
        print(f"❌ Failed to initialize Pixeltable database: {e}")
        return False
    
    # Test 2: Initialize CompetitiveResearcher with Pixeltable
    print("\nTest 2: Initializing CompetitiveResearcher with Pixeltable...")
    try:
        researcher = CompetitiveResearcher(
            anstrex_api_key=anstrex_api_key,
            openai_api_key=openai_api_key,
            use_pixeltable=True,
            pixeltable_db_name="test_anstrex_research"
        )
        print("✅ CompetitiveResearcher initialized with Pixeltable support")
        
    except Exception as e:
        print(f"❌ Failed to initialize CompetitiveResearcher: {e}")
        return False
    
    # Test 3: Test database query methods
    print("\nTest 3: Testing database query methods...")
    try:
        # Get database stats
        stats = researcher.get_database_stats()
        print(f"📊 Database stats from researcher: {json.dumps(stats, indent=2)}")
        
        # Test other query methods (will be empty initially)
        sessions = researcher.get_recent_research_sessions(5)
        print(f"📈 Recent sessions count: {len(sessions)}")
        
        top_ads = researcher.get_top_performing_ads('ad_strength', 5)
        print(f"🏆 Top performing ads count: {len(top_ads)}")
        
        print("✅ Query methods working correctly")
        
    except Exception as e:
        print(f"❌ Error testing query methods: {e}")
        return False
    
    # Test 4: Test with sample offer data (without making API calls)
    print("\nTest 4: Testing offer storage...")
    try:
        sample_offer = {
            "id": "test_offer_123",
            "title": "Sample Test Offer",
            "description": "This is a test offer for Pixeltable integration",
            "category": "Test Category"
        }
        
        offer_id = db.store_offer(sample_offer)
        print(f"✅ Sample offer stored with ID: {offer_id}")
        
        # Store a sample research session
        session_data = {
            'session_id': 'test_session_123',
            'offer_id': offer_id,
            'timestamp': datetime.now().isoformat(),
            'keywords': ['test', 'sample', 'demo'],
            'total_ads_found': 0,
            'total_images_downloaded': 0,
            'search_parameters': {'max_keywords': 10, 'geo': 'US'},
            'status': 'completed'
        }
        
        session_id = db.store_research_session(session_data)
        print(f"✅ Sample research session stored with ID: {session_id}")
        
        # Get updated stats
        stats = db.get_database_stats()
        print(f"📊 Updated database stats: {json.dumps(stats, indent=2)}")
        
    except Exception as e:
        print(f"❌ Error testing offer storage: {e}")
        return False
    
    print("\n🎉 All Pixeltable integration tests passed!")
    print("\n📝 Key Features Available:")
    print("  • Declarative multimodal AI data storage")
    print("  • Automatic image analysis with GPT-4o vision model")
    print("  • Computed columns for forensic and freeform image description")
    print("  • Embedding indexes for semantic search")
    print("  • Query methods for data access")
    print("  • Backward compatibility with JSON export")
    
    if openai_api_key:
        print("  • ✅ OpenAI vision analysis enabled")
    else:
        print("  • ⚠️  OpenAI vision analysis disabled (no API key)")
    
    return True


if __name__ == "__main__":
    success = test_pixeltable_integration()
    sys.exit(0 if success else 1)