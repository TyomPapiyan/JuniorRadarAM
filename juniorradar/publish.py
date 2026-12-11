import json
import os
import urllib.error
import urllib.request
from html import escape

from juniorradar.labels import JobLabels
from juniorradar.models import Job

POST_LANG = os.environ.get("POST_LANG", "en")
MAX_LOCATION = 100
MAX_STACK = 6

# Our own captions and label values; the vacancy text itself is never translated.
LABELS = {
    "en": {
        "level": "Level",
        "work_mode": "Work mode",
        "english": "English",
        "paid": "Paid",
        "students_only": "Students only",
        "deadline": "Deadline",
        "open": "Open vacancy",
        "levels": {
            "intern": "intern",
            "trainee": "trainee",
            "junior": "junior",
            "middle": "middle",
            "senior": "senior",
        },
        "work_modes": {"onsite": "on-site", "hybrid": "hybrid", "remote": "remote"},
    },
    "ru": {
        "level": "Уровень",
        "work_mode": "Формат",
        "english": "Английский",
        "paid": "Оплачивается",
        "students_only": "Только для студентов",
        "deadline": "Дедлайн",
        "open": "Открыть вакансию",
        "levels": {
            "intern": "стажёр",
            "trainee": "трейни",
            "junior": "джуниор",
            "middle": "мидл",
            "senior": "сеньор",
        },
        "work_modes": {"onsite": "в офисе", "hybrid": "гибрид", "remote": "удалённо"},
    },
    "hy": {
        "level": "Մակարդակ",
        "work_mode": "Աշխատանքի ձևաչափ",
        "english": "Անգլերեն",
        "paid": "Վճարովի",
        "students_only": "Միայն ուսանողների համար",
        "deadline": "Վերջնաժամկետ",
        "open": "Բացել թափուր աշխատատեղը",
        "levels": {
            "intern": "պրակտիկանտ",
            "trainee": "սկսնակ",
            "junior": "կրտսեր",
            "middle": "միջին",
            "senior": "ավագ",
        },
        "work_modes": {"onsite": "գրասենյակում", "hybrid": "հիբրիդ", "remote": "հեռավար"},
    },
}


def format_post(job: Job, labels: JobLabels, lang: str) -> str:
    t = LABELS[lang]
    lines = [f"<b>{escape(job.title)}</b>", f"🏢 {escape(job.company)}"]

    place = []
    if job.location:
        loc = job.location
        if len(loc) > MAX_LOCATION:
            loc = loc[: MAX_LOCATION - 1] + "…"
        place.append(escape(loc))
    if labels.work_mode != "unknown":
        place.append(f"{t['work_mode']}: {t['work_modes'][labels.work_mode]}")
    if place:
        lines.append("📍 " + " · ".join(place))

    facts = []
    if labels.level != "unknown":
        facts.append(f"{t['level']}: {t['levels'][labels.level]}")
    if labels.english_level != "unknown":
        facts.append(f"{t['english']}: {labels.english_level}")
    if labels.internship_paid is True:
        facts.append(t["paid"])
    if facts:
        lines.append(" · ".join(facts))

    if labels.student_status_required is True:
        lines.append(f"⚠️ {t['students_only']}")
    if labels.stack:
        lines.append("🛠 " + escape(", ".join(labels.stack[:MAX_STACK])))
    if labels.deadline:
        lines.append(f"⏰ {t['deadline']}: {escape(labels.deadline)}")
    lines.append(f'<a href="{escape(job.url, quote=True)}">{t["open"]}</a>')

    tags = [f"#{v}" for v in (labels.role_category, labels.level) if v not in ("unknown", "other")]
    if tags:
        lines += ["", " ".join(tags)]
    return "\n".join(lines)


def send(text: str) -> None:
    # The bot token is part of the URL: never log the URL or the raw error.
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    body = {
        "chat_id": os.environ["TELEGRAM_CHANNEL_ID"],
        "text": text,
        "parse_mode": "HTML",
        "link_preview_options": {"is_disabled": True},
    }
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30):
            pass
    except urllib.error.HTTPError as e:
        try:
            description = json.load(e).get("description", "")
        except ValueError:
            description = ""
        raise RuntimeError(f"Telegram error {e.code}: {description}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"Telegram request failed: {type(e.reason).__name__}") from None
