# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 4 | Question: 4.1

from collections import Counter
from datetime import datetime

levels = ["INFO", "WARNING", "ERROR"]
messages = [
    "Server started successfully", "User login completed", "Database connection active",
    "Cache refreshed", "User requested page", "File uploaded successfully",
    "Invalid password entered", "Network connection slow", "Backup completed",
    "Disk space warning detected", "Application running normally", "Request processed",
    "Database query failed", "User logout completed", "Memory usage high",
    "Service restarted", "Configuration loaded", "Permission denied",
    "New session created", "Server health checked"
]

with open("server.log", "w") as file:
    for i, message in enumerate(messages):
        level = levels[i % 3]
        file.write(f"2026-12-{i+1:02d} 10:{i:02d}:00 {level} {message}\n")

with open("server.log", "r") as file:
    lines = file.readlines()

counts = Counter(line.split()[2] for line in lines)
words = Counter(word.strip(".,:") for line in lines for word in line.split())
report = [
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    f"Severity counts: {dict(counts)}",
    f"Top 5 words: {words.most_common(5)}"
]

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write("Report generated at " + datetime.now().isoformat() + "\n")

print("\n".join(report))
print("Created server.log, report.txt and audit.txt")
