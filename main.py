import os

LINE = "It's not a bug — it's an unannounced feature launch; we deployed to prod at 4:59 on a Friday and simply chose chaos."
print(LINE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
