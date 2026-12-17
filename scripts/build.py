"""Build the postcode lookup from a BIG release, postal snapshot, and reviewed rows."""

import argparse
import collections
import csv
import json
import re
import unicodedata
import zipfile
from pathlib import Path


def normalize(value):
    text = unicodedata.normalize("NFKC", value or "").casefold()
    return " ".join(re.sub(r"[^\w]+", " ", text).split())


def locality(province, regency, city, subdistrict, village):
    province = normalize(province)
    province = {
        "daerah khusus ibukota jakarta": "dki jakarta",
        "daerah khusus jakarta": "dki jakarta",
        "di yogyakarta": "daerah istimewa yogyakarta",
    }.get(province, province)
    regency = re.sub(r"^(?:(?:kab|kabupaten|kota|adm|administrasi) )+", "", normalize(regency))
    return province, regency, city, normalize(subdistrict), normalize(village)


def build(catalog, boundaries, directory, review, output):
    release = json.loads(catalog.read_text(encoding="utf-8"))
    if release["release_tag"] != "v2026.06":
        raise ValueError("Expected boundary release v2026.06")
    provinces = {p["KDPPUM"]: p["WADMPR"] for p in release["provinces"]}
    with directory.open(encoding="utf-8-sig", newline="") as stream:
        postcodes = collections.defaultdict(set)
        for row in csv.DictReader(stream):
            regency = row["Kota / Kabupaten"]
            key = locality(
                row["Provinsi"], regency, normalize(regency).startswith("kota "),
                row["Kecamatan"], row["Desa / Kelurahan"],
            )
            if re.fullmatch(r"[0-9]{5}", row["Kodepos"]):
                postcodes[key].add(row["Kodepos"])

    with review.open(encoding="utf-8", newline="") as stream:
        reviewed = list(csv.DictReader(stream))
    overrides = {row["KDEPUM"]: row for row in reviewed}
    if len(overrides) != len(reviewed):
        raise ValueError("Repeated KDEPUM in audit")

    result = {}
    with zipfile.ZipFile(boundaries) as archive:
        for member in archive.namelist():
            if not member.startswith("05-villages/") or not member.endswith(".geojson"):
                continue
            with archive.open(member) as stream:
                for feature in json.load(stream)["features"]:
                    p = feature["properties"]
                    code = p.get("KDEPUM")
                    if not code:
                        continue
                    province_code, regency_code, *_ = code.split(".")
                    names = provinces[province_code], p["WADMKK"], p["WADMKC"], p["WADMKD"]
                    if code in overrides:
                        row = overrides[code]
                        postcode, source = row["postcode"], row["postcode_source"]
                    else:
                        key = locality(*names[:2], int(regency_code) >= 71, *names[2:])
                        values = postcodes.get(key, set())
                        if len(values) != 1:
                            raise ValueError(f"{code} requires a reviewed postcode")
                        postcode, = values
                        source = "pos_indonesia_exact"
                    record = {"KDEPUM": code, **dict(zip(
                        ("province", "regency", "subdistrict", "village"), names
                    )), "postcode": postcode or None, "postcode_source": source}
                    if code in result and result[code] != record:
                        raise ValueError(f"Conflicting boundary records for {code}")
                    result[code] = record

    counts = collections.Counter(row["postcode_source"] for row in result.values())
    if len(result) != 83_529 or not overrides.keys() <= result.keys() or counts["pos_indonesia_exact"] != 79_045:
        raise ValueError("Village counts differ from the audited release")
    rows = [result[code] for code in sorted(result)]
    output.mkdir(parents=True, exist_ok=True)
    with (output / "kodepos.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    lookup = {
        row["KDEPUM"]: {key: row[key] for key in ("postcode", "postcode_source")}
        for row in rows
    }
    (output / "kodepos.json").write_text(
        json.dumps(lookup, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8"
    )
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("catalog", "boundaries", "directory"):
        parser.add_argument(field, type=Path)
    parser.add_argument("--review", type=Path, default=root / "audit/kodepos-formatting-review.csv")
    parser.add_argument("--output", type=Path, default=root / "data")
    args = parser.parse_args()
    build(args.catalog, args.boundaries, args.directory, args.review, args.output)
