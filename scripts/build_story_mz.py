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

DATA["mz002a"] = dict(
    title="修身 · 论式图",
    sub="MZ002　卷一 立说　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（格言体，无「子墨子曰」）"), ("段", "六段"), ("法", "反之身 · 三关"),
          ("底本", "孙诒让《墨子间诂》")],
    acts=[
        dict(h="立本：战勇、丧哀、士行", when="命题",
             ps=["三句排比，一句一喻：战虽有阵，勇为本；丧虽有礼，哀为本；士虽有学，行为本。",
                 "三事不同科，所立之「本」却同指：末可丰，本不可不安。"],
             dlg=[("墨子", "君子战虽有陈，而勇为本焉；丧虽有礼，而哀为本焉；士虽有学，而行为本焉。")],
             effect="<b>立断</b>三喻共指一理，比直接下定义更硬：听者自己会把这三次「本」叠成一个「本」。",
             src="《墨子·修身》首段"),
        dict(h="次序：五组「无务」", when="推 · 由近及远",
             ps=["置本不安，无务丰末；近者不亲，无务来远；亲戚不附，无务外交；事无终始，无务多业；举物而暗，无务博闻。",
                 "五「无务」不是禁令，是次序：先做甲，才轮到乙。"],
             dlg=[("墨子", "是故置本不安者，无务丰末；近者不亲，无务来远。")],
             effect="<b>次序</b>五句由一身推到一国、由一事推到博闻，把「本末」变成一张可照做的先后表。",
             src="《墨子·修身》首段末"),
        dict(h="关卡：耳、口、心三关", when="法 · 反之身",
             ps=["修身见毁而反之身，故「怨省而行修」。",
                 "三关：谮慝之言无入之耳；批扞之声无出之口；杀伤之念无存之心。",
                 "三关守定，「虽有诋讦之民，无所依矣」——攻讦者找不到落脚处。"],
             dlg=[("墨子", "谮慝之言，无入之耳；批扞之声，无出之口；杀伤人之孩，无存之心。")],
             effect="<b>法</b>全篇最有操作性的一段：修身不是顿悟，是守三道关口。",
             src="《墨子·修身》第二段"),
        dict(h="验：贫廉、富义、生爱、死哀", when="验 · 四行",
             ps=["四行皆在特定处境中显现：贫才见廉，富才见义，生才见爱，死才见哀。",
                 "「四行者不可虚假，反之身者也」——判据不是别人的评价，是能不能回到自身来验。"],
             dlg=[("墨子", "贫则见廉，富则见义，生则见爱，死则见哀。")],
             effect="<b>验</b>把德目挂到四种处境上，德就不再是形容词，而是四种可被看见的反应。",
             src="《墨子·修身》第三段"),
        dict(h="择友：五条「不足与」", when="推 · 由己及人",
             ps=["志不强者智不达，言不信者行不果——两句先立人身上的两条硬杠。",
                 "据财不能分人者不足与友；守道不笃、遍物不博、辩是非不察者不足与游。",
                 "再以三喻收：本不固者末必危，雄而不修者其后必惰，原浊者流不清。"],
             dlg=[("墨子", "据财不能以分人者，不足与友；守道不笃、遍物不博、辩是非不察者，不足与游。")],
             effect="<b>择友</b>由「修身」转到「择交」：一个人修到何处，看他与谁游。",
             src="《墨子·修身》第四段"),
        dict(h="收：名不徒生，以身戴行", when="结",
             ps=["务言而缓行，虽辩必不听；多力而伐功，虽劳必不图。",
                 "慧者心辩而不繁说，多力而不伐功，此以名誉扬天下。",
                 "名不可简成，誉不可巧立——「君子以身戴行者也」。"],
             dlg=[("墨子", "名不可简而成也，誉不可巧而立也，君子以身戴行者也。")],
             effect="<b>结</b>「以身戴行」四字，是墨家修身与儒家修身的界石：德不是心中状态，是身上负载。",
             src="《墨子·修身》末段"),
    ],
    tl=[("立本", "战勇丧哀士行"), ("次序", "五组无务"), ("关卡", "耳目口心"),
        ("四行", "贫廉富义"), ("择友", "五不足与"), ("收", "以身戴行")],
    tlhead="一线 · 六段之序",
    after="此图所标「命题—次序—法—验—择友—结」，非墨子自标，乃本书依篇内文气追标。与《亲士》相较，两篇同为格言体，但《亲士》以「喻」收（江河容小），此篇以「身」收（以身戴行）：一篇向外，一篇向内。今本《墨子》以两篇开卷，编者之意或正在此。",
    howto=["先看首段三喻：战、丧、学三事不同科，所立之「本」同指一理。",
           "再看五「无务」：不是禁令，是次序表——先甲后乙，可照做。",
           "三看耳、口、心三关：这是本篇唯一可练的技术，不靠悟。",
           "四看四行：德目挂在四种处境上，才可被看见、可被验。",
           "五看末句「以身戴行」：墨家修身与儒家修身的分野，就在这四个字。"],
    foot="本书按：修身一篇，最不像墨子，也最见墨子——不谈心性，只谈负载。　润泽说 道可道之墨子 · MZ002",
    kind="论式图",
)

