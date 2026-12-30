# Measure sculpt silhouettes and keep a local fallback

This is a workflow for Claude Code with a local file system and a shell. The recorded run used the Tripo Studio MCP tools via Codex and Blender 5.2.2 on macOS. Claude Code itself was not part of that run. You can do all measurements offline.

## Compare the provided meshes

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/silhouette.py -- \
  examples/source.glb examples/target-10000.glb \
  examples/target-4000.glb examples/target-1000.glb examples/local-10pct.glb
```

The default command replaces only `out/report.json` and `out/comparison.svg`. Set `--out` to a new directory for each run. Add `--require-pass` for a nonzero exit if no lighter mesh passes. Supply uncompressed GLBs that share the same orientation, origin and units.

## Read the result

The test uses 512 × 512 parallel rays along each of three fixed axes in Blender coordinates. Front uses the XZ plane, side YZ, and top XY. Each candidate is scored against the original on the same padded grid, with no per-mesh auto-fit. Intersection over union (IoU) is the number of occupied pixels shared by both masks divided by the number occupied by either. Each view must meet `--minimum .99`. The worst single view decides. A deliberate 10% sideways shift of the reference must fail the default threshold.

This test cannot detect lost grooves inside an unchanged contour. Check an angled close-up of the horn ridges and the fur under the chin. Try more directions if the model will rotate. It does not measure facial expression, surface distance or edge flow.

### Make a conservative local candidate

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python scripts/local_decimate.py -- examples/source.glb out/my-sculpt.glb --ratio .10
```

The local Blender route uses collapse decimation after welding coincident vertices within 1e−6 of the longest dimension. It exports geometry only, into a new GLB. Compare that GLB by replacing the last input of the main command with `out/my-sculpt.glb`. Out of the three cloud budgets alone the command with `--require-pass` returns a failure. Keeping the 30,660-triangle Blender version is a choice to spend more triangles for this camera threshold. The candidate counts differ, so this is not a controlled comparison of algorithms.

## Reduce your own file with an agent

1. Tell the agent which features matter, the budget and the maximum error. First run the local test on the supplied model. Keep the source unchanged.
2. If you want cloud processing, connect via the [setup prompt](../README.md). Inspect the live tool list and entitlement. Ask for estimated credit use and confirm rights to upload.
3. For a model already in Studio use its original HD/imported ID. For a local file call `tripo_create_model_upload_grant` with the exact format and byte count. PUT the unchanged bytes with the required headers and `application/octet-stream`, then call `tripo_import_model` with `resource_key` set to the returned object key. Stop on upload errors. Keep signed URLs private.
4. Generate **each** candidate from the original via `tripo_smart_low_poly_model`. Our P2 settings were `model_version=P-v4.0-20261209`, `do_bake=false`, `quad=false` and targets 10,000, 4,000, 1,000. This version requires a supported plan. Skip variants you do not need. Targets can differ from the exported count.
5. Check each task before exporting the chosen model as GLB. For an EXT_meshopt_compression export, decode a copy with the [glTF Transform CLI](https://gltf-transform.dev/cli) using `gltf-transform dequantize input.glb output.glb` if needed. Our samples are pre-decoded.
6. Substitute your actual filenames in the command. Reject candidates outside the source frame. Choose the lowest measured triangle count that passes. Leave the source in place when none do. Animated characters need separate deformation tests.

## Troubleshooting

If the result looks unstable, run again with `--grid 768 --out out/fine`. Increase resolution for small features. A view that is clipped, empty, shifted or scaled can invalidate the result. Inspect your working units and origins before changing the thresholds. [Open the measured report](results.md).

## Using the task skill

Download this repository, or clone it into a new directory.

```sh
git clone https://github.com/lodi3d/claude-mesh-reduction-sculpt-skill.git
```

Open the folder in a coding agent that supports local files and ask it to read [SKILL.md](../SKILL.md) and run only the bundled sample first. To register it permanently, follow your client's skill installation instructions and keep the example files alongside the skill. The Studio connector and this local project are separate installations. A chat that cannot access local files can still help you follow the steps manually.
