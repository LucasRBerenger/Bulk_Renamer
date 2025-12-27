from pathlib import Path

folder = Path(r"set folder path here")
standard_name = "name"
renamed_count = 0

files = sorted([f for f in folder.iterdir() if f.is_file()])

print("\nFiles found:\n")
for f in files:
    print(f.name)

for i, file in enumerate(files, start=1):
    if file.is_file():
        new_name = f'{i} - {standard_name}{file.suffix}'
        file.rename(folder / new_name)
        renamed_count += 1

files = sorted([f for f in folder.iterdir() if f.is_file()])

if renamed_count > 0:
    print(f"\n{renamed_count} files renamed successfully in {folder.name}:\n")
    for f in files:
        print(f.name)
else:
    print(f"No files found in {folder.name}")
