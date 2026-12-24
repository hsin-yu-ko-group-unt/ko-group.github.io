#!/usr/bin/env python3
"""Generate _data/publications.json from the group's public Zotero library.

Uses only the Python standard library. Run from anywhere:

    python3 scripts/sync_publications.py [--report report.md]

Nothing is written if Zotero is unreachable or returns suspiciously few papers.
Highlights, images and press links live in _data/publication_extras.yml.
"""
import argparse
import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

GROUP = "5371872"  # https://www.zotero.org/groups/5371872/ko-research_public
API = f"https://api.zotero.org/groups/{GROUP}/items/top"
DATA = pathlib.Path(__file__).resolve().parent.parent / "_data"
OUT = DATA / "publications.json"
EXTRAS = DATA / "publication_extras.yml"
TEAM = DATA / "team_members.yml"
PAPER_TYPES = {"journalArticle", "preprint", "conferencePaper", "bookSection", "book", "thesis"}
MAX_LOST = 3  # refuse to drop more papers than this in one run

# Names and journals that Zotero records inconsistently.
AUTHOR_FIXES = {
    "RA DiStasio": "RA DiStasio Jr",
    "MFC Andrade": "MF Calegari Andrade",
    "TE Gartner": "TE Gartner III",
}
JOURNAL_FIXES = {"Nat Catal": "Nat. Catal."}

DOI = r"10\.\d{4,9}/[^\s\"<>]+"
FORMULA = re.compile(r"(?<![A-Za-z0-9])(TiO2|SiO2|CO2|SO2|NO2|H2O|H2|N2|O2|NH3|CH4)(?![A-Za-z0-9])")


