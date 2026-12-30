# Перевірка силуету скульптури в Claude Code

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **Українська** · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Три версії Tripo Studio MCP не досягли 99 % збігу силуетів. Локальна версія Blender з 30 660 трикутниками пройшла перевірку.

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## Запуск прикладу на комп’ютері

Додайте Blender до PATH та запустіть команду з кореня репозиторію.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## Що перевірити

Помаранчевий показує втрати, бірюзовий — додані ділянки. Перевірте вигляд спереду, збоку та згори.

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

[Результати вимірювань](docs/results.md) · [Послідовність дій і виправлення помилок](docs/workflow.md) · [Вказівки для агента](SKILL.md)

## Як створити власну модель

Після встановлення залежностей приклад працює без інтернету. Для створення моделі використовуйте Tripo Studio MCP у сумісному агенті. Вставте запит нижче, лише якщо підключення ще немає.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Увійдіть через браузер і перевірте список інструментів. До запуску хмарного завдання підтвердьте вхідні дані та очікувані витрати кредитів. Не надсилайте облікові дані в чат.

[Tripo Studio MCP · Налаштування](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [Приклад створено за допомогою ШІ](NOTICE.md) · [JSON](docs/run.json)