DATA["mz003a"] = dict(
    title="所染 · 论式图",
    sub="MZ003　卷一 立说　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（名单体）"), ("段", "六段"), ("法", "排比代论证"),
          ("底本", "孙诒让《墨子间诂》")],
    acts=[
        dict(h="起喻：见染丝者而叹", when="起喻",
             ps=["全篇不发议论，先写一景：墨子见染丝之人，因而叹。",
                 "叹辞三层：染于苍则苍，染于黄则黄；所入者变，其色亦变；五入毕而成五色。",
                 "三句皆言「色由所入」，不言「丝有本色」——此喻最狠处，在于它取消了「本色」。"],
             dlg=[("墨子", "染于苍则苍，染于黄则黄，所入者变，其色亦变。")],
             effect="<b>起喻</b>一句之喻，胜千言：丝本无色，色全由染。人性之辩，尽在此喻中。",
             src="《墨子·所染》首段"),
        dict(h="转：非独染丝，国亦有染", when="转",
             ps=["由染丝转到染国，只用一句「非独染丝然也，国亦有染」。",
                 "此句是全篇枢纽：喻不变，所染之体由丝变为国。"],
             dlg=[("墨子", "非独染丝然也，国亦有染。")],
             effect="<b>转</b>一喻两用，不必重立喻；战国说理文常用的「喻体转移」法。",
             src="《墨子·所染》第二段首"),
        dict(h="正列：四王染当", when="正 · 名单",
             ps=["舜、禹、汤、武王，各配二臣。四人皆「所染当」，故「王天下，立为天子，功名蔽天地」。",
                 "名单不评其人，只列其臣；不说道理，只说结果。"],
             dlg=[("墨子", "此四王者，所染当，故王天下，立为天子，功名蔽天地。")],
             effect="<b>正列</b>四组正例，全用「人—臣—果」三层格式，是可照抄的模板。",
             src="《墨子·所染》第二段"),
        dict(h="反列：四王染不当", when="反 · 名单",
             ps=["桀、纣、厉王、幽王，亦各配二臣。四人皆「所染不当」，故「国残身死，为天下僇」。",
                 "正反两组同为四人、同为二臣，格式全对称——这是排比，不是论证。"],
             dlg=[("墨子", "此四王者，所染不当，故国残身死，为天下僇。")],
             effect="<b>反列</b>正反两组同构，读者一见即比；理不说而出。",
             src="《墨子·所染》第三段"),
        dict(h="再列：五君染当、六君染不当", when="再列 · 扩围",
             ps=["由「王」扩到「君」：齐桓、晋文、楚庄、阖闾、句践，五人染当而霸诸侯。",
                 "范吉射、中行寅、夫差、智伯瑶、中山尚、宋康，六人染不当而国残身死。",
                 "六君之中，智伯瑶非无才，其亡在「愎」——愎者，身边无人敢逆。"],
             dlg=[("墨子", "此六君者所染不当，故国家残亡，身为刑戮，宗庙破灭，绝无后类。")],
             effect="<b>扩围</b>由王及君，由古及近；名单愈长，理愈不可驳。",
             src="《墨子·所染》第四、五段"),
        dict(h="断：行理性于染当", when="断 · 用",
             ps=["全篇只有一句抽象判断：「凡君之所以安者何也？以其行理也。行理性于染当。」",
                 "由此得出治法：「善为君者，劳于论人，而佚于治事。」",
                 "把「所染」这件看似交友之事，落到「择人」这件治国之事上。"],
             dlg=[("墨子", "行理性于染当。故善为君者，劳于论人，而佚于治事。")],
             effect="<b>断</b>「行理生于染当」一句，把道德还原为环境；「劳于论人」四字，是全篇落点。",
             src="《墨子·所染》末段"),
    ],
    tl=[("起喻", "染丝而叹"), ("转", "国亦有染"), ("正列", "四王染当"),
        ("反列", "四王不当"), ("扩围", "五君六君"), ("断", "行理性于染当")],
    tlhead="一线 · 六段之序",
    after="此图所标「起喻—转—正列—反列—扩围—断」，非墨子自标，乃本书依篇内文气追标。全篇无一句推理，只四张名单对列；其说服力不来自论证，而来自「对称」。读者若觉其理甚明，须知此「明」是排比造出来的，不是推出来的——这也正是它可被《吕氏春秋》整篇移植的原因。",
    howto=["先看首段之喻：丝本无色，色由所入——此喻已含全部结论。",
           "再看「非独染丝然也，国亦有染」一句：喻体转移，全篇枢纽。",
           "三看四组名单的对称：同为四人、同为二臣、正反同构。",
           "四看「二人」之制：一人为亲，二人为势，同恶则无人相纠。",
           "五看末段「劳于论人，佚于治事」：把所染落到择人，才是此篇的用处。"],
    foot="本书按：所染一篇，说理最浅而服人最深——因为它不辩，只列。　润泽说 道可道之墨子 · MZ003",
    kind="论式图",
)

