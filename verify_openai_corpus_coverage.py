import re
from pathlib import Path


root = Path(__file__).resolve().parents[2]
repository = root / "tmp" / "pdfs" / "openai-tensor-euclidean" / "repo"
contents = (repository / "CONTENTS.md").read_text(encoding="utf-8")
readme = (repository / "README.md").read_text(encoding="utf-8")

manuscripts = re.findall(r"&emsp;\[[^\]]+\]\([^\)]+\)", contents)
families = re.findall(r"\*\*(\d{3})\.", contents)

assert len(manuscripts) == 730
assert len(families) == 375
assert len(set(families)) == 375
assert "730 manuscripts" in contents
assert "730 manuscripts" in readme
assert "375 result families" in contents

candidates = {
    "007",
    "011",
    "012",
    "013",
    "021",
    "023",
    "026",
    "028",
    "029",
    "075",
    "079",
    "082",
    "083",
    "086",
    "130",
    "179",
    "182",
    "238",
    "266",
    "325",
    "379",
}
assert candidates <= set(families)

checks = 6 + len(candidates)
print(
    "OpenAI corpus coverage: "
    f"{len(manuscripts)} manuscripts, {len(families)} families, "
    f"{len(candidates)} candidate families, {checks} checks passed"
)
