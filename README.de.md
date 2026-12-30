# Skulpturen mit Claude Code aus drei Blickwinkeln prüfen

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Keine der drei Varianten aus Tripo Studio MCP erreichte 99 % Silhouettenübereinstimmung. Die lokale Blender-Variante mit 30.660 Dreiecken bestand den Test.

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## Beispiel lokal ausführen

Füge Blender zum PATH hinzu und starte den Befehl im Projektverzeichnis.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## Was du prüfen solltest

Orange markiert Verluste, Türkis zusätzliche Flächen. Prüfe Vorder-, Seiten- und Draufsicht.

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

[Messwerte](docs/results.md) · [Ablauf und Fehlerbehebung](docs/workflow.md) · [Anleitung für den Agenten](SKILL.md)

## Eigenes Modell erstellen

Nach der Einrichtung läuft das Beispiel offline. Für ein eigenes Modell kannst du Tripo Studio MCP in einem kompatiblen Agenten nutzen. Kopiere die folgende Anfrage nur, wenn die Verbindung noch fehlt.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Melde dich im Browser an und prüfe die Werkzeuge. Bestätige Eingaben und geschätzte Credits vor dem Start eines Cloud-Auftrags. Teile keine Zugangsdaten im Chat.

[Tripo Studio MCP · Einrichtung](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [KI-generiertes Beispiel](NOTICE.md) · [JSON](docs/run.json)
