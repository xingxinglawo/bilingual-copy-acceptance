"""核对双语界面文案的动态参数及产品术语。"""
from collections import Counter
from pathlib import Path
import json
import re

PARAMETER = re.compile(r"\{[a-zA-Z_][a-zA-Z_0-9]*\}")

def findings(rows, terms):
    for row in rows:
        zh, en = row["zh"],row["en"]
        if Counter(PARAMETER.findall(zh)) != Counter(PARAMETER.findall(en)):
            yield row["id"],"动态参数不一致"
        for source,translation in terms.items():
            if source in zh and not re.search(r"\b"+re.escape(translation)+r"\b",en,re.I):
                yield row["id"],"术语待复核"

if __name__=="__main__":
    spec=json.loads(Path(__file__).with_name("copy.json").read_text(encoding="utf8"))
    for row in findings(spec["rows"],spec["terms"]):
        print(*row,sep="\t")
