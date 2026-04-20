from pathlib import Path
import csv
import string

# Personal details
student_id = "2025-0248"
student_name = "Eddie Boy Bernaldez"

# Folder paths
folder = Path.home() / "Documents" / "Activity_5_Files"
stopwords_file = Path.home() / "Desktop" / "Lab5_FileHandling_Bernaldez" / "stopwords.txt"

# Load stopwords
if stopwords_file.exists():
    stopwords = set(stopwords_file.read_text().splitlines())
else:
    stopwords = {"the","is","and","to","a","in","of","for","on","with",
                 "this","that","it","as","at","by","an","be","are","was"}

print(f"Stopwords loaded: {len(stopwords)} words")

# Find all .txt files
txt_files = list(folder.glob("*.txt"))

if not txt_files:
    print("No .txt files found. Run your observation snippets first.")
else:
    total_freq = {}
    file_freq = {}

    for file in txt_files:
        text = file.read_text(encoding="utf-8", errors="ignore").lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        words = [w for w in text.split() if w not in stopwords and len(w) > 1]

        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1
            total_freq[word] = total_freq.get(word, 0) + 1

        file_freq[file.name] = freq

    # Show top 10 overall words
    sorted_total = sorted(total_freq.items(), key=lambda x: x[1], reverse=True)
    print(f"\n{'='*45}")
    print(f"Word Frequency Report — {student_name} ({student_id})")
    print(f"{'='*45}")
    print(f"\nTop 10 most frequent meaningful words across all files:")
    print(f"{'Word':<20} {'Count':>5}")
    print("-"*30)
    for word, count in sorted_total[:10]:
        print(f"{word:<20} {count:>5}")

    # Show per-file breakdown
    print(f"\nPer-file word frequency:")
    for fname, freq in file_freq.items():
        top = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"\n  {fname}:")
        for word, count in top:
            print(f"    {word}: {count}")

    # Export to CSV
    output_path = folder / f"word_frequency_{student_id}.csv"
    with output_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Word", "Total Count"])
        writer.writerows(sorted_total)
    print(f"\nFull word frequency exported to: {output_path}")