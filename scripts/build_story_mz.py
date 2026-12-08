# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_mz.py            # 生成 DATA 里全部
      python3 scripts/build_story_mz.py mz012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · %(kind)s　MOZI</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot, kind="故事图", tlhead="一线 · 本年前后"):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">%s</div><div class="tl-track">%s</div></div>' % (tlhead, t)) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(kind=kind, title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}


DATA["mz001a"] = dict(
    title="亲士 · 论式图",
    sub="MZ001　卷一 立说　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（格言体，无「子墨子曰」）"), ("段", "六段"), ("表", "本 · 原 · 用"),
          ("底本", "孙诒让《墨子间诂》")],
    acts=[
        dict(h="命题：不存士则亡国", when="立论",
             ps=["全篇不发端于古事，不发端于天志，直接从一句否定判断起：「入国而不存其士，则亡国矣。」",
                 "三句递进：不存士→亡国；见贤不急→缓其君；缓贤忘士→未有能存者。三句皆用「否定＋后果」句式，不给例证，先立断言。"],
             dlg=[("墨子", "入国而不存其士，则亡国矣。见贤而不急，则缓其君矣。")],
             effect="<b>立断</b>先断后证：命题先行，证明在后。此为战国论说文的常法，亦本篇之骨架。",
             src="《墨子·亲士》首段"),
        dict(h="本：三子败而后成", when="本 · 古者圣王之事",
             ps=["晋文公出走而正天下，齐桓公去国而霸诸侯，越王句践遇吴王之丑而尚摄中国之贤君。",
                 "三人皆先败后成。墨子由此抽出两级：「太上无败，其次败而有以成。」把「败」编入成功序列。"],
             dlg=[("墨子", "三子之能达名成功于天下也，皆于其国抑而大丑也。")],
             effect="<b>证一</b>用「本」表：考之古事。所考者非圣王承平之事，而是三个人「败后复兴」之事——取例极准。",
             src="《墨子·亲士》第二段；文公、桓公、句践事见《左传》《国语》《史记》"),
        dict(h="原：我无安心，我无足心", when="转 · 心术",
             ps=["由「国」转到「人」：「非无安居也，我无安心也；非无足财也，我无足心也。」",
                 "于是有难易之辨：「君子自难而易彼，众人自易而难彼。」难易的分配，即人我关系的性质。",
                 "再进一层：「为其所难者，必得其所欲焉；未闻为其所欲，而免其所恶者也。」"],
             dlg=[("墨子", "君子自难而易彼，众人自易而难彼。")],
             effect="<b>转</b>此段不再论国，而论人。全篇由「政」转入「心术」，是文章的一大转折。",
             src="《墨子·亲士》第三段"),
        dict(h="驳：偪臣伤君，谄下伤上", when="驳 · 反面",
             ps=["从反面立：近幸之臣伤君，谄谀之下伤上。故「君必有弗弗之臣，上必有詻詻之下」。",
                 "若臣下重爵位而不言，则近臣喑、远臣吟，怨结民心；谄谀在侧，善议障塞，国危。",
                 "终以桀纣为反证：「桀纣不以其无天下之士邪？杀其身而丧天下。」"],
             dlg=[("墨子", "桀纣不以其无天下之士邪？杀其身而丧天下。")],
             effect="<b>驳</b>以「无士」解释亡国，把桀纣之亡从「暴虐」一解中拉出，归到「无人可用」。",
             src="《墨子·亲士》第四、五段"),
        dict(h="用：归国宝，不若献贤而进士", when="用 · 中国家百姓人民之利",
             ps=["五锥先利者先折，五刀先磨者先靡；甘井先竭，招木先伐，灵龟先灼，神蛇先暴。",
                 "于是四人并以所长致死：比干之殪以其抗，孟贲之杀以其勇，西施之沈以其美，吴起之裂以其事。",
                 "断曰：「太盛难守也。」——此句与「兼爱」之乐观不类，为全篇最冷的一笔。"],
             dlg=[("墨子", "故彼人者，寡不死其所长，故曰：太盛难守也。")],
             effect="<b>用</b>由「用士」推到「士之自守」：能者易折，故盛须守。此为「用」表中之反照。",
             src="《墨子·亲士》第六段"),
        dict(h="结：江河不恶小谷之满己", when="结 · 兼王之道",
             ps=["良弓难张而可及高入深，良马难乘而可任重致远，良才难令而可致君见尊——三喻皆言「难使而大用」。",
                 "江河不嫌小谷来满，故能大；江河之水非一源，千镒之裘非一狐之白：大者须容小、须合众。",
                 "终以「其直如矢，其平如砥，不足以覆万物」收：太直太平面者，不足以覆盖万物。"],
             dlg=[("墨子", "是故江河不恶小谷之满己也，故能大。")],
             effect="<b>结</b>全篇以「容」收，不以「严」收。此为「兼王之道」四字之所本，亦为读墨者最易忽略的一层。",
             src="《墨子·亲士》末段"),
    ],
    tl=[("命题", "不存士则亡国"), ("本", "三子败而成"), ("原", "自难而易彼"),
        ("驳", "桀纣无士"), ("用", "太盛难守"), ("结", "容小故大")],
    tlhead="一线 · 六段之序",
    after="此图所标之「本／原／用」，非墨子自标，乃本书依《非命上》三表之说追标。墨子立三表以绳他说，本篇却未明用三表——其「本」只取三事，其「原」只取一心，其「用」只取一喻，与十论诸篇的严整三表不同。此正是本篇「格言体」的证据：它像一部书的序言，而不像一篇论。",
    howto=["先看六段之序：命题—本—原—驳—用—结，与十论的「三表」结构不同。",
           "再看「本」段：所取三例皆是「败后复起」，非承平之圣王，取例极准。",
           "三看「原」段：全篇自此由国转人，由政转心术。",
           "四看「用」段：墨子在此忽作冷语，「太盛难守」四字，几与老子同口。",
           "五看「结」段：以「容」收，不以「严」收——这是墨学最少被引用的一层。"],
    foot="本书按：一篇之结构，即一篇之思想。亲士以「容」收，故其言士不以「忠」而以「能」。　润泽说 道可道之墨子 · MZ001",
    kind="论式图",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
