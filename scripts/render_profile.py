#!/usr/bin/env python3
"""Render README.md from profile.json and README.template.md.

The profile is data-driven: edit profile.json for content and colors, edit
README.template.md for layout, then run this script. GitHub Actions runs it
automatically on push.
"""
from __future__ import annotations

import json
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "profile.json"
TEMPLATE = ROOT / "README.template.md"
OUTPUT = ROOT / "README.md"


def q(value: str) -> str:
    return urllib.parse.quote(value, safe="")


def badge(label: str, color: str, logo: str | None = None,
          logo_color: str = "white") -> str:
    url = f"https://img.shields.io/badge/{q(label)}-{color}?style=for-the-badge"
    if logo:
        url += f"&logo={q(logo)}&logoColor={q(logo_color)}"
    return f'<img src="{url}" alt="{label}" />'


def header(data: dict, theme: dict) -> str:
    name = q(data["name"])
    desc = q(data.get("tagline", ""))
    accent = theme.get("accent", "8B5CF6")
    accent2 = theme.get("accent2", "22D3EE")
    url = (
        "https://capsule-render.vercel.app/api?type=waving"
        f"&color=0:{accent},100:{accent2}&height=230&section=header"
        f"&text={name}&fontSize=72&fontColor=ffffff&animation=fadeIn"
        f"&desc={desc}&descAlignY=62&descSize=18"
    )
    return f'<p align="center"><img src="{url}" alt="{data["name"]}" /></p>'


def footer(theme: dict) -> str:
    accent = theme.get("accent", "8B5CF6")
    accent2 = theme.get("accent2", "22D3EE")
    url = (
        "https://capsule-render.vercel.app/api?type=waving"
        f"&color=0:{accent2},100:{accent}&height=120&section=footer"
    )
    return f'<p align="center"><img src="{url}" alt="" /></p>'


def typing(data: dict, theme: dict) -> str:
    lines = q(";".join(data.get("typing", [])))
    accent = theme.get("accent", "8B5CF6")
    url = (
        "https://readme-typing-svg.demolab.com?font=JetBrains+Mono"
        f"&weight=600&size=20&duration=3500&pause=800&color={accent}"
        f"&center=true&vCenter=true&width=700&lines={lines}"
    )
    return f'<img src="{url}" alt="typing" />'


def badges(data: dict) -> str:
    login = data["login"]
    accent = data.get("theme", {}).get("accent", "8B5CF6")
    accent2 = data.get("theme", {}).get("accent2", "22D3EE")
    followers = (
        f"https://img.shields.io/github/followers/{q(login)}"
        f"?label=followers&style=for-the-badge&color={accent2}&labelColor=1f2937"
    )
    focus = badge("focus: local AI", accent)
    return " ".join(
        [
            f'<img src="{followers}" alt="followers" />',
            focus,
        ]
    )


def links(data: dict) -> str:
    items = []
    for link in data.get("links", []):
        items.append(
            f'<a href="{link["url"]}">{badge(link["label"], link["color"], link.get("logo"))}</a>'
        )
    return " ".join(items)


def stack(data: dict) -> str:
    items = []
    for item in data.get("stack", []):
        items.append(
            badge(
                item["name"],
                item["color"],
                item.get("logo"),
                item.get("logoColor", "white"),
            )
        )
    return " ".join(items)


def about(data: dict) -> str:
    return "\n\n".join(data.get("about", []))


def principles(data: dict) -> str:
    return "\n".join(f"- {value}" for value in data.get("principles", []))


def projects(data: dict, theme: dict) -> str:
    accent = theme.get("accent", "8B5CF6")
    rows = []
    for item in data.get("projects", []):
        stars = ""
        if item.get("repo"):
            stars = (
                f' <img src="https://img.shields.io/github/stars/{item["repo"]}'
                f'?style=flat-square&color={accent}&labelColor=1f2937" alt="stars" />'
            )
        rows.append(
            f'| {item.get("emoji", "•")} | '
            f'**[{item["name"]}]({item["url"]})**{stars} | '
            f'`{item.get("stack", "")}` | {item["description"]} |'
        )
    table = [
        "| | Проект | Стек | Описание |",
        "|:--:|---|---|---|",
        *rows,
    ]
    return "\n".join(table)


def stats(data: dict, theme: dict) -> dict[str, str]:
    login = data["login"]
    t = theme.get("stats_theme", "tokyonight")
    summary = (
        "https://github-profile-summary-cards.vercel.app/api/cards/"
        f"profile-details?username={q(login)}&theme={q(t)}"
    )
    stats_card = (
        "https://github-profile-summary-cards.vercel.app/api/cards/"
        f"stats?username={q(login)}&theme={q(t)}"
    )
    streak = (
        "https://streak-stats.demolab.com?"
        f"user={q(login)}&theme={q(t)}&hide_border=true"
        f"&background={theme.get('card_bg', '1a1b27')}"
        f"&ring={theme.get('accent', '8B5CF6')}"
        f"&fire={theme.get('accent2', '22D3EE')}"
        f"&currStreakLabel={theme.get('accent', '8B5CF6')}"
    )
    repos_lang = (
        "https://github-profile-summary-cards.vercel.app/api/cards/"
        f"repos-per-language?username={q(login)}&theme={q(t)}"
    )
    commit_lang = (
        "https://github-profile-summary-cards.vercel.app/api/cards/"
        f"most-commit-language?username={q(login)}&theme={q(t)}"
    )
    return {
        "summary_url": summary,
        "stats_url": stats_card,
        "streak_url": streak,
        "repos_lang_url": repos_lang,
        "commit_lang_url": commit_lang,
    }

def main() -> None:
    data = json.loads(PROFILE.read_text(encoding="utf-8"))
    theme = data.get("theme", {})
    template = TEMPLATE.read_text(encoding="utf-8")
    blocks = {
        "header": header(data, theme),
        "footer": footer(theme),
        "name": data["name"],
        "tagline": data["tagline"],
        "headline": data.get("headline", ""),
        "badges": badges(data),
        "links": links(data),
        "typing": typing(data, theme),
        "about": about(data),
        "status": data.get("status", ""),
        "stack": stack(data),
        "projects": projects(data, theme),
        "principles": principles(data),
        **stats(data, theme),
    }
    output = template
    for key, value in blocks.items():
        output = output.replace("{{" + key + "}}", value)
    leftover = [line for line in output.splitlines() if "{{" in line]
    if leftover:
        raise SystemExit("Unresolved placeholders:\n" + "\n".join(leftover))
    OUTPUT.write_text(output.rstrip() + "\n", encoding="utf-8")
    print(f"Rendered {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
