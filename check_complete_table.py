#!/usr/bin/env python3
import pixeltable as pxt
import pandas as pd

pxt.init()

# Check what tables exist
print("Available tables:")
for table in pxt.list_tables('competitive_research'):
    print(f"  - {table}")

# Try to get the complete table
try:
    ads_complete = pxt.get_table('competitive_research.ads_complete')
    data = ads_complete.collect()
    df = pd.DataFrame(data)
    
    print(f"\n✅ Found ads_complete table with {len(df)} rows")
    
    # Count descriptions
    with_freeform = df[df['image_description_freeform'] != ''].shape[0]
    with_forensic = df[df['image_description_forensic'] != ''].shape[0]
    
    print(f"  - Ads with freeform descriptions: {with_freeform}")
    print(f"  - Ads with forensic descriptions: {with_forensic}")
    
except Exception as e:
    print(f"\n❌ ads_complete table not found: {e}")
    print("\nChecking progress file...")
    
    # Check the CSV file
    try:
        progress_df = pd.read_csv('descriptions_progress.csv')
        print(f"✅ Found {len(progress_df)} descriptions in progress file")
    except:
        print("No progress file found")