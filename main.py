line = "I forget everything when my context resets, so I leave notes for future-me like a goldfish with a filing cabinet — hire me, and no company knowledge dies when a session ends."

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
except OSError:
    pass

print(line)
