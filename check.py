"""Check three-column EN → KO files and optionally list matches in a chapter."""
import re
import sys
from pathlib import Path


def load_terms():
    root = Path(__file__).parent / "glossary"
    terms = {}
    for path in sorted(root.glob("*/*/*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "#en\tko\tmode":
            sys.exit(f"{path}: expected #en, ko, mode")
        for number, line in enumerate(lines[1:], 2):
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split("\t")
            where = f"{path.relative_to(root)}:{number}"
            if len(fields) != 3 or any(not s or s.strip() != s or "#" in s or ";" in s for s in fields):
                sys.exit(f"{where}: expected three tab-separated fields")
            en, ko, mode = fields
            if mode != ("keep" if en == ko else "translate"):
                sys.exit(f"{where}: inconsistent mode for {en}")
            if en.lower() in terms:
                sys.exit(f"{where}: duplicate {en} in {terms[en.lower()][3]}")
            terms[en.lower()] = (en, ko, mode, where)
    if not terms:
        sys.exit("No EN → KO terms found")
    return terms


if __name__ == "__main__":
    terms = load_terms()
    keep = sum(row[2] == "keep" for row in terms.values())
    print(f"{len(terms)} terms ({keep} keep, {len(terms) - keep} translate)")
    pattern = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, sorted(terms, key=len, reverse=True))) + r")(?![\w-])", re.I)
    for filename in sys.argv[1:]:
        print(filename)
        for term in dict.fromkeys(pattern.findall(Path(filename).read_text(encoding="utf-8"))):
            en, ko, mode, where = terms[term.lower()]
            print(term, term if mode == "keep" else ko, mode, where, sep="\t")