DATA["mz004a"] = dict(
    title="法仪 · 论式图",
    sub="MZ004　卷一 立说　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（有「子墨子曰」）"), ("段", "六段"), ("法", "三否 · 以排比代证明"),
          ("底本", "孙诒让《墨子间诂》")],
    acts=[
        dict(h="立命题：无法仪则事不成", when="命题",
             ps=["发端即断：天下从事者，不可以无法仪。复以「无有也」三字封死：无法仪而事能成者，无有。",
                 "然后分两层收：上至将相有法，下至百工有法——无一类人可无法。"],
             dlg=[("墨子", "天下从事者，不可以无法仪。无法仪而其事能成者，无有也。")],
             effect="<b>立断</b>以「无有也」作绝对断言，先封退路，再举实例。",
             src="《墨子·法仪》首段"),
        dict(h="百工五法：矩规绳县水", when="证 · 具体",
             ps=["为方以矩，为圆以规，直以绳，正以县，平以水——五件工具，五种几何性质。",
                 "巧者能中，拙者虽不能中，放依以从事，犹逾己：照着尺子做，总胜过瞎做。"],
             dlg=[("墨子", "巧者能中之，不巧者虽不能中，放依以从事，犹逾己。")],
             effect="<b>证</b>以最卑微者的「有法」，反衬最尊贵者的「无法」——把尺度倒过来量人。",
             src="《墨子·法仪》首段"),
        dict(h="反讥：治天下不如百工", when="转 · 讥",
             ps=["一句极重的讥评：「今大者治天下，其次治大国，而无法所度，此不若百工之智也。」",
                 "「不若百工之智」六字，是墨子最不客气的一笔——不是「德不如」，是「智不如」。"],
             dlg=[("墨子", "此不若百工之智也。")],
             effect="<b>讥</b>把「治法」问题，转成「有无见识」问题；问题一转，答案逼出。",
             src="《墨子·法仪》第二段"),
        dict(h="三否：父母、学、君皆不可法", when="驳 · 排比",
             ps=["三问皆以「奚若」收，三答皆以「天下之为某者众，而仁者寡」起，皆以「法不仁，不可以为法」结。",
                 "同一句式重复三次，其力不在论证，在节奏：读者来不及反驳，已被说服。",
                 "结句「故父母、学、君三者，莫可以为治法」——把「以人为法」整条路堵死。"],
             dlg=[("墨子", "法不仁，不可以为法。故父母、学、君三者，莫可以为治法。")],
             effect="<b>驳</b>此段是先秦对「以人为法」最彻底的一次否定：多数不等于可法，位高不等于可法。",
             src="《墨子·法仪》第三段"),
        dict(h="正立：莫若法天", when="立 · 三德三无",
             ps=["天的三德：行广、施厚、明久；三无：无私、不德、不衰。三者皆可普遍化，故可为法。",
                 "既以天为法，则「动作有为必度于天」：天所欲则为之，天所不欲则止。",
                 "此即墨学「法」的源头：法不出于人，而出于天。"],
             dlg=[("墨子", "天之行广而无私，其施厚而不德，其明久而不衰，故圣王法之。")],
             effect="<b>立</b>「广、厚、久」三条，是中国文字中对「普遍性」最早的一组描述。",
             src="《墨子·法仪》第四段"),
        dict(h="验：天欲兼爱，禹汤得福", when="验 · 三表之用",
             ps=["天何欲何恶？欲人相爱相利，不欲人相恶相贼。其证三步：天兼爱之—兼利之—兼有兼食之。",
                 "人皆祭天，故天兼有兼食天下；既兼有兼食，则必欲人相爱相利。",
                 "两名单作验：禹汤文武利人多而天福之，桀纣幽厉贼人多而天祸之。"],
             dlg=[("墨子", "爱人利人者，天必福之；恶人贼人者，天必祸之。")],
             effect="<b>验</b>由「祭天」推「天心」，是墨学最要紧也最脆弱的一步：祭天之事，可否证天之心？",
             src="《墨子·法仪》末段"),
    ],
    tl=[("命题", "无法仪则事不成"), ("证", "百工五法"), ("讥", "不如百工之智"),
        ("驳", "父母学君皆否"), ("立", "莫若法天"), ("验", "禹汤得福")],
    tlhead="一线 · 六段之序",
    after="此图所标「命题—证—讥—驳—立—验」，非墨子自标，乃本书依篇内文气追标。全篇最见功力处不在「法天」之立，而在「三否」之驳：三问三否，同一句式三复，读者未及思而先服。此法可服人，亦可自蔽——墨子未及问「众而仁者寡」是否亦可用于「天」，此即其论证的缺口。",
    howto=["先看首段「无有也」三字：这是封死退路的断言法。",
           "再看百工五法：矩规绳县水，五种几何性质，无一虚设。",
           "三看「不如百工之智」一句：把道德问题转成见识问题。",
           "四看三否的重复句式：排比之力，大于论证之力，此为战国说理第三法。",
           "五看末段三步推：兼爱—兼利—兼有兼食，一步比一步弱，缺口在最后一步。"],
    foot="本书按：法仪一篇，立「法」于天，而「法」之内容极简——相爱相利而已。简则可行，亦简则易倾。　润泽说 道可道之墨子 · MZ004",
    kind="论式图",
)

