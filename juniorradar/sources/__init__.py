import html
import re
import tomllib
from datetime import UTC, datetime

USER_AGENT = "JuniorRadarAM (+https://github.com/TyomPapiyan/JuniorRadarAM)"


def to_text(content: str | None) -> str | None:
    # Some APIs escape the HTML once, so: unescape -> strip tags -> unescape text entities.
    # ponytail: regex tag strip, keeps <script>/<style> bodies and breaks on "<" inside
    # attributes; switch to html.parser if real posts show junk.
    text = re.sub(r"<[^>]+>", " ", html.unescape(content or ""))
    return " ".join(html.unescape(text).split()) or None


def to_utc(value: str | None) -> str | None:
    if not value:
        return None
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:  # date-only or naive values are treated as UTC
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_companies(source: str, path: str = "config/companies.toml") -> list[dict]:
    with open(path, "rb") as f:
        return tomllib.load(f).get(source, [])
