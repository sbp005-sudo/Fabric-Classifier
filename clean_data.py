import os
from PIL import Image
import imagehash

def clean_image_dataset(base_folder):
    print(f"Starting cleanup in '{base_folder}'...\n")
    
    total_corrupt = 0
    total_duplicates = 0
    
    for category in os.listdir(base_folder):
        category_path = os.path.join(base_folder, category)
        
        if not os.path.isdir(category_path):
            continue
            
        print(f"Checking category: {category}...")
        hashes = {}
        category_corrupt = 0
        category_duplicates = 0
        
        for filename in os.listdir(category_path):
            file_path = os.path.join(category_path, filename)
            
            try:
                with Image.open(file_path) as img:
                    img.verify() 
                
                with Image.open(file_path) as img:
                    img_hash = imagehash.phash(img)
                    
                    if img_hash in hashes:
                        os.remove(file_path)
                        category_duplicates += 1
                    else:
                        hashes[img_hash] = filename
                        
            except Exception:
                if os.path.exists(file_path):
                    os.remove(file_path)
                category_corrupt += 1
                
        print(f"  -> Removed {category_corrupt} corrupt files.")
        print(f"  -> Removed {category_duplicates} duplicates.")
        
        total_corrupt += category_corrupt
        total_duplicates += category_duplicates

    print("\n--- Cleanup Complete ---")
    print(f"Total Corrupt Files Removed: {total_corrupt}")
    print(f"Total Duplicates Removed: {total_duplicates}")
    print("Next step: Manually review the folders to remove irrelevant images!")

clean_image_dataset('fabric_data')