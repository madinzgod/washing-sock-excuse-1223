import os

LINE = (
    "Per my final rinse, your red running sock is now lint-filter manager, "
    "supervising the hairpins and coins you swore you had emptied out."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
