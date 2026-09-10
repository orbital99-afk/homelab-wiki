# Library Census

The Library Census is a read-only shenanigans detector. It inventories Markdown pages and treats Operations/Operation-Archive.md as the likely canonical operation register.

Run it from the repository root with: python3 tools/library_census.py .

It writes detailed reports to /tmp/library-census.md and /tmp/library-census.json. The script does not edit Library pages.

Deterministic findings (broken links and duplicates) may be treated as defects. Status, date, orphan, and cross-index findings are deliberately conservative review prompts; inspect the cited evidence before editing canon.
