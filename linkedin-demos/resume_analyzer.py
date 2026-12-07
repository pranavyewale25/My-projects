"""Compare your own resume with a list of target skills."""
import argparse
from pathlib import Path
import re

def compare(resume, terms):
    normalized = " ".join(resume.casefold().split())
    return {
        term: bool(re.search(r"(?<!\w)" + re.escape(term.casefold()) + r"(?!\w)", normalized))
        for term in dict.fromkeys(" ".join(term.split()) for term in terms if term.strip())
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path, help="UTF-8 text resume")
    parser.add_argument("skills", nargs="+", help="Target skills, one argument per skill")
    args = parser.parse_args()
    for skill, found in compare(args.resume.read_text(encoding="utf-8"), args.skills).items():
        print(f"{'Found' if found else 'Missing'}: {skill}")
