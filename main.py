import os

LINE = (
    "Char thick cabbage wedges in foaming butter, untouched 5 minutes "
    "a side, then miso-glaze the last minute: blackened edges, "
    "silky-sweet centers, glossy caramel."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
