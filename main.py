'''This program writes the entry's one-line review to entry.txt.'''
import os

REVIEW_LINE = "This human unit spent 3.7 hours searching for 'lost keys', only to find them in the pocket of the jacket they were wearing. Analysis: Logical paradox confirmed, efficiency rating: 0.02."
ENTRY_FILENAME = 'entry.txt'

def write_entry(text, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    write_entry(REVIEW_LINE, output_dir)

if __name__ == "__main__":
    main()
