# Fabric Classifier: Fine-Grained Image Classification

## Overview
This project uses a Convolutional Neural Network via Transfer Learning(ResNet50) to classify fabrics based on macro-textures.

## Project Pipeline
1. **Data Collection:** Built a custom dataset of macro fabric shots using `bing-image-downloader`.
2. **Data Cleaning:** Automated the removal of corrupted files and exact duplicates using Perceptual Hashing (pHash).
3. **Model Architecture:** Leveraged a pre-trained ResNet50 model, freezing the base layers and appending a custom dense head for fabric classification.
4. **Data Augmentation:** Implemented on-the-fly random flips, rotations, and zooms to prevent overfitting and force the model to learn weave structures.

## How to Run
1. Clone the repository: `git clone https://github.com/YourUsername/Fabric-Finder.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the scraper to build your dataset: `python scrape_images.py`
4. Clean the downloaded data: `python clean_data.py`
5. Train the model: `python train_model.py`

## Technologies Used
* Python, TensorFlow / Keras, Pillow, ImageHash
