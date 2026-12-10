import csv
import os

filename_default = "bad_output.csv"
filename_fixed = "good_output.csv"

data = [["id", "name", "status"], [1, "Alice", "active"], [2, "Bob", "pending"]]

# PROBLEM: Default csv.writer on Linux still uses \r\n (CRLF)
with open(filename_default, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# Inspect raw bytes of the default file to reveal trailing \r
with open(filename_default, "rb") as f:
    print("--- Default csv.writer output (raw bytes) ---")
    for line in f:
        print(line)

# SOLUTION: Explicitly set lineterminator='\n' to enforce LF on Linux/Unix
with open(filename_fixed, "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerows(data)

# Inspect raw bytes of the fixed file
with open(filename_fixed, "rb") as f:
    print("\n--- Fixed csv.writer output (raw bytes) ---")
    for line in f:
        print(line)

# Cleanup temporary files
os.remove(filename_default)
os.remove(filename_fixed)