def fetch(url):
    request = urllib.request.Request(url, headers={"Zotero-API-Version": "3", "User-Agent": "publication-sync"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response), response.headers
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                raise
            failure = error
        except (OSError, ValueError) as error:
            failure = error
        time.sleep(2 * (attempt + 1))
    raise failure


def fetch_items():
    items, total = [], None
    while total is None or len(items) < total:
        page, headers = fetch(f"{API}?format=json&limit=100&start={len(items)}")
        total = int(headers["Total-Results"])
        if not page:
            break
        items += page
    if len(items) != total:
        sys.exit(f"Zotero returned {len(items)} of {total} items; nothing written.")
    return items


def clean(text):
    """Escape HTML, keeping only simple sub/superscript and italic tags."""
    text = html.escape(html.unescape((text or "").strip()), quote=False)
    text = re.sub(r"&lt;(/?(?:sub|sup|i))&gt;", r"<\1>", text)
    return re.sub(r"([\\`*_\[\]{}|])", lambda m: f"&#{ord(m[1])};", text)


def format_title(title):
    return FORMULA.sub(lambda m: re.sub(r"(\d)", r"<sub>\1</sub>", m[1]), clean(title))


def name_key(first, last):
    """First given name and surname, so that people who share initials are not confused."""
    given = re.split(r"[\s.\-\u2010-\u2015]+", first.strip())[0]
    return given.lower(), last.strip().lower()


def load_members():
    """Everyone in team_members.yml, alumni included."""
    members = set()
    for name in re.findall(r"^- name:\s*(.+?)\s*$", TEAM.read_text("utf-8"), re.M):
        words = re.sub(r"^(Dr|Prof)\.\s+", "", name.strip("\"'")).split()
        # The surname may be more than one word, as in "Rodriguez Mercado".
        members.update(name_key(words[0], " ".join(words[i:])) for i in range(1, len(words)))
    return members


MEMBERS = load_members()


def format_author(creator):
    if creator.get("name"):
        return clean(creator["name"])
    first = creator.get("firstName", "")
    initials = "".join(word[0].upper() for word in re.split(r"[\s.\-\u2010-\u2015]+", first) if word)
    last = creator.get("lastName", "").replace("Jr.", "Jr")
    name = f"{initials} {last}".strip()
    name = AUTHOR_FIXES.get(name, name)
    if last == "Ko" and initials.startswith("HY"):
        return f'<strong class="group-member">{clean(name)}</strong>'
    if name_key(first, last) in MEMBERS:
        return f'<span class="group-member">{clean(name)}</span>'
    return clean(name)


def doi_is_dead(doi):
    try:
        fetch("https://doi.org/api/handles/" + urllib.parse.quote(doi))
    except urllib.error.HTTPError as error:
        return error.code == 404
    except (OSError, ValueError):
        pass  # doi.org trouble is not evidence of a bad DOI
    return False


def find_resources(extra, title, warnings):
    """Read 'Data: <DOI>' and 'Code: <DOI>' lines from Zotero's Extra field."""
    found = []
    for line in (extra or "").splitlines():
        label = re.match(r"\s*(data|code)\s*:", line, re.I)
        if not label:
            continue
        match = re.fullmatch(rf"\s*(?:https?://(?:dx\.)?doi\.org/)?({DOI})\s*", line[label.end():])
        if not match:
            warnings.append(f"{title}: could not read a DOI from `{line.strip()}`")
        elif doi_is_dead(match[1]):
            warnings.append(f"{title}: {match[1]} does not resolve, so its link was left out")
        else:
            found.append({"label": label[1].capitalize(), "url": doi_url(match[1])})
    return found


def doi_url(doi):
    return "https://doi.org/" + urllib.parse.quote(doi, safe="/:;().-_")


def convert(item, warnings):
    data = item["data"]
    title = data.get("title", "").strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", (data.get("DOI") or "").strip())
    if not re.fullmatch(DOI, doi):
        doi = ""
    url = doi_url(doi) if doi else data.get("url", "")
    if not re.match(r"https?://", url):
        warnings.append(f"{title}: no DOI or web address")
        url = ""

    date = item.get("meta", {}).get("parsedDate", "")
    arxiv = re.search(r"arxiv\.(\d\d)(\d\d)\.(\d{4,5})", doi, re.I)
    if arxiv:
        # The arXiv number gives the first posting date; Zotero's date follows revisions.
        date = f"20{arxiv[1]}-{arxiv[2]}"
        venue = f"arXiv:{arxiv[1]}{arxiv[2]}.{arxiv[3]}"
    else:
        venue = data.get("journalAbbreviation") or data.get("publicationTitle") or data.get("repository") \
            or data.get("proceedingsTitle") or data.get("bookTitle") or data.get("university") or data.get("publisher") or ""
        venue = clean(JOURNAL_FIXES.get(venue, venue))
        page = re.split(r"[-\u2010-\u2015\u2212]", data.get("pages") or "")[0].strip()
        place = ", ".join(clean(part) for part in (data.get("volume"), page) if part)
        venue = f"{venue} {place}".strip()
        if data["itemType"] == "thesis":
            venue = f"{clean(data.get('thesisType')) or 'Thesis'}, {venue}"
    year = date[:4]
    if not re.fullmatch(r"\d{4}", year):
        warnings.append(f"{title}: no usable date")
        year = "Undated"

    return {
        "doi": doi.lower(),
        "title": format_title(title),
        "authors": ", ".join(format_author(c) for c in data.get("creators", []) if c["creatorType"] == "author"),
        "year": year,
        "date": date,
        "url": url,
        "display": f"{venue} ({year})",
        "resources": find_resources(data.get("extra"), title, warnings),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--report", type=pathlib.Path, help="write a Markdown summary here")
    args = parser.parse_args()

    warnings, papers = [], []
    for item in fetch_items():
        kind = item["data"]["itemType"]
        if kind in PAPER_TYPES:
            papers.append(convert(item, warnings))
        elif kind not in ("note", "attachment"):
            warnings.append(f"{item['data'].get('title')}: skipped because it is a {kind}, not a paper")
    papers.sort(key=lambda p: p["title"])
    papers.sort(key=lambda p: p["date"], reverse=True)

    old = json.loads(OUT.read_text("utf-8")) if OUT.exists() else []
    if not papers or len(papers) < len(old) - MAX_LOST:
        sys.exit(f"Only {len(papers)} papers found (previously {len(old)}); nothing written.")

    titles = {}
    for paper in papers:
        if "<strong" not in paper["authors"]:
            warnings.append(f"{paper['title']}: HY Ko is not among the authors")
        key = re.sub(r"\W", "", paper["title"].lower())
        if key in titles:
            warnings.append(f"{paper['title']}: listed twice (preprint and published version?)")
        titles[key] = True
    known = {paper["doi"] for paper in papers}
    for doi in re.findall(r'^"?(10\.[^"\s]+?)"?:', EXTRAS.read_text("utf-8"), re.M):
        if doi not in known:
            warnings.append(f"publication_extras.yml mentions {doi}, which is not in Zotero")

    OUT.write_text(json.dumps(papers, indent=2, ensure_ascii=False) + "\n", "utf-8")

    key = lambda p: p["doi"] or p["title"]
    before, after = {key(p): p for p in old}, {key(p): p for p in papers}
    lines = []
    for heading, names in (
        ("Added", [after[k]["title"] for k in after if k not in before]),
        ("Removed", [before[k]["title"] for k in before if k not in after]),
        ("Changed", [after[k]["title"] for k in after if k in before and after[k] != before[k]]),
        ("Please check", warnings),
    ):
        if names:
            lines += [f"### {heading}", *(f"- {name}" for name in names), ""]
    report = "\n".join(lines) or "No changes.\n"
    if args.report:
        args.report.write_text(report, "utf-8")
    print(f"{len(papers)} papers\n{report}")


if __name__ == "__main__":
    main()
