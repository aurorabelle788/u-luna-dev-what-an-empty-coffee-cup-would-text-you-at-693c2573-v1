import os

TEXT = (
    "'After this email,' you said at noon. It's 3, it has "
    "grandchildren, I'm empty, and I'm one pen away from "
    "becoming a pencil holder. Refill me."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
