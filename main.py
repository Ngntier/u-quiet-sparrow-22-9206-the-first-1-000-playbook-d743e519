"""The $100 Menu Rescue: a first-week playbook, assembled by phase."""

import os

# Each phase is (window, action). The plan reads top to bottom, day by day,
# so a newcomer can follow it without deciding what comes next.
PHASES = (
    (
        "Days 1-2, proof before pitch",
        "list 40 nearby restaurants with blurry, stale, or missing Google "
        "menus. For the 10 worst, the agent reads the menu photo, rebuilds a "
        "mobile menu page + table QR, sharpens descriptions, drafts 5 posts.",
    ),
    (
        "Days 2-5, sell in dead hours",
        "walk in 2-4pm, show the owner their rebuilt menu to scan. $100 "
        "flat: $50 now by card, Venmo, or cash, $50 tomorrow when QR cards "
        "reach tables. Visit 10 a day; closing 1 in 4 gives 10 buyers. "
        "Revisit maybes.",
    ),
    (
        "Days 3-7, deliver and collect",
        "the agent rebuilds each page with the owner's price fixes, exports "
        "QR cards; you verify, place them (20 min/shop), collect "
        "the second $50 on the spot. Cost $0 beyond phone + agent, free "
        "hosting: $500 deposits by midweek, $1,000 by day 7. No audience, "
        "ads, or credentials, just a finished product shown to who can pay.",
    ),
)

HEADLINE = "Menu Rescue: 10 restaurants x $100 = $1,000 in 7 days."


def render():
    lines = [HEADLINE, ""]
    for window, action in PHASES:
        lines.append(f"{window}: {action}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
