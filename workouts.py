from pathlib import Path

# Always points to Stanford40_JPEGImages right next to workouts.py
data_path = Path(__file__).parent / "Stanford40_JPEGImages"

# rglob searches the folder AND any subfolders automatically
classes = sorted({f.name.rsplit("_", 1)[0] for f in data_path.rglob("*.jpg")})

with open(Path(__file__).parent / "classes.txt", "w") as f:
    for c in classes:
        f.write(c + "\n")

print(f"Found {len(classes)} classes:")
print(classes)

list_of_data=['applauding','drinking', 'reading', 'smoking','waving_hands']
from pathlib import Path

data_path = Path(__file__).parent / "Stanford40_JPEGImages"

# Put the exact class names from classes.txt that you want to KEEP
keep_classes = {
    "waving_hands",
    "applauding",
    "jumping",
}

deleted = 0
kept = 0

for file in data_path.rglob("*.jpg"):
    class_name = file.name.rsplit("_", 1)[0]
    if class_name not in list_of_data:
        file.unlink()  # permanently deletes the photo
        deleted += 1
    else:
        kept += 1

print(f"Done! Kept {kept} photos, deleted {deleted} photos.")