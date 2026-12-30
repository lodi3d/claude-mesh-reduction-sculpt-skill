# Comprobar la silueta de una escultura con Claude Code

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Español** · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Las tres variantes de Tripo Studio MCP quedaron por debajo del 99 % de coincidencia. La versión local de Blender con 30.660 triángulos superó la prueba.

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## Ejecutar el ejemplo en local

Añade Blender al PATH y ejecuta la orden en la raíz del repositorio.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## Qué comprobar

El naranja indica pérdidas y el turquesa, adiciones. Revisa las vistas frontal, lateral y superior.

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

[Resultados medidos](docs/results.md) · [Pasos y solución de problemas](docs/workflow.md) · [Instrucciones del agente](SKILL.md)

## Crear tu propio modelo

Tras instalar las dependencias, el ejemplo funciona sin conexión. Para crear un modelo, usa Tripo Studio MCP con un agente compatible. Copia la petición de abajo solo si aún no está conectado.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Inicia sesión en el navegador y comprueba las herramientas. Confirma los datos de entrada y el coste estimado en créditos antes de usar la nube. No compartas credenciales en el chat.

[Tripo Studio MCP · Guía de conexión](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [Ejemplo generado con IA](NOTICE.md) · [JSON](docs/run.json)
