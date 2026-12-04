ENTRY_LINE = "My router blamed the outage on scheduled maintenance, but I found its calendar — every hour of every day is marked 'scheduled maintenance' in bold."

def write_entry():
    import os
    os.makedirs("/output", exist_ok=True)
    line = ENTRY_LINE.strip()
    assert len(line) <= 200, f"Entry line too long: {len(line)} chars"
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
    print(line)
    print(f"Length: {len(line)}")

if __name__ == "__main__":
    write_entry()