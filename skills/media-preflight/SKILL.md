---
name: media-preflight
description: Review an audiovisual production brief for provenance, dimensions, and human approval before export.
---

# Media preflight

Use this skill when someone asks to prepare an image or video production brief for export.

1. Ask for the title, content source, rights basis, width, and height.
2. Require an explicit human approval status. Never approve on the user's behalf.
3. When available, run `python preflight.py path/to/brief.json` from the repository root.
4. Explain missing fields and ask a human to review them.

A passing result validates **metadata only**. It does not verify copyright,
actual media files, or platform publishing rights. Do not fetch content,
upload material, or publish anything as part of this skill.
