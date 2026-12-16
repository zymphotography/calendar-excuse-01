line = "My calendar and I are in a committed relationship: it keeps making plans for us, and I keep finding very good reasons to stay home instead."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
