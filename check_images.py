#!/usr/bin/env python3
import pixeltable as pxt
import pandas as pd

pxt.init()
ads = pxt.get_table('competitive_research.ads')
data = ads.collect()
df = pd.DataFrame(data)

print(f"Total rows: {len(df)}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nImage path status:")
print(f"- Non-null paths: {df['local_image_path'].notna().sum()}")
print(f"- Non-empty paths: {(df['local_image_path'] != '').sum()}")
print(f"- With content: {(df['local_image_path'].notna() & (df['local_image_path'] != '')).sum()}")

print(f"\nFirst 5 image paths:")
for i, path in enumerate(df['local_image_path'].head()):
    print(f"  {i}: '{path}'")