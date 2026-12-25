# PULSORA Open

**Local-first creative AI tooling for independent creators and small businesses.**

PULSORA Open is a public, independently useful collection of tools and reusable agent skills. It is separate from the private PULSORA application and contains no private application source, API keys, or customer data.

## Included in v0.1.0

- **Media brief preflight:** zero-dependency Python metadata validation for title, source, rights basis, positive dimensions, and explicit human approval.
- **Agent Skill:** `skills/media-preflight/SKILL.md`, documenting a human-reviewed creative workflow.
- **Unit tests:** five focused tests, runnable locally with the Python standard library.
- **GitHub Actions:** automated unit test workflow.

## Quick start

Requirements: Python 3.10 or later. No API credentials, downloads, or paid services.

```bash
python preflight.py example.json
python -m unittest discover -s tests -v
```

The example intentionally has `human_approved: false`, so preflight exits with status **1** and reports that approval is required. To see the successful validation path, use your own approved brief after reviewing its metadata.

### Example brief

```json
{
  "title": "Original promotional reel",
  "source": "Creator-owned source file",
  "rights_basis": "Original work",
  "width": 1080,
  "height": 1920,
  "human_approved": true
}
```

**Important:** A passing result means only that the required brief metadata is present. It does *not* authenticate ownership, legal rights, or actual media quality. Export and publication remain manual.

## Roadmap

Planned, **not yet implemented**: opt-in FFmpeg metadata checks, reusable brand kits, Remotion templates, and optional AI-provider adapters. External integrations will remain separate, permission-aware, and documented.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) to submit reproducible issues and focused pull requests. Please never include private credentials, copyrighted assets without permission, or content from the commercial application.

## License

MIT. See [LICENSE](LICENSE).
