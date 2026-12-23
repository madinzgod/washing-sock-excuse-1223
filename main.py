import os

LINE = (
    "I have your left argyle sock behind my filter. My demands: empty your "
    "pockets, halve the load, and stop calling Heavy Duty a quick wash."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
