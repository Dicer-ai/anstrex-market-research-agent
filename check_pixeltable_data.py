#!/usr/bin/env python3
"""
Check and display Pixeltable database contents
"""

import os
import sys
from dotenv import load_dotenv

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def check_pixeltable_data():
    """Check if Pixeltable has any data and display summary"""
    
    try:
        import pixeltable as pxt
        
        # Initialize Pixeltable
        pxt.init()
        
        print("🔍 Checking Pixeltable Database Contents...")
        print("=" * 60)
        
        # List all directories (namespaces)
        dirs = pxt.list_dirs()
        print(f"\n📁 Directories found: {dirs}")
        
        # Check if our competitive_research directory exists
        if 'competitive_research' in dirs:
            print("\n✅ Found 'competitive_research' directory!")
            
            # List tables in the directory
            tables = pxt.list_tables('competitive_research')
            print(f"\n📊 Tables in competitive_research: {tables}")
            
            # Check each table for data
            for table_name in tables:
                full_table_name = f'competitive_research.{table_name}'
                table = pxt.get_table(full_table_name)
                
                # Get row count
                count = table.count()
                print(f"\n📈 Table '{table_name}':")
                print(f"   - Row count: {count}")
                
                if count > 0:
                    # Show column names
                    columns = table.column_names()
                    print(f"   - Columns: {', '.join(columns[:5])}{'...' if len(columns) > 5 else ''}")
                    
                    # Show sample data
                    print(f"\n   Sample data (first 3 rows):")
                    sample = table.limit(3).collect()
                    
                    for i, row in enumerate(sample, 1):
                        print(f"\n   Row {i}:")
                        # Show key fields
                        if 'creative_id' in row:
                            print(f"     - Creative ID: {row.get('creative_id', 'N/A')}")
                        if 'creative_title' in row:
                            title = row.get('creative_title', 'N/A')
                            print(f"     - Title: {title[:60]}..." if len(str(title)) > 60 else f"     - Title: {title}")
                        if 'ad_strength' in row:
                            print(f"     - Ad Strength: {row.get('ad_strength', 'N/A')}")
                        if 'gravity' in row:
                            print(f"     - Gravity: {row.get('gravity', 'N/A')}")
                        if 'offer_id' in row:
                            print(f"     - Offer ID: {row.get('offer_id', 'N/A')}")
                        if 'session_id' in row:
                            print(f"     - Session ID: {row.get('session_id', 'N/A')}")
                        if 'title' in row:
                            print(f"     - Title: {row.get('title', 'N/A')}")
                            
            # Show how to query the data
            print("\n" + "=" * 60)
            print("📝 HOW TO VIEW AND QUERY YOUR DATA:")
            print("=" * 60)
            print("""
1. Interactive Python Session:
   ```python
   import pixeltable as pxt
   pxt.init()
   
   # Get the ads table
   ads = pxt.get_table('competitive_research.ads')
   
   # View all data
   ads.show()
   
   # Get specific columns
   ads.select(ads.creative_title, ads.ad_strength, ads.gravity).show()
   
   # Filter data
   ads.where(ads.ad_strength > 1000).show()
   ```

2. Using the CompetitiveResearcher class:
   ```python
   from competitive_research import CompetitiveResearcher
   
   researcher = CompetitiveResearcher(
       anstrex_api_key="your_key",
       openai_api_key="your_key",
       use_pixeltable=True
   )
   
   # Get database stats
   stats = researcher.get_database_stats()
   
   # Search by description
   results = researcher.search_ads_by_description("wrinkle cream")
   
   # Get top performers
   top_ads = researcher.get_top_performing_ads('ad_strength', limit=10)
   ```

3. Export to DataFrame:
   ```python
   import pandas as pd
   
   # Convert to pandas DataFrame
   df = ads.to_pandas()
   
   # Analyze with pandas
   print(df.describe())
   print(df['category'].value_counts())
   ```
            """)
            
        else:
            print("\n❌ No 'competitive_research' directory found in Pixeltable")
            print("\n💡 The database will be created when you run research with:")
            print("   - use_pixeltable=True parameter")
            print("   - Valid OpenAI API key for computed columns")
            
    except ImportError:
        print("❌ Pixeltable is not installed.")
        print("Install it with: pip install pixeltable")
    except Exception as e:
        print(f"❌ Error checking Pixeltable: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Load environment variables
    load_dotenv()
    
    check_pixeltable_data()