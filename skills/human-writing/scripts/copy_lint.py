"""Deterministic lint for the tells that make short copy read as AI-written (the human-writing skill).

Standard library only. The rules live in ``patterns.json`` beside this file: ``block`` rules are high-precision
tells worth a rewrite, ``score`` rules are fuzzy signals that only count toward the slop score. English (``en``)
and Turkish (``tr``) have phrase lists; the structural checks run in any language, and a language without phrase
lists gets only those. Paid ads (``--ad``) add their own rules and drop the ones that punish how real ads are laid out.

A habit the writer's own samples show is not a tell for that writer: pass ``--samples`` (or ``allow`` from
:func:`voice_habits`) and every rule the samples trigger is skipped.

Usage::

    python3 copy_lint.py post.txt --lang en
    python3 copy_lint.py - --lang tr --samples my_posts.txt < draft.txt
    python3 copy_lint.py post.txt --lang en --json
    python3 copy_lint.py ad.txt --lang tr --ad              # ad body or on-visual text
    python3 copy_lint.py headline.txt --lang tr --headline  # an ad headline

Exit status: 1 when a blocking tell is found, else 0.

POPJAM vendors this file byte for byte as ``backend/popjam/utils/copy_lint/engine.py`` (with ``patterns.json``):
edit the skill first, then copy both files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

PATTERNS_PATH = Path(__file__).with_name("patterns.json")

BLOCK = "block"
SCORE = "score"
# The one channel with rules of its own: paid ads and the words on their visuals.
AD = "ad"
# How much each finding weighs in the slop score (tells per 100 words).
WEIGHTS = {BLOCK: 3.0, SCORE: 1.0}
# A rule reports at most this many distinct matches.
MAX_MATCHES_PER_RULE = 3

_WORD = re.compile(r"[^\W\d_]+(?:['-][^\W\d_]+)*", re.UNICODE)
_SENTENCE_END = re.compile(r"[.!?…]+(?:\s|$)")
_LIST_ITEM = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s")
_EMOJI_START = re.compile(
    r"^\s*(?:[\u2190-\u21ff\u2300-\u23ff\u2600-\u27bf\u2b00-\u2bff\U0001f000-\U0001faff]|[0-9#*]\ufe0f?\u20e3)"
)
_TAG_LINE = re.compile(r"^(?:\s*[#@][^\s#@]+)+\s*$")


@dataclass(frozen=True)
class Rule:
    id: str
    lang: str
    level: str
    kind: str
    why: str
    fix: str
    pattern: re.Pattern[str] | None = None
    scope: str = "any"
    min_count: int = 1
    plain_text_only: bool = False
    channel: str | None = None
    skip_channels: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Finding:
    rule: str
    level: str
    match: str
    why: str
    fix: str

    @property
    def blocking(self) -> bool:
        return self.level == BLOCK


def base_language(lang: str | None) -> str | None:
    """``en-US`` -> ``en``; empty -> ``None``."""
    if not lang:
        return None
    return lang.strip().split("-")[0].split("_")[0].lower() or None


def fold(text: str, lang: str | None = None) -> str:
    """Lower-case ``text`` keeping every character at its index, so a match's span slices the original.

    Turkish dotted and dotless I fold the Turkish way; curly apostrophes become straight ones.
    """
    text = text.replace("İ", "i").replace("I", "ı" if lang == "tr" else "i")
    text = text.replace("’", "'").replace("‘", "'")
    return "".join(lower if len(lower := ch.lower()) == 1 else ch for ch in text)


def _phrase_regex(phrases: Sequence[str], *, prefix: bool) -> re.Pattern[str]:
    parts: list[str] = []
    for phrase in sorted({p.strip().lower() for p in phrases if p.strip()}, key=len, reverse=True):
        body = re.escape(phrase)
        start = r"(?<!\w)" if phrase[0].isalnum() else ""
        end = "" if prefix or not phrase[-1].isalnum() else r"(?!\w)"
        parts.append(f"{start}{body}{end}")
    return re.compile("|".join(parts), re.MULTILINE)


def _rule(raw: dict[str, Any]) -> Rule:
    kind = str(raw["kind"])
    pattern: re.Pattern[str] | None = None
    if kind == "phrases":
        pattern = _phrase_regex([str(p) for p in raw["phrases"]], prefix=bool(raw.get("prefix", False)))
    elif kind == "regex":
        pattern = re.compile(str(raw["pattern"]), re.MULTILINE)
    return Rule(
        id=str(raw["id"]),
        lang=str(raw.get("lang", "*")),
        level=str(raw["level"]),
        kind=kind,
        why=str(raw["why"]),
        fix=str(raw["fix"]),
        pattern=pattern,
        scope=str(raw.get("scope", "any")),
        min_count=int(raw.get("min_count", 1)),
        plain_text_only=bool(raw.get("plain_text_only", False)),
        channel=raw.get("channel"),
        skip_channels=frozenset(raw.get("skip_channels", ())),
    )


@lru_cache(maxsize=4)
def load_rules(path: str = str(PATTERNS_PATH)) -> tuple[Rule, ...]:
    """The rules of ``patterns.json`` (cached)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return tuple(_rule(raw) for raw in data["rules"])


