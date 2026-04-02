from bing_image_downloader import downloader

fabrics = [
    "denim fabric texture",
    "linen fabric texture",
    "satin fabric texture",
]

for fabric in fabrics:
    print(f"Downloading images for: {fabric}")
    downloader.download(
        fabric, 
        limit=150, 
        output_dir='fabric_data', 
        adult_filter_off=False, 
        force_replace=False, 
        timeout=60
    )

print("\n Download Complete.")