# Verificar a silhueta de uma escultura com Claude Code

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

As três versões do Tripo Studio MCP ficaram abaixo de 99% de sobreposição. A versão local do Blender com 30.660 triângulos passou.

| Source · 306,618 △ | P2 · 10k · 13,334 △ | Blender · 10% · 30,660 △ |
|:--:|:--:|:--:|
| ![Source](docs/source.jpg) | ![P2 · 10k](docs/target-10000.jpg) | ![Blender · 10%](docs/local-10pct.jpg) |

## Executar o exemplo localmente

Adicione o Blender ao PATH e execute o comando na raiz do repositório.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

## O que verificar

Laranja indica perdas e turquesa indica acréscimos. Confira as vistas frontal, lateral e superior.

`306,618 → 30,660 △`　·　IoU ≥ **99.80%**　·　[Blender](scripts/local_decimate.py)

![Projection of original and candidate meshes](docs/comparison.svg)

[Resultados medidos](docs/results.md) · [Etapas e solução de problemas](docs/workflow.md) · [Instruções para o agente](SKILL.md)

## Criar seu próprio modelo

Após instalar as dependências, o exemplo funciona offline. Para criar um modelo, use o Tripo Studio MCP com um agente compatível. Cole o pedido abaixo apenas se a conexão ainda não estiver configurada.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Entre pelo navegador e confira as ferramentas. Confirme os dados de entrada e a estimativa de créditos antes de iniciar uma tarefa na nuvem. Não envie credenciais pelo chat.

[Tripo Studio MCP · Guia de conexão](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m35_b_readme_v1) · [Exemplo gerado por IA](NOTICE.md) · [JSON](docs/run.json)
