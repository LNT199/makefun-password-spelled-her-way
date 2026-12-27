from pathlib import Path

entry = "My hint says 'Mum's maiden name, spelled her way.' I called her; she said, 'Ask your father — he got it wrong at our wedding.'"
print(entry)

try:
    output = Path("/output/entry.txt")
    output.parent.mkdir(exist_ok=True)
    output.write_text(entry, encoding="utf-8")
except OSError:
    pass
