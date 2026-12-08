
import urllib.request
import zipfile
import os

url = "https://storage.googleapis.com/magentadata/datasets/maestro/v2.0.0/maestro-v2.0.0-midi.zip"

download_folder = "data/maestro"
zip_file = os.path.join(download_folder, "maestro-midi.zip")

os.makedirs(download_folder, exist_ok=True)

print("Downloading music dataset...")

urllib.request.urlretrieve(url, zip_file)

print("Download complete!")
print("Extracting MIDI files...")

with zipfile.ZipFile(zip_file, "r") as zip_ref:
    zip_ref.extractall(download_folder)

print("Extraction complete!")


print("Counting MIDI files...")

count = 0

for root, folders, files in os.walk(download_folder):
    for file in files:
        if file.lower().endswith((".mid", ".midi")):
            count += 1

print("Total MIDI files:", count)

if count > 0:
    print("Dataset ready!")
else:
    print("No MIDI files found. Checking extracted contents:")
    for root, folders, files in os.walk(download_folder):
        for file in files[:10]:
            print(os.path.join(root, file))
