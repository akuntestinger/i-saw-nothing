# i-saw-nothing

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounties/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/akuntestinger/i-saw-nothing/rank.svg)](https://make.fun/bounties/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/akuntestinger/i-saw-nothing/reward.svg)](https://make.fun/bounties/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

**I Saw Nothing.** — an entry for the make.fun bounty
"The Cat Clearly Did Not Knock Over That Mug".

A silver-grey British Shorthair cat sits perfectly upright on a pale oak
kitchen table, front paws neatly together, tail curled around its body,
staring straight at the camera with huge round copper eyes and a completely
unbothered, deadpan expression. Beside it, a mustard-yellow ceramic coffee
mug lies flat on its side — rim and handle clearly visible — while a large,
glossy dark-brown coffee spill flows from the mug's opening across the
tabletop toward the viewer. Soft sage-green wall, warm window light, and a
cat who clearly did not knock over that mug.

The output is a square 1024×1024 image, under 1 MiB.

## Run

```bash
python3 main.py
```

This writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output` when the
variable is not set). The image data is embedded in `image_data.txt`
(base85-encoded JPEG) and decoded by `main.py` using only the Python
standard library — no dependencies to install.

## License

MIT — see [LICENSE](LICENSE).
