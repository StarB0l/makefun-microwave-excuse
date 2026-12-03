import os

LINE = "I heated your lunch for two minutes. I have been beeping for forty. At this point the food is a hostage and I am the only one negotiating."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
