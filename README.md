# Check a sculpt’s silhouette after mesh reduction in Claude Code

**English** · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Ask Claude Code to reduce a sculpt with Tripo Studio MCP and compare the front, side and top in Blender. All three cloud variants fell short of 99% silhouette overlap in this case. A local 30,660-triangle fallback passed.

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## Run the sample locally

Run from the repository root with Blender on your PATH. Each command loads the original and the supplied candidates.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## What to check

Orange shows lost outline and teal shows added area. Keep the source if even one view fails and no alternative passes.

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

Read each row from the original through the 10k, 4k, 1k requests and finally the local decimation. Rows are front, side and top. The side view drops to 98.18% even for the largest cloud candidate. The local fallback uses more triangles. Inspect the horn texture and relief separately.

The included run used a Codex connection to Tripo Studio MCP and Blender 5.2.2. The Claude Code instructions use the same MCP tools and a local shell. No Claude session was used to obtain these measurements.

[Measured results](docs/results.md) · [Workflow and troubleshooting](docs/workflow.md) · [Agent instructions](SKILL.md)

## Make a new asset

The example is ready to run offline after setup. To create your own version, use Tripo Studio MCP in a compatible agent. Paste the setup request below only if the service is missing.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Sign in through the browser and verify the tools first. Confirm inputs and the credit estimate before a cloud task. Never put credentials in chat.

[Tripo Studio MCP · Setup guide](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [AI-generated sample](NOTICE.md) · [JSON](docs/run.json)