DATA["mz005a"] = dict(
    title="七患 · 论式图",
    sub="MZ005　卷一 立说　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（条列体）"), ("段", "六段"), ("法", "列目 · 之以史"),
          ("底本", "孙诒让《墨子间诂》")],
    acts=[
        dict(h="列目：国有七患", when="列目",
             ps=["七条，各以「一患也」至「七患也」收：城不守而治宫室；边国至境四邻莫救；民力尽于无用、财宝虚于待客；仕者持禄、臣慑不敢拂；自以为圣智而不问事；所信不忠、所忠不信；菽粟不足、赏罚失灵。",
                 "七条自「工程错置」起，至「粮储破产」终：由外而内、由显而隐、由缓而急。"],
             dlg=[("墨子", "国有七患。七患者何？")],
             effect="<b>列目</b>不发议论，先开清单——清单即论证：七条并列，其序即其理。",
             src="《墨子·七患》首段"),
        dict(h="下断：居国必无社稷", when="断",
             ps=["两句对举，一句断国，一句断城：「以七患居国，必无社稷；以七患守城，敌至国倾。」",
                 "再补一句「七患之所当，国必有殃」——七患无论落在哪一条，国皆有殃。"],
             dlg=[("墨子", "以七患居国，必无社稷；以七患守城，敌至国倾。")],
             effect="<b>断</b>以「必无」「必倾」封死，不留转圜余地；此为墨家断语之常法。",
             src="《墨子·七患》首段末"),
        dict(h="转食：五谷五级与损禄五等", when="转 · 粮政",
             ps=["由政病转粮政：「五谷者，民之所仰也，君之所以为养也。」民无仰则君无养。",
                 "五谷不收分五级：馑、旱、凶、馈、饥；损禄分五等：减五分之一至尽无禄。",
                 "灾有轻重，则共担有等差——古代最早成体系的荒政减俸表之一。"],
             dlg=[("墨子", "一谷不收谓之馑，二谷不收谓之旱，三谷不收谓之凶，四谷不收谓之馈，五谷不收谓之饥。")],
             effect="<b>转</b>由「政」入「粮」，全篇重心一转；此段最见墨家「可操作」的一面。",
             src="《墨子·七患》第二段"),
        dict(h="指源：极赏无功，府库虚耗", when="指源",
             ps=["四个「以」字句：极赏赐无功；虚府库备车马衣裘奇怪；苦役徒治宫室观乐；百姓苦劳而君弗恤。",
                 "「此皆足以为患于国」——四者非七患之外的第八患，而是七患的「成因」。"],
             dlg=[("墨子", "百姓苦其劳，而君弗恤，此皆足以为患于国。")],
             effect="<b>指源</b>七患是「症」，此段是「因」；由症及因，清单才有用。",
             src="《墨子·七患》第三段"),
        dict(h="证史：桀纣有富贵而无备", when="证 · 本",
             ps=["桀无待汤之备故放，纣无待武王之备故杀。",
                 "「桀纣贵为天子，富有天下，然而皆灭亡于百里之君者，何也？有富贵而不为备也。」",
                 "此句把「富贵」与「安全」分开：富不等于安，安须有备。"],
             dlg=[("墨子", "有富贵而不为备也。故曰：备者，国之重也。")],
             effect="<b>证</b>以两个亡国之君反证「备」之不可无；例极硬，理极简。",
             src="《墨子·七患》第四段"),
        dict(h="收：食兵城三具与国备", when="结",
             ps=["三具：食者国之宝，兵者国之爪，城者所以自守。",
                 "再分「常」与「暴」：常役修城则民劳而不伤，常征收赋则民费而不病；民所苦者，苦于厚作敛。",
                 "终引《周书》：国无三年之食者，国非其国也——此之谓国备。"],
             dlg=[("墨子", "食者，国之宝也；兵者，国之爪也；城者，所以自守也。")],
             effect="<b>结</b>由「备」收于「三年之食」，把抽象之「备」落成一个可数的标准：三年。",
             src="《墨子·七患》末段；《周书》语"),
    ],
    tl=[("列目", "七患"), ("断", "必无社稷"), ("转", "五谷五级"),
        ("指源", "极赏无功"), ("证", "桀纣无备"), ("结", "三年之食")],
    tlhead="一线 · 六段之序",
    after="此图所标「列目—断—转—指源—证—结」，非墨子自标，乃本书依篇内文气追标。全篇最可注意者，是它把「亡国」拆成了七条可数的病，再拆成四个可查的因，最后落成一个可验的数：三年之食。先秦论政之文，少有如此「可操作」者。",
    howto=["先看七患之序：由工程错置到粮储破产，其序即其理。",
           "再看两句断语：居国必无社稷／守城敌至国倾——一内一外，封死退路。",
           "三看五级损禄：灾有轻重则共担有等差，这是荒政的算法。",
           "四看「指源」四句：七患是症，此四者是因。",
           "五看末句「三年之食」：抽象的「备」，落成一个可数的标准。"],
    foot="本书按：七患一篇，不谈心性，只数病目——墨家之「工程性」，此篇最显。　润泽说 道可道之墨子 · MZ005",
    kind="论式图",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
