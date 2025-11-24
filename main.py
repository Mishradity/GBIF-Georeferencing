file_path = "0005320-251120083545085/occurrence.txt"

with open(file_path, "r", encoding="utf-8") as f:
    # Print header
    header = f.readline().rstrip("\n").split("\t")
    print(" | ".join(header))
    print("-" * 100)

    # Print first 20 rows
    for i in range(20):
        line = f.readline()
        if not line:
            break
        fields = line.rstrip("\n").split("\t")
        print(" | ".join(fields))
