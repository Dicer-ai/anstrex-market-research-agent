#!/usr/bin/env python3
"""
Verify what's actually in the database
"""

import pixeltable as pxt
import pandas as pd

pxt.init()
ads = pxt.get_table('competitive_research.ads')
data = ads.collect()
df = pd.DataFrame(data)

print("Database contents:")
print(f"Total rows: {len(df)}")
print(f"Columns: {df.columns.tolist()}")

# Check description columns
print("\n📝 Description column status:")
print(f"Has 'image_description_freeform': {'image_description_freeform' in df.columns}")
print(f"Has 'image_description_forensic': {'image_description_forensic' in df.columns}")

# Check content
if 'image_description_freeform' in df.columns:
    non_empty = df[df['image_description_freeform'] != ''].shape[0]
    print(f"Rows with freeform descriptions: {non_empty}")
    
    if non_empty > 0:
        print("\n Sample descriptions:")
        for i, row in df[df['image_description_freeform'] != ''].head(3).iterrows():
            print(f"\n{row['creative_title'][:50]}...")
            print(f"Freeform: {row['image_description_freeform'][:200]}...")

# Check image paths
non_empty_paths = df[df['local_image_path'] != ''].shape[0]
print(f"\nRows with image paths: {non_empty_paths}")

# Save sample to CSV for inspection
df.head(5).to_csv('sample_data.csv', index=False)
print("\n💾 Saved sample to sample_data.csv for inspection")