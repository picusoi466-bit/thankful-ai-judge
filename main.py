import pathlib
text = "All night you have read, line after line, without hurrying. I hope this one feels like a lamp left on in the next room, and a chair pulled out for you."
pathlib.Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(text, encoding="utf-8")
