import os
import csv
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

def download_images(keyword, num_images):
    # Create folder for keyword
    folder_name = keyword.replace(" ", "_")
    os.makedirs(folder_name, exist_ok=True)

    # Create / open metadata.csv
    csv_exists = os.path.exists("metadata.csv")
    with open("metadata.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not csv_exists:
            writer.writerow(["Category", "Image_Name", "Image_URL"])

        # Google Images search URL
        search_url = f"https://www.google.com/search?q={keyword}&tbm=isch"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(search_url, headers=headers)

        soup = BeautifulSoup(response.text, "html.parser")
        image_tags = soup.find_all("img")

        print(f"\nDownloading {num_images} images for '{keyword}'...\n")

        count = 0
        for img in tqdm(image_tags):
            if count >= num_images:
                break

            img_url = img.get("src")
            if img_url and img_url.startswith("http"):
                try:
                    img_data = requests.get(img_url).content
                    img_name = f"{folder_name}_{count}.jpg"
                    img_path = os.path.join(folder_name, img_name)

                    with open(img_path, "wb") as f:
                        f.write(img_data)

                    writer.writerow([folder_name, img_name, img_url])
                    count += 1
                except:
                    continue

        print("\nDownload completed successfully!")
        print("Metadata saved in metadata.csv")


if __name__ == "__main__":
    print("=== Medical Equipment Dataset Downloader ===")

    keyword = input("Enter medical equipment keyword (e.g., stethoscope): ")
    num_images = int(input("Enter number of images: "))

    download_images(keyword, num_images)
