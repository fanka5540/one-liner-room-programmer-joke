import os

ENTRY = "Why do programmers prefer dark mode? Because light attracts bugs."

out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
