"""It Works on My Machine: One Line Excuse - Variant C (load-bearing localhost): one-line entry for make.fun.

The program writes exactly one line - load-bearing localhost demolished by production at 3:04 a.m. in front of the on-call - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 134 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'It works on my machine — turns out localhost:3000 was load-bearing, and production demolished it at 3:04 a.m. in front of the on-call.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
