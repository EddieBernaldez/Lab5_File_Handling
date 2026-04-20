from pathlib import Path
import csv

# Personal details
student_id = "2025-0248"
student_name = "Eddie Boy Bernaldez"

# Folder where your .txt files are
folder = Path.home() / "Documents" / "Activity_5_Files"

# Find all .txt files
txt_files = list(folder.glob("*.txt"))

if not txt_files:
    print("No .txt files found in Activity_5_Files. Run your observation snippets first.")
else:
    results = []

    for file in txt_files:
        text = file.read_text(encoding="utf-8", errors="ignore")
        lines = [l for l in text.splitlines() if l.strip()]
        words = text.split()
        chars = len(text.replace(" ", "").replace("\n", ""))

        line_count = len(lines)
        word_count = len(words)
        char_count = chars
        words_per_line = round(word_count / line_count, 2) if line_count > 0 else 0
        chars_per_word = round(char_count / word_count, 2) if word_count > 0 else 0

        results.append({
            "filename": file.name,
            "lines": line_count,
            "words": word_count,
            "chars": char_count,
            "words_per_line": words_per_line,
            "chars_per_word": chars_per_word
        })

    # Sort by word density highest to lowest
    results.sort(key=lambda x: x["words_per_line"], reverse=True)

    # Print table
    print(f"\n{'='*75}")
    print(f"File Complexity Report — {student_name} (ID: {student_id})")
    print(f"{'='*75}")
    header = f"{'Filename':<35} {'Lines':>5} {'Words':>6} {'Chars':>6} {'W/Line':>7} {'C/Word':>7}"
    print(header)
    print("-"*75)
    for r in results:
        print(f"{r['filename']:<35} {r['lines']:>5} {r['words']:>6} {r['chars']:>6} {r['words_per_line']:>7} {r['chars_per_word']:>7}")

    most_dense = results[0]["filename"]
    least_dense = results[-1]["filename"]
    print(f"\nMost content-dense file:  {most_dense}")
    print(f"Least content-dense file: {least_dense}")

    # Export to CSV
    summary_path = folder / "content_summary.csv"
    with summary_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["filename","lines","words","chars","words_per_line","chars_per_word"])
        writer.writeheader()
        writer.writerows(results)
    print(f"\nSummary exported to: {summary_path}")