import os
import shutil
import time
import sys

class Cleaner:
    def __init__(self):
        self.clean_temp()

    def clean_temp(self):
        def clean_folder(folder):
            if not folder or not os.path.exists(folder):
                print(f"Folder not found: {folder}")
                return

            for item in os.listdir(folder):
                item_path = os.path.join(folder, item)

                try:
                    print(f"Cleaning: {item_path}")

                    # files + links
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        os.remove(item_path)

                    # folders (FULL recursive delete)
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path, ignore_errors=False)

                    time.sleep(0.05)
                except Exception as e:
                    print()
        temp_paths = [
            os.getenv("TEMP"),
            os.getenv("TMP"),
            os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Prefetch")
        ]
        for path in temp_paths:
            print(f"\n--- Cleaning folder: {path} ---")
            clean_folder(path)

        print("\nClean completed.")
        time.sleep(2)
        sys.exit()


if __name__ == "__main__":
    Cleaner()
