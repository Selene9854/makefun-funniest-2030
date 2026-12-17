from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("In 2030, my fridge will judge my life choices before my mother gets the chance.\n", encoding="utf-8")



