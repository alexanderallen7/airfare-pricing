"""The website: every page builds from the registry, no result is typed in by hand, and the plain-writing rules hold."""
import json
import re

import pytest

from fares import cli, site
from fares.results import SLOT, Results, fill

NUMBER = re.compile(r"[+-]?\$\d[\d,.]*|\d[\d,.]*%|\d+,\d{3}|\d+\.\d+")
# Settings and definitions, which are not results.
FIXED = {"index": set(), "forecasts": set(), "routes": set(), "review": set(), "rivals": {"95%"}, "simulator": {"$10", "1%", "2,000", "20,000"}, "planner": {"$5", "80%", "5%", "40%"}, "methods": {"1%"}}


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("site") / "_site"
    site.build(out)
    return out


@pytest.mark.parametrize("name", [p for p, _ in site.PAGES])
def test_no_result_is_typed_into_a_page(name):
    text = (site.SOURCE / "pages" / f"{name}.html").read_text(encoding="utf-8")
    text = re.sub(r"<[^>]+>", " ", site.BLOCK.sub("", SLOT.sub("", text)))
    assert set(m.rstrip(".,") for m in NUMBER.findall(text)) <= FIXED[name]


@pytest.mark.parametrize("name", [p for p, _ in site.PAGES])
def test_a_page_opens_with_two_sentences_and_sources_its_charts(built, name):
    text = (built / f"{name}.html").read_text(encoding="utf-8")
    assert text.count("<h1") == 1 and "{{" not in text and "[[" not in text
    assert "—" not in text and "goug" not in text.lower()
    short = re.search(r'<p class="short"><b>In short\.</b>(.*?)</p>', text, re.S)[1]
    plain = re.sub(r"U\.S\.", "US", re.sub(r"<[^>]+>", "", short))
    assert len(re.findall(r"\.(?=\s|$)", plain.strip())) == 2, plain
    for figure in re.findall(r"<figure>.*?</figure>", text, re.S):
        assert 'class="source"' in figure
    for spec in re.findall(r'<script type="application/json" id="[^"]+">(.*?)</script>', text, re.S):
        json.loads(spec)


def test_every_link_inside_the_site_leads_somewhere(built):
    for page in built.glob("*.html"):
        for link in re.findall(r'(?:href|src)="([^"]+)"', page.read_text(encoding="utf-8")):
            if not link.startswith(("http", "#")):
                assert (built / link.split("#")[0]).exists(), f"{page.name} links to {link}"


def test_a_sentence_and_its_number_have_to_agree():
    r = Results()
    r.add("up", 0.045, "+4.5%", "t")
    r.add("down", -0.045, "-4.5%", "t")
    r.add("flat", 0.0, "0.0%", "t")
    assert fill("{{ up up }} {{ down down }} {{ up }}", r) == "4.5% 4.5% +4.5%"
    for wrong in ("{{ down up }}", "{{ up down }}", "{{ up flat }}"):
        with pytest.raises(ValueError):
            fill(wrong, r)


def test_a_claim_in_words_stops_the_build_when_the_numbers_turn():
    r = Results.load()
    site.check_claims(r)
    r.entries["rivals.new_entry.late.clear"]["value"] = False
    with pytest.raises(ValueError, match="airline arrived"):
        site.check_claims(r)


def test_the_routes_file_has_nothing_built_on_a_few_tickets(built):
    d = json.loads((built / "data" / "routes.json").read_text(encoding="utf-8"))
    assert len(d["months"]) == len(set(d["months"])) and len(d["routes"]) > 3000
    for r in d["routes"].values():
        for x in r["x"].values():
            assert len(x["f"]) == 3 and all(len(w) == len(d["months"]) for w in x["f"])


def test_the_command_line_lists_every_command():
    listed = set(re.findall(r"^  ([a-z]+) ", cli.__doc__, re.M))
    assert {"update", "site", "routes", "results", "check"} <= listed
