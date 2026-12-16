import os

ENTRY = "I didn't jam — I saw 'FINAL_final2' on page one and fainted before you had to admit it wasn't final."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
