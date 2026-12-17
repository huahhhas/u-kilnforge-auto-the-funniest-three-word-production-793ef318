import os
LINE = "Rollback Needs Rollback (the bug brought friends)"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
