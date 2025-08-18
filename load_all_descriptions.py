#!/usr/bin/env python3
"""
Load all generated descriptions into Pixeltable
"""

import pixeltable as pxt
import pandas as pd
import os

def main():
    print("📚 Loading All Descriptions into Pixeltable")
    print("=" * 60)
    
    # Initialize Pixeltable
    pxt.init()
    
    # Get existing data
    ads = pxt.get_table('competitive_research.ads_with_descriptions')
    data = ads.collect()
    df = pd.DataFrame(data)
    print(f"✅ Found {len(df)} ads in database")
    
    # Load new descriptions from CSV
    try:
        new_desc_df = pd.read_csv('descriptions_progress.csv')
        print(f"✅ Found {len(new_desc_df)} new descriptions in CSV")
    except:
        print("❌ No descriptions file found")
        return
    
    # Create mapping of new descriptions
    desc_map = {}
    for _, row in new_desc_df.iterrows():
        desc_map[str(row['creative_id'])] = {
            'freeform': row['image_description_freeform'],
            'forensic': row['image_description_forensic']
        }
    
    # Count existing descriptions
    existing_desc = df[df['image_description_freeform'] != ''].shape[0]
    print(f"📊 Existing descriptions: {existing_desc}")
    
    # Drop and recreate table with ALL descriptions
    try:
        pxt.drop_table('competitive_research.ads_final')
    except:
        pass
    
    final_table = pxt.create_table('competitive_research.ads_final', {
        'creative_id': pxt.String,
        'creative_title': pxt.String,
        'ad_strength': pxt.Float,
        'gravity': pxt.Float,
        'category': pxt.String,
        'landing_page_domain': pxt.String,
        'local_image_path': pxt.String,
        'image_description_freeform': pxt.String,
        'image_description_forensic': pxt.String
    })
    
    # Build complete dataset
    final_rows = []
    descriptions_added = 0
    
    for _, row in df.iterrows():
        creative_id = str(row['creative_id'])
        
        # Check for new description
        if creative_id in desc_map:
            freeform = desc_map[creative_id]['freeform']
            forensic = desc_map[creative_id]['forensic']
            descriptions_added += 1
        # Keep existing description if available
        elif row.get('image_description_freeform') and row['image_description_freeform'] != '':
            freeform = row['image_description_freeform']
            forensic = row.get('image_description_forensic', '')
        else:
            freeform = ''
            forensic = ''
        
        final_rows.append({
            'creative_id': creative_id,
            'creative_title': row['creative_title'],
            'ad_strength': row['ad_strength'],
            'gravity': row['gravity'],
            'category': row['category'],
            'landing_page_domain': row['landing_page_domain'],
            'local_image_path': row['local_image_path'],
            'image_description_freeform': freeform,
            'image_description_forensic': forensic
        })
    
    # Insert all data
    final_table.insert(final_rows)
    
    # Count final descriptions
    total_with_desc = sum(1 for r in final_rows if r['image_description_freeform'])
    
    print(f"\n✅ Created 'ads_final' table with {len(final_rows)} rows")
    print(f"📊 Total ads with descriptions: {total_with_desc}/54")
    print(f"   - Original: 5")
    print(f"   - Newly added: {descriptions_added}")
    print(f"   - Total: {total_with_desc}")
    
    print("\n🎉 Success! Update the UI to use 'competitive_research.ads_final' table")

if __name__ == "__main__":
    main()