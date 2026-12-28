# キャラの部品の元絵

- `tanks/` は縮める前の元絵。ゲームは読み込みません。
- ゲームに入っているのは、`build.py` が `scale.json` の縮小率で作った軽い版です（`index.html` に埋め込み）。
- 絵を差し替えるときは、元絵を同じ大きさのファイルで置き換えて `python3 art_src/build.py` を実行します。
- `python3 art_src/build.py --orig` で、元絵のままの大きさに戻せます。

# 部屋の絵の元絵

- `rooms/` は、ダウンタウンと戦車城の部屋の絵を暗くする前の元絵。ゲームは読み込みません。
- 通れる壁だとわかるように、`tone_img.py` で暗く、色を薄くしたものが `img/` に入っています。
- 絵を差し替えるときは、`rooms/` の元絵を置き換えて `python3 art_src/rooms/tone_img.py art_src/rooms img` を実行します。
