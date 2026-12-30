# 能吃的星球

一款轻量、快节奏的挖掘游戏，星球都是食物做的。现在有六颗：土豆泥、甜品、火锅、气泡、果园、汉堡。

**想玩：** 双击 `游戏/能吃的星球.html`，用浏览器打开就行，不用联网。

## 文件夹里有什么

| 文件夹 | 内容 |
| --- | --- |
| 游戏 | 最新一版，单个文件 |
| 截图 | 最新一版的六个画面 |
| 设计文档 | 核心设计，还有做过的决定和待办 |
| 声音 | 21 个音效（mp3），加上背景音乐两层（`bed`、`party`）和钻头声（`drill`）。`burst`、`burstair`（食材破土）、`mug`（撞厨具）、`steam`、`lid`（铁锅）和 `ice`（冰啤酒）剪自 CC0 真实录音，来源见 `源码/录音/来源.md`；其他是合成的 |
| 画布 | 从第一版到德国星全员的画风样图。看 `图片` 就行，`project` 是画布原文件，图片地址已改成本地的 `img` |
| 早期版本 | 灰盒测试版、贴纸画风版，都能双击打开 |
| 源码 | 游戏代码、画图和做声音的脚本、原图 |

## 角色图在哪

都在 `源码` 里，透明底。食材原图**不带表情**，表情由 `faces.py` 另外画上去。

| 文件 | 是什么 |
| --- | --- |
| f_pea / f_bacon / f_nurn / f_sausage | 豌豆 / 培根 / 纽伦堡香肠 / 图林根香肠 |
| f_pretzel / f_schnitzel / f_cake / f_knuckle | 扭结面包 / 肉排 / 黑森林蛋糕 / 巨型猪肘 |
| 名字带 `_sil` 的 | 没见过时的黑影 |
| h1 到 h5 | 五个主角：小汤锅、小厨师、大勺子、胡椒磨、鼹鼠 |
| chef / o_stein / mash_tile | 游戏里的小厨师、啤酒杯、土豆泥地层 |
| u_ 开头的 | 网兜、金币、数字、标题、按钮 |

## 改代码后重新打包

```
cd 源码
pip install -r requirements.txt
python game.py
```

会生成 `源码/game.html`。确认没问题后，用它替换 `游戏/能吃的星球.html`。

- `src.html`：玩法底子
- `game.py`：换上角色、地层，拼成最终文件
- `show.py`：结算演出
- `skin.py`：字体、按钮、数字、挥网、声音
- `faces.py`：表情
- `zones.py`：深处带颗粒的土豆泥底图
- **`balance.json`：所有能调的数值和升级等级，想改手感先改这里**
- `heat.py`：热度、冰啤酒、冒汽的铁锅、食材逃跑、升级查表；`hot_art.py`、`sfx_heat.py`：对应的图和声音
- `air.py`：空中点网、尾巴、叉子、每局三个新食材、每 200 米换场景；`beer_art.py`：玻璃杯啤酒和烧红的锅
- `dex.py`：神秘层、烤焦层、传说食材的追逐、弹窗；`dex.json`：每种食材的介绍；`sour.py`、`best.py`、`zones2.py`：酸味食材、传说版和圣诞版、两种新地层的图
- `book.py`、`trip.py`：图鉴、回餐厅的过场；`soft.py`、`bookart.py`、`house.py`：柔光渲染器，书、星球和木屋的图；`more.py`、`zones3.py`：肉丸、芝士、面包和两种新神秘层；`nat.json`：每种食材的国旗
- `planets.txt`、`planets.py`、`planetplay.js`：五颗新星球的食材、换星球和各自的玩法；`pfood.py`、`pworld.py`：它们的图（`pf/`、`pw/`）；`pause.py`、`tunes.py`：暂停和三首新音乐
- `flow.py`：一局的流程、障碍物、出现概率、音乐开关；`tools.py`：厨具和黑果冻的画法；`music.py`：背景音乐和钻头声
- `测试/upgrade.py`：检查每项升级只影响自己、存盘后还在
- `测试/odds.py`：统计真实地图里每个深度出什么
- `测试/bot.py`：让机器人试玩，看不同水平的人一局多长；`测试/lane.py`：检查关卡有没有死路
- `special.py`：特殊食材的身体（换色 `_c`、加长 `_l`）；`moods.py`：墨镜和情绪；`variants.py`：装进游戏
- `cook.py`、`menu.py`、`heroes.py`、`ui.py`：画图
- `sfx.py`：合成音效，另外需要 ffmpeg
- `sfx_real.py`：把 `录音` 里的原始录音剪成另一套音效，放在 `snd_real` 备用
- `lettering.py`：番茄酱字和奶油字（先跑 `masks.py`）

画图脚本的预览图会存到 `/tmp`，这几个在 Windows 上直接跑要先改路径。`game.py` 不受影响。

## 字体

得意黑（Smiley Sans），SIL 开源字体许可，可以商用。许可原文在 `源码/fonts` 里。

`源码/table_src.webp`（木桌）来自 Poly Haven 的 Brown Planks 04，CC0。
