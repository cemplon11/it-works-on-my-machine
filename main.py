import os

LINE = "It works on my machine — the only place where localhost:3000, admin/admin, final_FINAL_v2, and a timezone set to \"vibes\" all believed each other, until the CEO clicked at 3 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
