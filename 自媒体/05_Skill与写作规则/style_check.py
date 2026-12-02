#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《AI进化论》文风自检脚本

用法：
    python3 style_check.py <稿件文件> [--strict]

检查 12 项，按《AI进化论》六维实测基线判定。
基线来自三份原稿 363 句：中位句长 27 字，≤15字占 21%，>30字占 44%，
转折词 40 处（约每 9 句一次），第一人称"我" 62 次，数字每百字约 1 个。

--strict：正片模式（15 分钟卡死），把 WARN 也计入退出码。
"""

import re
import sys
import os
import statistics

# ── 基线阈值（源自实测，勿凭感觉改） ─────────────────────────
BASELINE = {
    "median_len": (22, 34),      # 中位句长合理区间
    "short_ratio_max": 0.45,     # ≤15字短句占比上限（超了=碎成PPT）
    "long_ratio_max": 0.60,      # >30字长句占比上限
    "max_comma_gap": 20,         # 相邻气口之间最大字数（原稿实测最长气口段约19字）
    "gap_fail_ratio": 0.25,      # 无气口长句占比超过此值判 FAIL
    "turn_per_sent": (6, 18),    # 每几句一次转折（原稿：预言12、脑机/看见约9）
    "first_person_min": 15,      # "我"最少出现次数
    "num_per_100": (0.5, 3.0),   # 数字密度
    "last_sent_max": 32,         # 结尾最后一句字数上限（原稿最长28字）
    "question_warn_at": 0.30,    # 问句占比高于此值时提示（非错误）
}

# 口播换气点：逗号顿号分号之外，冒号、引号开合、破折号、省略号同样是气口
BREATH_CHARS = r"[，,、；;：:—…“”\"'‘’]"

# ── 禁用词 ─────────────────────────────────────────────
BANNED = {
    "互联网黑话": ["赋能", "抓手", "闭环", "底层逻辑", "降维打击", "颗粒度",
                 "生态位", "心智模型", "打法", "拉通", "对齐一下"],
    "AI吹捧": ["太强了", "封神", "颠覆一切", "未来已来", "王炸", "天花板",
              "炸裂", "史诗级", "秒杀全场"],
    "AI恐慌": ["人类要完", "细思极恐", "要被取代了", "失业潮", "末日"],
    "讲解套话": ["综上所述", "总而言之", "让我们一起来看看吧", "接下来我将为大家",
               "众所周知", "不言而喻", "毋庸置疑"],
    "寒暄称呼": ["大家好", "欢迎收看", "家人们", "宝子们", "兄弟们", "各位观众朋友"],
    "书面转折": ["然而，此外", "不仅如此，而且"],
    "裸CTA": ["记得点赞关注哦", "点个赞吧", "关注不迷路", "一键三连哦"],
}

# ── 必备元素 ───────────────────────────────────────────
REQUIRED = {
    "固定片头": r"这里是\s*[《]?\s*AI\s*进化论",
    # 原稿实填：「让我们 AI 的彩票预测问题开始」／「从这枚大脑推动的光标开始」
    # ——「从」字可省，关键是有"开始，走进第N期"这个结构。
    "片头回填X": r"从.{1,30}?开始[，,].{0,10}?走进第|(?:让我们|我们).{1,30}开始[，,].{0,10}?走进第",
    "走进第N期": r"走进第.{1,4}期|第.{1,4}期节目",
    "回收开头": r"还记得|你还记得|记得开头",
}
# 这些在录音稿里常被单独剪掉，缺失只提示不算失败
SOFT_REQUIRED = {
    "CTA理由(算力预算)": r"算力预算",
    "署名收尾": r"我是\s*GenJi|我是\s*根基|下期再见",
}

# 标注类文本，分析前剔除
STRIP_PATTERNS = [
    r"【资料链接】[^\n]*", r"【论文原图】[^\n]*", r"HYPERLINK[^\n]*",
    r"\[[^\]]*\]\([^)]*\)", r"https?://\S+",
]
# 括号内的表演指令（保留计数用途，但从句长分析中剔除）
STAGE_MARK = r"[（(][^）)]{0,40}[）)]"


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def strip_annotations(text):
    """剔除非口播标注，得到纯口播正文。"""
    t = text
    for p in STRIP_PATTERNS:
        t = re.sub(p, "", t)
    return t


def normalize_length(s):
    """句长计算：中文按字，连续英文/数字串按 1 个词。"""
    s = re.sub(r"[A-Za-z0-9][A-Za-z0-9\.\+\-_%×/=]*", "X", s)
    s = re.sub(r"[\s，,、；;：:“”\"''（）()\[\]【】\-—~～·…\*#>]", "", s)
    return len(s)


def split_sentences(text):
    """切句，返回 [(句子原文, 词化长度, 逗号气口数)]"""
    body = re.sub(STAGE_MARK, "", text)
    body = body.replace("\n", "。")
    parts = re.split(r"[。！？!?…]+", body)
    out = []
    for p in parts:
        raw = p.strip()
        if not raw:
            continue
        commas = len(re.findall(BREATH_CHARS, raw))
        n = normalize_length(raw)
        if n >= 2:
            out.append((raw, n, commas))
    return out


def paragraphs(text):
    body = re.sub(STAGE_MARK, "", text)
    return [p.strip() for p in body.split("\n") if p.strip()]


def max_comma_gap(sentence):
    """一句之内，相邻换气点之间的最大字数。
    换气点包含逗号顿号分号冒号、引号开合、破折号、省略号——
    这些在口播时都是真实的呼吸位，只按逗号算会大量误报。"""
    segs = re.split(BREATH_CHARS, sentence)
    segs = [s for s in segs if s.strip()]
    if not segs:
        return normalize_length(sentence)
    return max(normalize_length(s) for s in segs)


class Report:
    def __init__(self):
        self.rows = []
        self.fails = 0
        self.warns = 0

    def add(self, status, name, detail):
        self.rows.append((status, name, detail))
        if status == "FAIL":
            self.fails += 1
        elif status == "WARN":
            self.warns += 1

    def render(self):
        icon = {"PASS": "✅", "WARN": "⚠️ ", "FAIL": "❌", "INFO": "📌"}
        lines = []
        for st, name, detail in self.rows:
            lines.append(f"{icon[st]} {name}")
            for d in detail if isinstance(detail, list) else [detail]:
                if d:
                    lines.append(f"     {d}")
        return "\n".join(lines)


def check(path, strict=False):
    raw = read_text(path)
    text = strip_annotations(raw)
    body = re.sub(STAGE_MARK, "", text)
    sents = split_sentences(text)
    rep = Report()

    if not sents:
        rep.add("FAIL", "无法解析出句子", "文件为空或全是标注，请检查。")
        return rep

    lens = [n for _, n, _ in sents]
    total_chars = len(re.sub(r"\s", "", body))

    # ── 1. 句长分布 ────────────────────────────────
    med = statistics.median(lens)
    lo, hi = BASELINE["median_len"]
    short_r = sum(1 for x in lens if x <= 15) / len(lens)
    long_r = sum(1 for x in lens if x > 30) / len(lens)
    st = "PASS" if lo <= med <= hi else "FAIL"
    rep.add(st, f"中位句长 {med:.0f} 字（基线 {lo}–{hi}）", [
        f"句数 {len(sents)}，均值 {statistics.mean(lens):.1f}，最长 {max(lens)} 字",
        f"≤15字 {short_r*100:.0f}%（基线约21%，上限{BASELINE['short_ratio_max']*100:.0f}%）"
        f"｜16–30字 {sum(1 for x in lens if 16<=x<=30)/len(lens)*100:.0f}%"
        f"｜>30字 {long_r*100:.0f}%（上限{BASELINE['long_ratio_max']*100:.0f}%）",
        "" if lo <= med <= hi else
        ("→ 偏短：这是口播稿不是PPT要点，长句照写，靠逗号气口换气。" if med < lo else
         "→ 偏长：句子可以长，但每8–12字要给一个逗号气口，念不动的地方加逗号。"),
    ])

    if short_r > BASELINE["short_ratio_max"]:
        rep.add("FAIL", f"短句占比过高 {short_r*100:.0f}%", [
            "→ 疑似按'15字上限'机械劈句。本风格中位句长27字、44%超30字，",
            "  短句只做段尾判决，不是常态。请把连续短句合并回带气口的长句。"])

    # ── 2. 逗号气口 ────────────────────────────────
    gap_lim = BASELINE["max_comma_gap"]
    breathless = []
    for raw_s, n, c in sents:
        if n > gap_lim and max_comma_gap(raw_s) > gap_lim:
            breathless.append((raw_s, max_comma_gap(raw_s)))
    ratio = len(breathless) / len(sents)
    st = "PASS" if ratio <= 0.15 else ("WARN" if ratio <= BASELINE["gap_fail_ratio"] else "FAIL")
    detail = [f"{len(breathless)}/{len(sents)} 句超过 {gap_lim} 字仍无气口（占 {ratio*100:.0f}%，"
              f"FAIL 线 {BASELINE['gap_fail_ratio']*100:.0f}%）"]
    for s, g in breathless[:3]:
        detail.append(f"→ [{g}字无气口] {s[:46]}{'…' if len(s) > 46 else ''}")
    if breathless:
        detail.append("  修法：加逗号，不是删字。念一遍，念不下去处断气口。")
    rep.add(st, f"逗号气口密度（每8–{gap_lim}字一个换气点）", detail)

    # ── 3. 段落收口短句 ─────────────────────────────
    # 注意：这项检查依赖换行承载口播节奏。
    # 《预言》109段/《脑机》86段 = 一句一行，换行是作者的节奏标记，检查有效；
    # 《看见》仅7段 = 整块文本，换行只是 docx 排版，检查无效会误报。
    # 故先判断排版类型：每段中位句数 ≤3 才认为换行承载节奏。
    paras = paragraphs(text)
    sent_counts = sorted(len(split_sentences(p)) for p in paras) or [0]
    median_per_para = statistics.median(sent_counts)
    rhythm_segmented = median_per_para <= 3

    if not rhythm_segmented:
        rep.add("INFO", "段尾短句判决（本篇不适用）", [
            f"每段中位 {median_per_para:.0f} 句，属整块排版——换行不承载口播节奏。",
            "→ 此项跳过。规律本身仍成立：长句铺信息，短句下判决，判决只放收口。",
            "  交付录音稿时请按口播节奏分行，届时此项自动生效。",
        ])
    else:
        checked, bad = 0, []
        for p in paras:
            ps = split_sentences(p)
            if len(ps) < 3:
                continue
            checked += 1
            last_raw, last_n, _ = ps[-1]
            if last_n > 15:
                bad.append((last_raw, last_n))
        # 样本过小时（如《预言》仅4个多句段落）比例失真，降级为提示不判 WARN
        if checked < 5:
            st = "INFO"
        else:
            st = "PASS" if len(bad) / checked <= 0.4 else "WARN"
        detail = [f"多句段落 {checked} 个，收口非短句 {len(bad)} 个（每段中位 {median_per_para:.0f} 句，节奏分行有效）"]
        if checked < 5:
            detail.append(f"  样本仅 {checked} 段，比例参考意义有限，此项列为提示。")
        for s, n in bad[:3]:
            detail.append(f"→ [{n}字] {s[:40]}{'…' if len(s) > 40 else ''}")
        if bad:
            detail.append("  规律：长句铺信息，短句下判决。判决句只能放段尾。")
        rep.add(st, "段尾短句判决", detail)

    # ── 4. 禁用词 ──────────────────────────────────
    hits = []
    for cat, words in BANNED.items():
        for w in words:
            for m in re.finditer(re.escape(w), body):
                ctx = body[max(0, m.start()-14):m.end()+14].replace("\n", " ")
                hits.append((cat, w, ctx))
    st = "PASS" if not hits else "FAIL"
    detail = [f"命中 {len(hits)} 处"] if hits else ["零命中"]
    for cat, w, ctx in hits[:6]:
        detail.append(f"→ [{cat}] {w}：…{ctx}…")
    if len(hits) > 6:
        detail.append(f"  另有 {len(hits)-6} 处")
    rep.add(st, "禁用词（黑话/吹捧/恐慌/套话/寒暄/裸CTA）", detail)

    # ── 5. 必备元素（硬性） ─────────────────────────
    missing = [k for k, p in REQUIRED.items() if not re.search(p, text)]
    st = "PASS" if not missing else "FAIL"
    detail = [f"硬性项缺失：{'、'.join(missing)}"] if missing else [f"{len(REQUIRED)} 项齐全"]
    if "固定片头" in missing:
        detail.append("  应含：「这里是《AI进化论》：一档探索 AI 核心机制与能力边界的栏目。」")
    if "片头回填X" in missing or "走进第N期" in missing:
        detail.append("  应含：「让我们从[开头那个物件]开始，走进第N期节目——《双字名》。」")
        detail.append("  原稿实填：「AI 的彩票预测问题」／「这枚大脑推动的光标」／「这场实验」")
    if "回收开头" in missing:
        detail.append("  进结尾前须显式回收开头：「还记得…吗？」（原稿 3/3 全中）")
    rep.add(st, "必备元素·硬性（片头/回填X/期数/回收开头）", detail)

    # ── 5b. 必备元素（提示项，录音稿常被剪掉） ────────
    soft_missing = [k for k, p in SOFT_REQUIRED.items() if not re.search(p, text)]
    st = "PASS" if not soft_missing else "WARN"
    detail = ([f"提示项缺失：{'、'.join(soft_missing)}"] if soft_missing
              else [f"{len(SOFT_REQUIRED)} 项齐全"])
    if "CTA理由(算力预算)" in soft_missing:
        detail.append("  完整成片须含 CTA 及理由：「这将成为我们硬核研究的算力预算」")
        detail.append("  （纯录音稿常把 CTA 单独剪出，此时缺失属正常）")
    if "署名收尾" in soft_missing:
        detail.append("  完整成片须含：「我是 GenJi，我们下期再见。」")
    rep.add(st, "必备元素·提示（CTA理由/署名收尾）", detail)

    # ── 6.「这，就是」逗号完整性 ─────────────────────
    with_comma = len(re.findall(r"这[，,]\s*就是", body))
    no_comma = len(re.findall(r"这就是", body))
    total_naming = with_comma + no_comma
    # 命名仪式不是每篇必备；「这，就是」与「这就是」原稿都出现（《脑机》用带逗号版，
    # 《预言》用不带逗号版），两种均合规，故不作硬性/警告判定，只报告分布供参考。
    st = "PASS"
    rep.add(st, f"命名仪式「这，就是 X」（{total_naming} 处命名）", [
        f"带逗号 {with_comma} 处｜逗号丢失 {no_comma} 处",
        "" if total_naming == 0 or with_comma > 0 else
        "→ 出现术语挂牌时优先用「这，就是 X」，中间的逗号是重音标记不是语法。",
        "  顺序检查：术语挂牌前必须有比喻或完整推导，不能先甩术语再解释。",
    ])

    # ── 7. 转折密度 ────────────────────────────────
    turns = len(re.findall(r"但|可是|不过|然而", body))
    per = len(sents) / turns if turns else 999
    lo, hi = BASELINE["turn_per_sent"]
    st = "PASS" if lo <= per <= hi else ("WARN" if turns else "FAIL")
    rep.add(st, f"转折密度：每 {per:.0f} 句一次（基线 {lo}–{hi}）", [
        f"「但/可/不过/然而」{turns} 处｜「所以」{len(re.findall('所以', body))} 处"
        f"｜「于是」{len(re.findall('于是', body))} 处",
        "" if lo <= per <= hi else
        ("→ 转折太少：观众会在同一层信息里待太久。" if per > hi else
         "→ 转折太密：每次转折应把同一件事往下推一层，不是换话题。"),
        "  分级检查：中段用L1拦截/L2反问，章节交界用L3尺度跃迁，结尾用L4重新定义。",
    ])

    # ── 8. 失败驱动链 ───────────────────────────────
    fail_marks = re.findall(r"但它还是不够好|但这还不够|但问题在于|可它.{0,12}有限|"
                            r"束手无策|它会懵|不够好|暴露了一个问题|出了难题|"
                            r"注定失败|没戏了|做不到|失败", body)
    push_marks = re.findall(r"于是|所以，人们|人们开始|人们开始意识到|团队想到", body)
    st = "PASS" if len(fail_marks) >= 3 and push_marks else "WARN"
    rep.add(st, "失败驱动链（技术史承重墙）", [
        f"失败/局限表述 {len(fail_marks)} 处｜「于是/人们开始」推进 {len(push_marks)} 处",
        "" if st == "PASS" else
        "→ 每次技术升级前必须写清上一代为什么不够，并接一句「于是，人们开始…」。"
        "没有失败驱动的技术史只是年表播报。",
        "  另检：有无第一人称亲测环节？失败素材是否照播？没有翻车的稿子不可信。",
    ])

    # ── 9. 第一人称与比喻 ───────────────────────────
    me = len(re.findall(r"我", body))
    metaphor = len(re.findall(r"就像|好比|想象成|你可以把.{0,20}想象|相当于一个|"
                              r"更像|像是一", body))
    st = "PASS" if me >= BASELINE["first_person_min"] and metaphor >= 3 else "WARN"
    rep.add(st, f"第一人称 {me} 次｜比喻 {metaphor} 处", [
        f"基线：'我'≥{BASELINE['first_person_min']}（原稿62次），比喻≥3（原稿14处）",
        "" if metaphor >= 3 else "→ 每个抽象概念需配一个物理可视、带尺寸数量的比喻。",
        "  比喻三铁律：物理可视 / 带尺寸或数量 / 一个榨到底不换第二个。",
        "  人称滑动：我（动手）→ 人们/研究者（技术史）→ 我们/你（结尾）。",
    ])

    # ── 10. 数字密度 ───────────────────────────────
    nums = re.findall(r"\d+(?:\.\d+)?", body)
    density = len(nums) / max(total_chars, 1) * 100
    lo, hi = BASELINE["num_per_100"]
    vague_words = re.findall(r"大幅提升|显著提高|很多|大量|约一半|非常小|极其|"
                             r"大幅|显著|许多|极大", body)
    vague = len(vague_words)
    # 原稿本身也保留少量模糊量词（《预言》3处/4253字 ≈ 0.7/千字），
    # 故按每千字容差判定，而非要求零命中。
    vague_per_1k = vague / max(total_chars, 1) * 1000
    vague_ok = vague_per_1k <= 1.5
    in_range = lo <= density <= hi
    st = "PASS" if in_range and vague_ok else "WARN"
    rep.add(st, f"数字密度 每百字 {density:.1f} 个（基线 {lo}–{hi}）", [
        f"数字 {len(nums)} 个｜正文 {total_chars} 字｜"
        f"模糊量词 {vague} 处（{vague_per_1k:.1f}/千字，容差 1.5）",
        "" if vague_ok else
        f"→ 模糊量词偏多：{'、'.join(sorted(set(vague_words))[:5])}。改成带单位和小数位的具体数字。",
        "" if in_range else "→ 数字密度偏离基线，检查是否缺实证数据或数字堆砌。",
        "  关键处做量级对撞：「孩子只看一眼就能分辨，看过几千亿眼的 AI 竟然看蒙了。」",
    ])

    # ── 11. 结尾 ───────────────────────────────────
    detail = []
    ok = True
    CTA_RE = r"三连|充电|下期再见|算力预算"
    # 在全文范围找 CTA，不能只看最后几句：
    # 《看见》的 CTA 之后还挂着整段"下期预告"，只看末尾会误取预告末句当收束句。
    cta_idx = next((i for i, (s, n, c) in enumerate(sents)
                    if re.search(CTA_RE, s)), None)
    if cta_idx is not None and cta_idx > 0:
        final = sents[cta_idx - 1]
        tail_window = sents[max(0, cta_idx - 8):cta_idx]
    else:
        final = sents[-1]
        tail_window = sents[-8:]

    fs, fn, _ = final
    too_long = fn > BASELINE["last_sent_max"]
    has_you = bool(re.search(r"你|我们|每个人", fs))
    has_image = bool(re.search(r"云|光|窗|门|出口|听见|看懂|呼吸|星空|涟漪|重量|"
                               r"抵达|回声|陀螺|沙漏|望远镜|X光|种子|土壤|"
                               r"看见|守望|守护|远方|潮汐|春天|不止", fs))
    if too_long or not has_you:
        ok = False
    detail = [
        f"收束句：「{fs[:50]}{'…' if len(fs) > 50 else ''}」（{fn} 字）",
        f"  ① 短（≤{BASELINE['last_sent_max']}字）：{'✅' if not too_long else '❌ 太长'}",
        f"  ② 有意象：{'✅' if has_image else '⚠️ 未检出物理意象，请人工确认'}",
        f"  ③ 人称是'你'或'我们'：{'✅' if has_you else '❌ 不是'}",
    ]
    if cta_idx is None:
        detail.append("⚠️ 全文未找到 CTA，收束句按末句判定（录音稿常见，成片需补）。")
    # 下期预告属合法结构，单独报告，不参与结尾判定
    if re.search(r"敬请期待|下期.{0,10}(节目|AI进化论)|在下一期", text):
        detail.append("ℹ️ 检出下期预告段（合法结构，位于 CTA 之后，不计入结尾判定）。")

    # 结尾是否在复述知识点
    tail_text = " ".join(s for s, n, c in tail_window)
    tech_recap = len(re.findall(r"今天我们(学|讲)|我们介绍了|总结一下|回顾了|"
                                r"从.{2,12}到.{2,12}，我们学", tail_text))
    if tech_recap:
        ok = False
        detail.append("❌ 结尾疑似复述知识点清单。结尾只回答'人和 AI 各站在哪里'。")
    if re.search(r"未来已来|拭目以待|科技改变生活|让我们共同期待", tail_text):
        ok = False
        detail.append("❌ 结尾出现宏大空话。禁止。")
    detail.append("  三段核对：① 升维（技术→人的问题）② 拒绝悲观式重定义 ③ 意象落地")
    rep.add("PASS" if ok else "FAIL", "结尾质量", detail)

    # ── 12. 问句密度（提示项） ──────────────────────
    q = len(re.findall(r"[？?]", body))
    qr = q / max(len(sents), 1)
    st = "WARN" if qr > BASELINE["question_warn_at"] else "PASS"
    rep.add(st, f"问句占比 {qr*100:.0f}%（{q} 处）", [
        "单线索编年史结构基线 10–15%（《预言》《看见》各11%）；",
        "多难题递进结构可到 40%（《脑机》43%，六连环问）。",
        "" if qr <= BASELINE["question_warn_at"] else
        "→ 若本片不是多难题递进结构，问句偏多，会显得絮叨。",
    ])

    # ── 终检三问 ───────────────────────────────────
    rep.add("INFO", "终检三问（一票否决，人工回答）", [
        "① 把开头换到任何一期同类节目，还能用吗？能用 → 推翻重写。",
        "② 结尾在复述知识点吗？是 → 改成回答'人和 AI 各站在哪里'。",
        "③ 全稿有没有一句在嘲笑 AI 或吓唬观众？有 → 删掉。",
    ])

    return rep


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--strict" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    path = args[0]
    if not os.path.isfile(path):
        print(f"❌ 找不到文件：{path}")
        sys.exit(2)

    rep = check(path, strict)
    print(f"\n{'='*62}")
    print(f"《AI进化论》文风自检 · {os.path.basename(path)}")
    print(f"{'='*62}\n")
    print(rep.render())
    print(f"\n{'='*62}")
    print(f"结果：FAIL {rep.fails} 项｜WARN {rep.warns} 项")
    bad = rep.fails + (rep.warns if strict else 0)
    print("→ 未通过，按上方提示改写后重跑。" if bad else
          "→ 通过。可交付。（终检三问仍需人工确认）")
    print(f"{'='*62}\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
