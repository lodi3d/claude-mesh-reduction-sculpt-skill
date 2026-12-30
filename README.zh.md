# 用 Claude Code 给雕塑减面，怎么判断轮廓变没变

[English](README.md) · **简体中文** · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

让 Claude Code 通过 Tripo Studio MCP 生成三档减面结果，再用 Blender 比较正面、侧面和顶面。这次三档都没达到每个方向重合率 99% 的要求。本地减到 30,660 面的版本通过了。

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## 先跑本地样例

安装 Blender，确保命令行能找到 blender。在仓库根目录执行下方命令，读取原件与各档样例。

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## 验收要点

橙色是丢失的轮廓，青色是新增区域。任何一个方向未过线，就试更保守的档位或保留原件。

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

图中各行分别是正面、侧面和顶面，各列依次为原件、请求一万面、四千面、一千面和本地减面结果。最重的云端候选侧面也只有 98.18%。本地回退保留了更多三角面。

云端实测使用 Codex 连接的 Tripo Studio MCP，本地使用 Blender 5.2.2。Claude Code 是操作指引适用的客户端，本次没有在 Claude Code 中实测。

[实测结果](docs/results.md) · [操作步骤与排错](docs/workflow.md) · [智能体操作指引](SKILL.md)

## 换成自己的模型

装好依赖后可以离线运行样例。想自己生成时，在兼容的智能体中使用 Tripo Studio MCP。尚未连接时，复制下面的安装指令。

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

在浏览器里登录，先检查工具是否可用。提交云端任务前，确认输入和预计消耗的积分。不要在聊天中发送任何凭据。

[Tripo Studio MCP · 接入说明](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [AI 生成样例](NOTICE.md) · [JSON](docs/run.json)
