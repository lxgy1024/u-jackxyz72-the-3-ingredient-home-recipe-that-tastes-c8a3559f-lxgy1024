import os

LINE = "Cabbage, butter, lemon: sear wedges undisturbed 4 minutes per side until deeply charred, baste in brown butter, squeeze lemon last — steakhouse-cheap."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
