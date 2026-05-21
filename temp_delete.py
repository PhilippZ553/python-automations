import shutil
import os
from pathlib import Path

temp_path = [
    Path(r'C:\Users\pzimm\AppData\Local\Temp')
]

for folder in temp_path:
    print(f'Bereinige: {folder}')

    for element in folder.iterdir():
        try:
            if element.is_file() or element.is_symlink():
                element.unlink()
                print(f'Datei gelöscht: {element.name}')

            elif element.is_dir():
                shutil.rmtree(element)
                print(f"Ordner gelöscht: {element.name}")

        except Exception as e:
            print(f'Übersprungen (in use): {element.name}')

print('\nCleanup finished')
