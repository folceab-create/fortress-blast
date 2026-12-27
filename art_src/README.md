# キャラの部品の元絵

- `tanks/` は縮める前の元絵。ゲームは読み込みません。
- ゲームに入っているのは、`build.py` が `scale.json` の縮小率で作った軽い版です（`index.html` に埋め込み）。
- 絵を差し替えるときは、元絵を同じ大きさのファイルで置き換えて `python3 art_src/build.py` を実行します。
- `python3 art_src/build.py --orig` で、元絵のままの大きさに戻せます。
