"""Check the offline evidence collection without importing or executing its contents.
Python 3.10+ with the standard library. Pass an optional path to the ZIP.
"""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZipFile

DIGEST = "2b5b1cf58520065432ffe63aea90afa529d1ffb89480708805df5fa870fa141b"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main(path):
    require(digest(path.read_bytes()) == DIGEST, "Wrong ZIP or damaged download")
    with ZipFile(path) as z:
        names = z.namelist()
        require(len(set(n.casefold() for n in names)) == len(names), "Name collision")
        for n in names:
            p = PurePosixPath(n)
            require(not p.is_absolute() and not {'..','.'}.intersection(p.parts)
                    and ':' not in n and chr(92) not in n, "Unsafe path")
        index = json.loads(z.read("Inventory.json"))
        require(set(names) == set(index["members"]) | {"Inventory.json"}, "Member list differs")
        for name, expected in index["members"].items():
            require(digest(z.read(name)) == expected, name)
        entries = index["papers"]
        require(len(entries) == 34 and len({x["record"] for x in entries}) == 34,
                "Record count or duplicate")
        attached = 0
        for row in entries:
            base = row["directory"] + "/"
            require(index["members"][base + row["text"]] == row["paper_sha256"], row["record"])
            for filename, expected in row["sources"].items():
                require(index["members"][base + filename] == expected, filename)
                attached += 1
        print(f"OK   {len(entries)} papers, {attached} supplement files, {len(names)} ZIP entries")
        print("This checks file integrity. See each directory for the scientific tests.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("Evidence-34.zip"))
