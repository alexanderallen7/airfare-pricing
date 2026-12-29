"""The website: every page builds from the registry, no result is typed in by hand, and the plain-writing rules hold."""
import json
import re

import pytest

from fares import cli, site
from fares.results import SLOT, Results, fill

NUMBER = re.compile(r"[+-]?\$\d[\d,.]*|\d[\d,.]*%|\d+,\d{3}|\d+\.\d+")
# Settings and definitions, which are not results.
FIXED = {"index": set(), "forecasts": {"95%"}, "routes": set(), "review": {"$15", "$30"}, "three-routes": {"$1,000", "$58", "$59", "$60", "1%", "10%", "40%"}, "rivals": {"95%"}, "simulator": {"$10", "1%", "2,000", "20,000"}, "planner": {"$5", "80%", "5%", "40%"}, "methods": {"1%"}}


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


def test_no_two_things_on_a_page_share_an_id(built):
    """A chart finds its numbers by id, so a section with the same one leaves it blank."""
    for page in built.glob("*.html"):
        ids = re.findall(r'\sid="([^"]+)"', page.read_text(encoding="utf-8"))
        assert len(ids) == len(set(ids)), page.name
        for name in re.findall(r'data-spec="([^"]+)"', page.read_text(encoding="utf-8")):
            assert f'<script type="application/json" id="{name}">' in page.read_text(encoding="utf-8")


def test_each_route_is_worked_through_in_under_200_words(built):
    page = (built / "three-routes.html").read_text(encoding="utf-8")
    parts = re.findall(r'<section class="case".*?</dl>', page, re.S)
    assert len(parts) == 3
    for p in parts:
        assert len(re.sub(r"<[^>]+>", " ", p).split()) < 200
        assert re.findall(r"<dt>(.*?)</dt>", p) == ["The numbers", "Rivals", "Likely reasons", "What I can't see", "Check next", "What I'd do"]
    for page in ("index", "review"):
        assert 'href="three-routes.html"' in (built / f"{page}.html").read_text(encoding="utf-8").split("<main", 1)[1]


def test_the_review_opens_on_dollars_with_percent_second(built):
    page = (built / "review.html").read_text(encoding="utf-8")
    assert page.index('id="by-dollars" aria-pressed="true"') < page.index('id="by-percent" aria-pressed="false"')
    rows = [(d, p, bool(h)) for p, d, h in re.findall(r'<tr role="row" data-a="\w+" data-p="(\d*)" data-d="(\d*)"( hidden)?>', page)]
    assert [int(d) for d, _, hidden in rows if not hidden] == list(range(100)) and all(hidden == (d == "") for d, _, hidden in rows)      # the order without any script, too
    assert sum(p != "" for _, p, _ in rows) == 275


def test_the_pacific_islands_have_their_own_names(built):
    city = json.loads((built / "data" / "routes.json").read_text(encoding="utf-8"))["places"]
    assert (city["GUM"], city["PPG"], city["SPN"]) == ("Guam", "Pago Pago, American Samoa", "Saipan, Northern Mariana Islands")
    assert not [c for c in city.values() if c.endswith(", TT")]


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


def test_small_dollar_gaps_are_not_shown_as_zero():
    assert [site.signed_dollars(v) for v in (18_732_000, -41_300, 94_999, 95_000)] == ["+$18.7 million", "-$41,000", "+$95,000", "+$0.1 million"]


def test_the_review_page_and_the_registry_round_the_same_way(built):
    r, page = Results.load(), (built / "review.html").read_text(encoding="utf-8")
    for a in ("AA", "UA", "DL", "WN", "B6", "G4"):
        x, y = r.entries[f"review.{a}.first.route"]["value"].split("-")
        row = next(t for t in re.findall(r"<tr role=.*?</tr>", page) if f"#{x}-{y}" in t and f'data-a="{a}"' in t)
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row)
        assert cells[2:5] == [r.text(f"review.{a}.first.{k}") for k in ("fare", "normal", "gap")]
        assert cells[5].replace("new", "none") == r.text(f"review.{a}.first.year_ago")


def test_a_number_that_failed_the_check_before_has_a_star(built):
    r, page = Results.load(), (built / "rivals.html").read_text(encoding="utf-8")
    for k in ("spirit", "spirit_route"):
        for w in ("late", "middle", "early"):
            star = "" if r.entries[f"rivals.{k}.{w}.earlier.together"]["value"] else "*"
            assert f"<td>{r.text(f'rivals.{k}.{w}')}{star}</td>" in page
