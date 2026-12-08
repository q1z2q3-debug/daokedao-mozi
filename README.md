# 润泽说 道可道之墨子

《墨子》五十三篇的四体分卷通释读本。一篇一格（MZ001–MZ053），六卷：

| 卷 | 名 | 格 | 体 |
| --- | --- | --- | --- |
| 卷一 | 立说 | MZ001–MZ007 | 论说 |
| 卷二 | 尚贤尚同 | MZ008–MZ013 | 论说 |
| 卷三 | 兼爱非攻 | MZ014–MZ019 | 论说 |
| 卷四 | 节用天志 | MZ020–MZ028 | 论说 |
| 卷五 | 墨经名辩 | MZ029–MZ037 | 墨经／名辩 |
| 卷六 | 述事守御 | MZ038–MZ053 | 述事／守御 |

- 站点：https://q1z2q3-debug.github.io/daokedao-mozi/
- 卷本页：https://q1z2q3-debug.github.io/daokedao-mozi/book.html
- 体例：[`book/体例.md`](book/体例.md)

每格十四节：章旨、原文、校勘与句读、字义、今译、篇旨与结构、义理四论与反证、墨学之辨、名物与制度、时代之问、跨典、真伪与晚出、双卡、少年读。

双图各用一体：述事篇用「故事图」（单文件 HTML，只取旧籍实有之事）；论说、墨经篇用「论式图」（HTML，按篇内论证次序分段并标本／原／用，页首明书「非史事，为文本结构」）。图二「义理图」为手写 SVG，760×540，一句断语压底。

底本：孙诒让《墨子间诂》，参校毕沅《墨子注》、王念孙《读书杂志》、俞樾《诸子平议》。

## 构建

```bash
python3 scripts/build_ascii.py       # book/*.md → book/ascii/*.md（图占位换 raw 直链）
python3 scripts/build_llm_bundle.py  # FULL.md / index.json / llms.txt
python3 scripts/build_book.py        # docs/book.html、docs/index.html
python3 scripts/build_site.py        # docs/ch/*.html、sitemap、图另存
python3 scripts/gate.py              # 守门
```

一格一推：`python3 scripts/mz_publish.py --cid mz001 --ver 0.1.1 --name 亲士 --duan 归国宝不若献贤而进士 --slug gui-guo-bao --acts 6 --note "…"`
