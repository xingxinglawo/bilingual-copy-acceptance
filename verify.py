import json
from pathlib import Path
from check_copy import findings
spec=json.loads(Path(__file__).with_name("copy.json").read_text(encoding="utf8"))
assert list(findings(spec["rows"],spec["terms"]))==[("P2","动态参数不一致"),("P3","术语待复核")]
assert list(findings([{"id":"X","zh":"{a}{a}","en":"{a}"}],{}))==[("X","动态参数不一致")]
print("PASS: four bilingual screens, missing variable and terminology drift identified; reordered parameters accepted")
