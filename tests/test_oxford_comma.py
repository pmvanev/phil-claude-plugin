"""The Oxford comma, as a house rule each writing surface states in its own words.

Wound (issue 120, 2026-12-02): a LaTeX technical volume drafted with these skills reached review with
58 lists missing the comma before the final *and* or *or*, and nothing flagged one. `rules/writing.md`
named the comma only inside its Strunk & White summary; `eos` and `red-team-prose` never mentioned it;
`humanize-technical-prose` read a comma style kept every time as voice, not a slip.

Each test quotes the sentence that carries the rule, so deleting that sentence turns it red.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WRITING = REPO / "rules" / "writing.md"
EOS = REPO / "skills" / "eos" / "SKILL.md"
RED_TEAM = REPO / "skills" / "red-team-prose" / "SKILL.md"
HUMANIZE = REPO / "skills" / "humanize-technical-prose" / "SKILL.md"
BUILD = REPO / "skills" / "humanize-technical-prose" / "references" / "build-profile.md"


def _flat(text):
    return " ".join(text.split())


def _section(path, heading):
    """The flattened body under `heading`, up to the next heading of the same or a higher level."""
    text = path.read_text()
    level = heading.split(" ", 1)[0]
    assert f"\n{heading}" in text, f"{path.name} has no {heading!r}"
    body = text.split(f"\n{heading}", 1)[1]
    stop = re.search(r"\n#{1," + str(len(level)) + r"} ", body)
    return _flat(body[: stop.start()] if stop else body)


# --- rules/writing.md (E6) ---

def test_writing_states_the_oxford_comma_as_a_house_rule_outside_the_strunk_summary():
    house = _section(WRITING, "## House Rules")
    assert "A list of three or more items takes a comma before the final *and* or *or*" in house
    text = WRITING.read_text()
    assert text.index("## House Rules") < text.index("## Strunk & White")


def test_writing_says_no_document_style_overrides_the_oxford_comma():
    assert "whatever comma style the document keeps elsewhere" in _section(WRITING, "## House Rules")


def test_the_quick_reference_checklist_asks_for_the_oxford_comma():
    checklist = _section(WRITING, "### Quick Reference Checklist")
    assert "- [ ] Does every list of three or more items take a comma before its final *and* or *or*?" \
        in checklist


# --- phil:eos (E1, E3, E7) ---

def test_eos_flags_every_series_missing_the_comma_and_adds_it():
    rule = _section(EOS, "### 11. Oxford Comma")
    assert "Flag every series of three or more items that lacks a comma before its final *and* or *or*, " \
           "and add the comma." in rule


def test_eos_holds_the_oxford_comma_against_a_document_that_drops_it_every_time():
    rule = _section(EOS, "### 11. Oxford Comma")
    assert "The rule holds even where the document drops the comma every time" in rule
    assert "Add a missing Oxford comma whatever the house style, voice, or tone (rule 11)." in _section(EOS, "## Safety")


def test_eos_leaves_pairs_semicolon_series_code_and_quoted_examples_alone():
    rule = _section(EOS, "### 11. Oxford Comma")
    assert "Leave alone a pair (*A and B*), a series whose items semicolons separate, code, " \
           "and a span quoted as an example of bad prose." in rule


def test_eos_counts_an_item_joined_inside_by_and_or_or_as_one_item():
    rule = _section(EOS, "### 11. Oxford Comma")
    assert "Count an item joined inside by *and* or *or*, such as *sales and marketing*, as one item" in rule


def test_eos_flags_a_series_in_a_heading_but_leaves_its_edit_to_the_author():
    rule = _section(EOS, "### 11. Oxford Comma")
    assert "Flag a series in a heading, but leave its edit to the author: Safety keeps headings." in rule


# --- phil:red-team-prose (E2, E3, E7) ---

def test_red_team_reports_a_missing_oxford_comma_as_an_auto_applicable_clarity_finding():
    clarity = _section(RED_TEAM, "## Step 3: Run the Clarity Pass")
    assert "A series of three or more items that lacks a comma before its final *and* or *or* is a " \
           "`[clarity]` finding under `eos` rule 11, `[auto-applicable]` everywhere but a heading" in clarity


def test_red_team_assigns_the_oxford_comma_to_eos_in_the_overlap_table():
    assert "| A series of three or more items missing its comma before the final *and* or *or* | " \
           "`eos` (Oxford comma) |" in RED_TEAM.read_text()


def test_red_team_step_6_adds_the_comma_on_approval():
    step6 = _section(RED_TEAM, "## Step 6: Offer to Apply — Approval Gate")
    assert "which adds the comma each Oxford-comma finding names" in step6


def test_red_team_house_style_never_covers_a_missing_oxford_comma():
    assert "The clarity pass flags every missing Oxford comma, whatever the house style" in _section(RED_TEAM, "## Safety")


def test_red_team_flags_no_pair_semicolon_series_or_code():
    clarity = _section(RED_TEAM, "## Step 3: Run the Clarity Pass")
    assert "A pair, a series whose items semicolons separate, and code are never Oxford-comma findings." \
        in clarity


# --- phil:humanize-technical-prose (E4, E5) ---

def _humanize_intro():
    return _flat(HUMANIZE.read_text().split("## Parse the Argument", 1)[0])


def test_humanize_no_pass_removes_the_oxford_comma_and_a_series_a_pass_builds_takes_one():
    assert "**The Oxford comma holds.** Every pass keeps the comma before the final *and* or *or* of a " \
           "series of three or more items, and puts one in every series it builds, whatever comma style the " \
           "profile's samples keep." in _humanize_intro()


def test_humanize_leaves_a_series_the_draft_already_holds_to_eos():
    assert "A series the draft already holds keeps its commas as they are; `phil:eos` adds a missing one." \
        in _humanize_intro()


def test_humanize_voice_pass_join_or_reorder_that_builds_a_series_adds_the_comma():
    reword = _section(HUMANIZE, "### 4b. Reword")
    assert "A join or a reorder that builds a series of three or more items puts a comma before its " \
           "final *and* or *or*." in reword


def test_humanize_profile_build_reads_a_dropped_oxford_comma_as_no_part_of_the_voice():
    tally = _section(BUILD, "## B3. Tally the slips")
    assert "Leave a dropped Oxford comma out of the tally, even in samples that drop it every time: " \
           "it is neither a slip nor part of the voice." in tally


def test_the_slip_vocabulary_excludes_a_missing_oxford_comma_even_as_punctuation():
    vocabulary = _section(HUMANIZE, "## Slip Vocabulary")
    assert "| substitution | punctuation or case | a mark or capital the document's own style would not " \
           "have, never a dropped Oxford comma |" in vocabulary
    assert "A missing Oxford comma is no slip of any kind, `punctuation or case` included: Step 6 keeps " \
           "every Oxford comma, and the profile build leaves a missing one out of its tally." in vocabulary
