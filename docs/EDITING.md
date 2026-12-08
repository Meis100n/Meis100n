# Как редактировать профиль

Страница собирается из трёх частей:

| Файл | Зачем |
|---|---|
| `profile.json` | весь текст, ссылки, стек, проекты и цвета |
| `README.template.md` | расположение блоков и оформление |
| `scripts/render_profile.py` | подставляет данные в шаблон |

`README.md` руками не редактируется — он генерируется.

## Быстрый цикл

```bash
make render
git diff -- README.md
git add profile.json README.template.md README.md
git commit -m "Update profile"
git push
```

После push GitHub Actions сам пересоберёт `README.md`, если менялся
`profile.json`, шаблон или скрипт. Локальный запуск нужен, чтобы сразу увидеть
результат.

## profile.json

### Основное

```json
{
  "name": "Meison",
  "login": "Meis100n",
  "tagline": "короткая подпись под именем",
  "headline": "крупная строка под подписью",
  "status": "что делаешь сейчас"
}
```

### Блок «Коротко»

`about` — массив абзацев. Поддерживается обычный Markdown:

```json
"about": [
  "Первый абзац с **жирным** текстом.",
  "Второй абзац."
]
```

### Ссылки

```json
"links": [
  {
    "label": "GitHub",
    "url": "https://github.com/Meis100n",
    "logo": "github",
    "color": "181717"
  }
]
```

`logo` — имя логотипа из [Simple Icons](https://simpleicons.org/).
Можно поставить `null`, тогда будет просто цветная плашка.

### Стек

```json
"stack": [
  {"name": "Python", "logo": "python", "color": "3776AB"},
  {"name": "Colibri", "logo": null, "color": "8B5CF6"}
]
```

### Проекты

```json
"projects": [
  {
    "name": "LM Chat × Colibri",
    "url": "https://github.com/creator-mine/lm-chat",
    "repo": "creator-mine/lm-chat",
    "stack": "Flutter · Dart · Go",
    "description": "Что это и зачем.",
    "emoji": "🧠"
  }
]
```

`repo` нужен для бейджа со звёздами; можно убрать.

### Цвета и статистика

```json
"theme": {
  "accent": "8B5CF6",
  "accent2": "22D3EE",
  "stats_theme": "tokyonight",
  "card_bg": "1a1b27",
  "text_color": "c9d1d9"
}
```

`accent` и `accent2` задают градиент шапки, подвал, рамки и графики.
`card_bg` — фон карточек статистики.

## Шаблон

`README.template.md` содержит плейсхолдеры:

- `{{header}}`, `{{footer}}` — волны
- `{{name}}`, `{{tagline}}`, `{{headline}}`
- `{{badges}}`, `{{links}}`, `{{typing}}`
- `{{about}}`, `{{status}}`, `{{principles}}`
- `{{stack}}`, `{{projects}}`
- `{{summary_url}}`, `{{stats_url}}`, `{{streak_url}}`
- `{{repos_lang_url}}`, `{{commit_lang_url}}`

Можно менять порядок блоков, добавлять свои заголовки и текст. Если нужен
новый динамический блок, добавь его в `scripts/render_profile.py`.

## Тёмная и светлая тема

GitHub сам не даёт менять CSS профиля. Дизайн строится на SVG-картинках и
бейджах, поэтому он одинаково работает в обеих темах. Карточки статистики
специально имеют тёмный фон — так они читаются и на светлой, и на тёмной
странице.
