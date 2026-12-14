#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable product-photo prompt formula, plus one filled-in
example for a small product, to ``/output/entry.txt``. The formula
locks the five slots that make product photos consistent across a
catalogue -- lighting, background, camera angle, lens, and style --
while leaving the product as a bracketed fill-in, so swapping in a
new product only means changing a word or two. Standard library
only, deterministic, no network. An optional first argument
overrides the output path (used for local testing).
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Gate:
    """Length limits the finished entry must satisfy."""

    min_chars: int = 1
    max_chars: int = 780
    max_words: int = 120  # exclusive: word count must stay below this


@dataclass(frozen=True)
class Slot:
    """One bracketed fill-in in the formula template.

    ``name`` is the catalogue-consistency slot being locked (or
    ``None`` for the product/pose fill-ins, which vary per item);
    ``template`` is the exact bracketed text rendered into the entry.
    """

    name: str | None
    template: str


@dataclass(frozen=True)
class Section:
    """A labelled block of the entry, rendered from ordered segments."""

    label: str
    segments: tuple[str, ...]

    def render(self) -> str:
        return self.label + " " + "".join(self.segments)


class PromptFormula:
    """The formula template, its worked example, and their checks.

    Data (slots, example fills) lives apart from rendering and
    validation: ``render`` assembles the entry text from the slot
    table, ``validate`` enforces the gate and slot coverage.
    """

    # Slots that must be locked for a consistent catalogue look.
    REQUIRED_SLOTS = ("lighting", "background", "angle", "lens", "style")

    # Ordered template: fixed prose interleaved with bracketed slots.
    # Each entry is either a literal string or a Slot.
    TEMPLATE: tuple[str | Slot, ...] = (
        '"Studio e-commerce photo of ',
        Slot(None, "[product + material + color + size]"),
        ", ",
        Slot(None, "[pose/arrangement]"),
        ", on ",
        Slot("background", "[background: seamless color/surface]"),
        ", ",
        Slot(
            "lighting",
            "[lighting: softbox/window, direction, shadow softness]",
        ),
        ", ",
        Slot("angle", "[angle: front/45\u00b0/top-down]"),
        ", ",
        Slot("lens", "[lens: 50/85mm, aperture]"),
        ", ",
        Slot("style", "[style/mood + palette]"),
        ", centered with margin, ultra-sharp, "
        'true-to-life color, no text/logo/hands/extra props."',
    )

    # The same scene with every slot filled in for one small product.
    EXAMPLE_SEGMENTS: tuple[str, ...] = (
        '"Studio e-commerce photo of a matte sage ceramic mug, ',
        "350 ml, handle right, on seamless warm-white backdrop, soft ",
        "window light from upper left, gentle shadow, 45\u00b0 angle, ",
        "85mm f/8, calm minimalist style, centered with margin, ",
        "ultra-sharp, true-to-life color, no text, logo, hands or props.\"",
    )

    def __init__(self, gate: Gate | None = None) -> None:
        self.gate = gate if gate is not None else Gate()

    @property
    def slots(self) -> tuple[Slot, ...]:
        return tuple(
            part for part in self.TEMPLATE if isinstance(part, Slot)
        )

    def formula_section(self) -> Section:
        rendered = tuple(
            part.template if isinstance(part, Slot) else part
            for part in self.TEMPLATE
        )
        return Section("Formula:", rendered)

    def example_section(self) -> Section:
        return Section("Example:", self.EXAMPLE_SEGMENTS)

    def render(self) -> str:
        """Assemble the complete entry: formula, blank line, example."""
        sections = (self.formula_section(), self.example_section())
        return "\n\n".join(section.render() for section in sections) + "\n"

    def validate(self, entry: str) -> tuple[int, int]:
        """Check gate + required slots; raise ValueError if anything is off."""
        gate = self.gate
        char_count = len(entry)
        if not gate.min_chars <= char_count <= gate.max_chars:
            raise ValueError(
                "entry is %d characters; gate is %d-%d"
                % (char_count, gate.min_chars, gate.max_chars)
            )

        word_count = len(entry.split())
        if word_count >= gate.max_words:
            raise ValueError(
                "entry is %d words; must stay under %d"
                % (word_count, gate.max_words)
            )

        locked = {slot.name for slot in self.slots if slot.name is not None}
        missing = [name for name in self.REQUIRED_SLOTS if name not in locked]
        if missing:
            raise ValueError("formula is missing slots: %s" % ", ".join(missing))

        for section in (self.formula_section(), self.example_section()):
            if section.label not in entry:
                raise ValueError("entry is missing the %r label" % section.label)

        # The example must be a filled-in scene, not another template.
        example_text = self.example_section().render()
        if "[" in example_text or "]" in example_text:
            raise ValueError("example still contains unfilled [slots]")

        return char_count, word_count


DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def write_output(path: str, entry: str) -> None:
    """Write UTF-8, mode 0644; create parent dir, never remove it."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


def main(argv: list[str]) -> int:
    """Validate the entry and write it to the output path."""
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT_PATH
    formula = PromptFormula()
    entry = formula.render()
    formula.validate(entry)
    write_output(output_path, entry)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
