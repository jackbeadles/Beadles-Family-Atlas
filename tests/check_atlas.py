"""Offline consistency checks for the single-file GitHub Pages atlas."""

import base64
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def load_atlas():
    page = (Path(__file__).resolve().parents[1] / "index.html").read_text("utf-8")
    marker = '<script id="payload" type="application/json">'
    require(page.count(marker) == 1, "Expected a single atlas payload")
    raw = page.split(marker, 1)[1].split("</script>", 1)[0]
    return json.loads(raw, object_pairs_hook=unique_keys)


def check_people(data):
    people = {p["id"]: p for p in data["ps"]}
    require(len(people) == len(data["ps"]), "Duplicate person ID")
    start = data.get("start")
    require(start in people, "Missing initial focus")
    sides = people[start]["parents"]
    require(len(sides) == 2 and all(sides) and len(set(sides)) == 2,
            "The circle needs two distinct family sides")
    for parent in sides:
        link = data["links"].get(f"{start}|{parent}", {})
        require(link.get("status") in (1, 2), "Both sides must appear in supported paths")
    sources = range(len(data["sources"]))
    docs = data["docs"]
    for pid, p in people.items():
        require(len(p["parents"]) == 2, f"Invalid parent slots for {pid}")
        for key in ("parents", "siblings", "spouses"):
            ids = [other for other in p.get(key, []) if other]
            require(len(ids) == len(set(ids)), f"Repeated {key} link on {pid}")
            for other in p.get(key, []):
                if key == "parents" and other == "":
                    continue
                require(other in people and other != pid, f"Bad {key} reference on {pid}")
                if key in ("spouses", "siblings"):
                    require(pid in people[other].get(key, []), f"One-way {key} link on {pid}")
        for code in p["docs"]:
            require(code in docs and int(pid) in docs[code]["ids"], f"Bad document link on {pid}")
        for index in p["issues"]:
            require(index in range(len(data["issues"])) and int(pid) in data["issues"][index][0],
                    f"Bad research question on {pid}")
        for refs in [p["sources"], *(event[4] for event in p["ev"])]:
            require(all(ref in sources for ref in refs), f"Bad collection reference on {pid}")

    visited = set()

    def visit(pid, path):
        require(pid not in path, f"Ancestry cycle at {pid}")
        if pid not in visited:
            for parent in people[pid]["parents"]:
                if parent:
                    visit(parent, path | {pid})
            visited.add(pid)

    for pid in people:
        visit(pid, set())
    for edge, link in data["links"].items():
        child, parent = edge.split("|")
        require(parent in people[child]["parents"] and parent in people, f"Stale link {edge}")
        require(link["status"] in range(5), f"Unknown evidence level on {edge}")
        require(set(link["docs"]) <= docs.keys(), f"Missing link citation on {edge}")
        if link["status"] in (1, 2, 3):
            require(link["docs"] and link["note"].strip(), f"Unsupported rating on {edge}")
    return people


def check_households(data, people):
    # A review covers the union of children across the adults, including half-siblings.
    # The individual parent links are still the only source of parentage.
    adults, children = set(), set()
    for review in data["households"]:
        parents, kids = set(review["parents"]), set(review["children"])
        require(parents and parents <= people.keys(), f"Missing parent in {parents}")
        require(kids and kids <= people.keys(), f"Missing child in {parents}")
        require(len(kids) == len(review["children"]) and len(parents) == len(review["parents"]),
                f"Duplicate household member in {parents}")
        require(not (parents & kids or parents & adults or kids & children),
                f"Overlapping household reviews for {parents}")
        adults.update(parents)
        children.update(kids)
        linked = {pid for pid, p in people.items() if parents.intersection(p["parents"])}
        require(linked == kids, f"Check children in {parents}: {linked ^ kids}")
        refs = review["docs"]
        require(review["note"].strip() and refs and set(refs) <= data["docs"].keys(),
                f"Missing family evidence for {parents}")
        for child in kids:
            require(any(f"{child}|{parent}" in data["links"] for parent in parents),
                    f"No rated link for {child} in {parents}")


def check_sources(data, people):
    docs = data["docs"]
    for code, doc in docs.items():
        require(doc["cite"].strip(), f"Missing citation on {code}")
        for pid in doc["ids"]:
            require(code in people[str(pid)]["docs"], f"Unlinked person on {code}")
        require(set(doc["images"]) <= data["imgs"].keys(), f"Missing excerpt on {code}")
    for index, (ids, _, _, refs) in enumerate(data["issues"]):
        require(set(refs.split()) <= docs.keys(), f"Missing citation on question {index}")
        for pid in ids:
            require(index in people[str(pid)]["issues"], f"Unlinked question {index}")
    stories, sketches, leads = data["stories"], data["sketches"], data["leads"]
    require(sketches.keys() == leads.keys(), "Each tentative sketch needs its own research lead")
    require(stories.keys().isdisjoint(sketches), "Profile has both a story and a tentative sketch")
    require(stories.keys() | sketches.keys() == people.keys(), "Missing or extra profile narrative")
    for pid, (title, text, *refs) in {**stories, **sketches}.items():
        require(title.strip() and text.strip(), f"Empty narrative on {pid}")
        if pid in sketches:
            require(not refs and people[pid]["key"] and leads[pid].strip(),
                    f"Invalid family file lead on {pid}")
        else:
            require(refs and set(refs) <= docs.keys(), f"Missing story citation on {pid}")
            require(len(set(refs)) == len(refs), f"Repeated story citation on {pid}")
    for name, codes in data["routes"].items():
        require(set(codes) <= docs.keys(), f"Missing route source for {name}")
    for key in data["sheets"]:
        require(key in docs or (key.endswith("b") and key[:-1] in docs),
                f"Unknown census sheet {key}")
    for collection in ("imgs", "sheets"):
        for key, encoded in data[collection].items():
            jpg = base64.b64decode(encoded, validate=True)
            require(jpg.startswith(b"\xff\xd8") and jpg.endswith(b"\xff\xd9"),
                    f"Invalid JPEG boundaries on {key}")


if __name__ == "__main__":
    atlas = load_atlas()
    profiles = check_people(atlas)
    check_households(atlas, profiles)
    check_sources(atlas, profiles)
    for key in ("ps", "links", "docs", "issues", "stories", "sketches", "leads", "sheets", "imgs"):
        print(key, len(atlas[key]))
    print("Atlas consistency checks passed")
