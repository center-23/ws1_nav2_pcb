# ws1_nav2_pcb

まっちゃのメイン基板（KiCad 10、2層、133×88 mm、STM32F446RE）。

## フォルダ
| フォルダ | 中身 |
|---|---|
| `446RE_ws1` | KiCadプロジェクト（回路図・基板） |
| `matcha_parts` | この基板で使うシンボルとフットプリント |
| `production` | JLCPCBの実装に使った部品表と部品位置、それを作るスクリプト |
| `case` | 基板の底ケース（STEP・STL） |
| `pinout` | ピン割り当て（STM32CubeMX） |

## ルール
- `446RE_ws1` と `matcha_parts` は隣どうしに置く（KiCadが `../matcha_parts` を見ている）
- `mkjlc.py` と `sexp.py` は同じフォルダに置く
- ガーバーは `production/gerber` に置く。GitHubには載せない

## 部品表と部品位置の作り方
```
cd production
python mkjlc.py ../446RE_ws1/446RE_ws1.kicad_pcb .
```

## 実装した基板と回路図の違い
| 部品 | 回路図 | 実装した値 |
|---|---|---|
| R5 | 5k | 5.1k |
| R22 | 50k | 51k |

ATOM Liteのまわりの印刷は、製造した後にデータを描き直したので、実物と見た目が違う。穴と配線は同じ。
