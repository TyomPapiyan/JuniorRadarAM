# JuniorRadarAM

A Telegram channel with real intern and junior IT jobs in Armenia, plus remote jobs open to
candidates in Armenia. Jobs are collected and posted automatically once a day.

**Status: work in progress.**

## What makes it different

- **Only real intern/junior roles.** Many "junior" postings ask for years of experience.
  Each job is checked and only true entry-level roles are posted.
- **LLM labels.** Every post gets labels set by an LLM: level, required experience, English
  level, work mode (onsite/hybrid/remote), whether it is available from Armenia, role, stack,
  paid internship, salary and deadline when stated. Unknown values stay unknown.

## Source policy

- Only official public job APIs (Greenhouse, Lever, Ashby, etc.) and company websites.
- `robots.txt` and terms of use are checked before any new source is added.
- Every post links to the original vacancy.
- LinkedIn, Indeed, Glassdoor and Wellfound are never scraped.
- No personal data of recruiters is stored.

## Development

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

## License

MIT, see [LICENSE](LICENSE).
