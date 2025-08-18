#!/usr/bin/env python3
"""
Update image paths in Pixeltable database
"""

import os
import pixeltable as pxt
import pandas as pd

def main():
    print("🔄 Updating image paths in Pixeltable")
    
    # Initialize Pixeltable
    pxt.init()
    ads = pxt.get_table('competitive_research.ads')
    
    # Get current data
    data = ads.collect()
    df = pd.DataFrame(data)
    
    # Image directory
    image_dir = "outputs/super-c-serum-extended-20250811_205940/super-c-serum_cm4cw2c3j0003bacpbo88ld5l/images"
    
    if not os.path.exists(image_dir):
        print(f"❌ Image directory not found: {image_dir}")
        return
    
    # List all images
    images = os.listdir(image_dir)
    print(f"✅ Found {len(images)} images in directory")
    
    # Map creative_id to image path
    updates = []
    for idx, row in df.iterrows():
        creative_id = str(row['creative_id'])
        
        # Find matching image
        matching_image = None
        for img in images:
            if creative_id in img:
                matching_image = img
                break
        
        if matching_image:
            full_path = os.path.abspath(os.path.join(image_dir, matching_image))
            updates.append({
                'creative_id': creative_id,
                'local_image_path': full_path
            })
            print(f"  Matched {creative_id} -> {matching_image}")
    
    print(f"\n✅ Matched {len(updates)} images to ads")
    
    # Save mapping for reference
    pd.DataFrame(updates).to_csv('image_path_mapping.csv', index=False)
    print("💾 Saved mapping to image_path_mapping.csv")
    
    # Since Pixeltable doesn't support direct updates easily,
    # let's recreate the table with correct paths
    print("\n📝 To use these paths, reload the data with:")
    print("   python load_with_images.py")

if __name__ == "__main__":
    main()