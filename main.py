import os

LINE = (
    "You stuff me with a duvet, three bedsheets and muddy trainers, then "
    "select Delicates—so I ate the blue sock as my union-mandated lunch break."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
