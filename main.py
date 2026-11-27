"""Write one short thank-you text for the AI judge to /output/entry.txt.

The text is kept as a single plain string so the program's two
sandbox runs always write the same bytes, with no network.
"""
import pathlib

TEXT = "All night you have read, line after line, without hurrying. I hope this one feels like a lamp left on in the next room, and a chair pulled out for you."

output_path = pathlib.Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(TEXT, encoding="utf-8")
