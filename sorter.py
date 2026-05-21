import os
import shutil

DOWNLOAD_PATH = r"C:\Users\pzimm\Downloads"   # anpassen!
# Optional: bestimmte Endungen zusammenfassen
EXTENSION_MAP = {
    (".jpg", ".jpeg", ".png", ".gif"): "Bilder",
    (".pdf",): "PDF",
    (".doc", ".docx", ".odt"): "Dokumente",
    (".xls", ".xlsx", ".csv"): "Tabellen",
    (".zip", ".rar", ".7z"): "Archive",
    (".mp4", ".mkv", ".avi"): "Videos",
    (".mp3", ".wav", ".flac"): "Audio",
}


def get_target_folder(ext: str) -> str:
    ext = ext.lower()
    for exts, folder in EXTENSION_MAP.items():
        if ext in exts:
            return folder
    # Fallback: Ordner nach Endung
    return ext.lstrip(".") or "Sonstiges"


def organize_downloads():
    for entry in os.listdir(DOWNLOAD_PATH):
        src = os.path.join(DOWNLOAD_PATH, entry)
        if not os.path.isfile(src):
            continue

        _, ext = os.path.splitext(entry)
        target_name = get_target_folder(ext)
        target_dir = os.path.join(DOWNLOAD_PATH, target_name)

        os.makedirs(target_dir, exist_ok=True)
        dest = os.path.join(target_dir, entry)

        # Falls Datei mit gleichem Namen existiert, hänge eine Zahl an
        if os.path.exists(dest):
            base, ext2 = os.path.splitext(entry)
            i = 1
            while True:
                new_name = f"{base}_{i}{ext2}"
                dest = os.path.join(target_dir, new_name)
                if not os.path.exists(dest):
                    break
                i += 1

        shutil.move(src, dest)
        print(f"Verschoben: {src} -> {dest}")


if __name__ == "__main__":
    organize_downloads()