def _paragraphs(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def _last_paragraph_start(text: str) -> int:
    """Where the closing paragraph starts: after the last blank line, else the last line."""
    lines = text.rstrip().split("\n")
    # Hashtags or mentions on their own closing lines are not the closing paragraph.
    while len(lines) > 1 and (_TAG_LINE.match(lines[-1]) or not lines[-1].strip()):
        lines.pop()
    stripped = "\n".join(lines)
    blank = max(stripped.rfind("\n\n"), stripped.rfind("\n \n"))
    if blank >= 0:
        return blank + 2
    return stripped.rfind("\n") + 1


def _sentences(paragraph: str) -> int:
    return max(1, len(_SENTENCE_END.findall(paragraph)))


def _check_one_sentence_lines(text: str) -> list[str]:
    lines = [p for p in _paragraphs(text) if not _LIST_ITEM.match(p)]
    if len(lines) < 8:
        return []
    single = [line for line in lines if _sentences(line) == 1 and len(_WORD.findall(line)) <= 15]
    if len(single) / len(lines) < 0.8:
        return []
    return [f"{len(single)} of {len(lines)} lines are a single short sentence"]


def _check_repeated_openings(text: str) -> list[str]:
    openings = Counter[str]()
    for paragraph in _paragraphs(text):
        words = _WORD.findall(paragraph)
        if words and words[0].lower() not in {"i", "a", "the", "ben", "bir"}:
            openings[words[0].lower()] += 1
    return [f"{count} paragraphs open with '{word}'" for word, count in openings.most_common() if count >= 3][:1]


def _check_emoji_bullets(text: str) -> list[str]:
    lines = [line for line in text.splitlines() if _EMOJI_START.match(line)]
    return [f"{len(lines)} lines start with an emoji, e.g. '{lines[0].strip()[:40]}'"] if len(lines) >= 2 else []


def _check_title_case_heading(text: str) -> list[str]:
    lines = text.splitlines()
    for index, line in enumerate(lines[:-1]):
        words = line.strip().split()
        long_words = [w for w in words if len(w) > 3 and w[0].isalpha()]
        if (
            3 <= len(words) <= 8
            and line.strip()[-1:] not in ".!?:,;"
            and len(long_words) >= 2
            and all(w[0].isupper() for w in long_words)
            and any(lines[j].strip() for j in range(index + 1, len(lines)))
        ):
            return [line.strip()]
    return []


_CHECKS = {
    "one_sentence_lines": _check_one_sentence_lines,
    "repeated_openings": _check_repeated_openings,
    "emoji_bullets": _check_emoji_bullets,
    "title_case_heading": _check_title_case_heading,
}


def _applies(rule: Rule, lang: str | None, markdown: bool, channel: str | None, headline: bool) -> bool:
    if rule.plain_text_only and markdown:
        return False
    if (rule.channel and rule.channel != channel) or channel in rule.skip_channels:
        return False
    if rule.scope == "headline" and not headline:
        return False
    return rule.lang == "*" or rule.lang == lang


def lint(
    text: str,
    *,
    lang: str | None,
    markdown: bool = False,
    allow: Iterable[str] = (),
    rules: Sequence[Rule] | None = None,
    channel: str | None = None,
    headline: bool = False,
) -> list[Finding]:
    """Every tell in ``text``: blocking findings first, then scored ones, in rule order.

    ``lang``: a BCP 47 code (only its base language is used); ``None`` runs the structural rules only.
    ``markdown``: the channel renders markdown (Reddit), so markup is not a tell. ``allow``: rule ids to skip, or
    ``"rule=phrase"`` for one phrase of a rule, usually the writer's own habits (:func:`voice_habits`).
    ``channel``: ``"ad"`` for paid ads and the words on their visuals. ``headline``: ``text`` is one headline.
    """
    language = base_language(lang)
    skipped = set(allow)
    folded = fold(text, language)
    tail = _last_paragraph_start(text)
    findings: list[Finding] = []
    for rule in rules if rules is not None else load_rules():
        if rule.id in skipped or not _applies(rule, language, markdown, channel, headline):
            continue
        if rule.kind == "check":
            check = _CHECKS.get(rule.id)
            matches = check(text) if check else []
        else:
            assert rule.pattern is not None
            start = tail if rule.scope == "last_paragraph" else 0
            found = list(rule.pattern.finditer(folded, start))
            if len(found) < rule.min_count:
                continue
            matches = [
                text[m.start() : m.end()].strip()
                for m in found
                if f"{rule.id}={folded[m.start() : m.end()].strip()}" not in skipped
            ]
        seen: list[str] = []
        for match in matches:
            if match and match.lower() not in (s.lower() for s in seen):
                seen.append(match)
        findings.extend(
            Finding(rule=rule.id, level=rule.level, match=match, why=rule.why, fix=rule.fix)
            for match in seen[:MAX_MATCHES_PER_RULE]
        )
    return sorted(findings, key=lambda f: f.level != BLOCK)


def voice_habits(
    samples: Iterable[str], *, lang: str | None, markdown: bool = False, channel: str | None = None
) -> frozenset[str]:
    """What the writer's own samples do, so it is not a tell for them: for a phrase rule, the phrases they use
    (``"stock_phrase=at the end of the day"``); for any other rule, the rule as a whole (``"dash_connector"``).

    In the ad channel a sample's first line is also read as its headline."""
    phrase_rules = {rule.id for rule in load_rules() if rule.kind == "phrases"}
    language = base_language(lang)
    habits: set[str] = set()
    for sample in samples:
        findings = lint(sample, lang=lang, markdown=markdown, channel=channel)
        if channel == AD and sample.strip():
            first_line = sample.strip().splitlines()[0]
            findings += lint(first_line, lang=lang, markdown=markdown, channel=channel, headline=True)
        for finding in findings:
            in_phrases = finding.rule in phrase_rules
            habits.add(f"{finding.rule}={fold(finding.match, language)}" if in_phrases else finding.rule)
    return frozenset(habits)


def word_count(text: str) -> int:
    return len(_WORD.findall(text))


def slop_score(findings: Iterable[Finding], text: str) -> float:
    """Weighted tells per 100 words (a blocking tell weighs 3, a scored one 1). Lower is better."""
    weight = sum(WEIGHTS.get(f.level, 1.0) for f in findings)
    return round(weight * 100 / max(word_count(text), 50), 2)


def _read(path: str) -> str:
    return sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find the tells that make copy read as AI-written.")
    parser.add_argument("path", help="a text file, or - for stdin")
    parser.add_argument("--lang", default=None, help="BCP 47 language of the copy (en, tr); omit for structure only")
    parser.add_argument("--samples", default=None, help="the writer's own posts, separated by blank-line '---'")
    parser.add_argument("--markdown", action="store_true", help="the channel renders markdown (Reddit)")
    parser.add_argument("--ad", action="store_true", help="paid ad copy or the words on a visual")
    parser.add_argument("--headline", action="store_true", help="the text is one ad headline (implies --ad)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)

    text = _read(args.path)
    channel = AD if args.ad or args.headline else None
    allow: frozenset[str] = frozenset()
    if args.samples:
        samples = [s for s in re.split(r"\n-{3,}\n", _read(args.samples)) if s.strip()]
        allow = voice_habits(samples, lang=args.lang, markdown=args.markdown, channel=channel)
    findings = lint(text, lang=args.lang, markdown=args.markdown, allow=allow, channel=channel, headline=args.headline)
    blocking = [f for f in findings if f.blocking]
    if args.json:
        print(
            json.dumps(
                {
                    "blocking": len(blocking),
                    "scored": len(findings) - len(blocking),
                    "words": word_count(text),
                    "slop_score": slop_score(findings, text),
                    "allowed_by_samples": sorted(allow),
                    "findings": [asdict(f) for f in findings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for f in findings:
            print(f"[{f.level}] {f.rule}: {f.match!r}\n    why: {f.why}\n    fix: {f.fix}")
        print(
            f"{len(blocking)} blocking, {len(findings) - len(blocking)} scored, "
            f"slop score {slop_score(findings, text)} per 100 words ({word_count(text)} words)"
        )
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
