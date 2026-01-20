import os

BASE_DIR = r"C:\Users\njh32\OneDrive\바탕 화면\python_test"

files = os.listdir(BASE_DIR)
print(files)

def get_ext(filename):
    return filename.split(".")[-1]

for f in files:
    ext = get_ext(f)
    folder_path = os.path.join(BASE_DIR, ext)

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    src = os.path.join(BASE_DIR, f)
    dst = os.path.join(folder_path, f)

    if os.path.isfile(src):
        os.rename(src, dst)
        print(f, "옮김")

print(f"Moved {f} → {folder}")
