import os

LINE = (
    "You never empty your pockets, so after 400 spins of coins battering my "
    "drum, I kept the striped sock as severance pay. It lives in my filter now."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
