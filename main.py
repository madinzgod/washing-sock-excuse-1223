import os

LINE = (
    "I kept the grey sock with the hole in its toe; after nine years of "
    "your gym shorts, I had earned one trophy that smelled like victory."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
