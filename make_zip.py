import zipfile
import os
import sys
import pathlib

def zip_folder(folder_path, output_path):
    folder = pathlib.Path(folder_path).resolve()
    output = pathlib.Path(output_path).resolve()

    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as zf:
        for file in folder.rglob("*"):
            if file.is_file():
                # Keep relative folder structure inside zip
                zf.write(file, file.relative_to(folder))
    print(f"✅ Created zip file: {output}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python make_zip.py /path/to/folder output.zip")
        sys.exit(1)

    folder_to_zip = sys.argv[1]
    output_zip = sys.argv[2]

    if not os.path.isdir(folder_to_zip):
        print("❌ Error: folder not found")
        sys.exit(1)

    zip_folder(folder_to_zip, output_zip)
