# -*- coding: utf-8 -*-
"""生成方向 A 专属的一页结论 PDF：docs/一页结论_方向A.pdf（PIL 排版，微软雅黑）。"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "一页结论_方向A.pdf")
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONT_B = r"C:\Windows\Fonts\msyhbd.ttc"

W, H = 1240, 1754       # A4 @150dpi
BG = (251, 250, 247)
INK = (47, 52, 55)
MUTED = (110, 120, 125)
ACCENT = (138, 111, 92)
GREEN = (91, 127, 102)
LINE = (226, 222, 214)

im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
f_title = ImageFont.truetype(FONT_B, 34)
f_h = ImageFont.truetype(FONT_B, 22)
f_b = ImageFont.truetype(FONT, 18)
f_s = ImageFont.truetype(FONT, 15)

M = 70
y = M


def wrap(s, font, maxw):
    out, cur = [], ""
    for ch in s:
        if d.textlength(cur + ch, font=font) > maxw and cur:
            out.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def text(s, font=f_b, fill=INK, x=M, dy=10, gap=0):
    global y
    for ln in s.split("\n"):
        for w in wrap(ln, font, W - M - x):
            d.text((x, y), w, font=font, fill=fill)
            y += font.size + gap + dy
    return y


def rule():
    global y
    y += 4
    d.line([(M, y), (W - M, y)], fill=LINE, width=2)
    y += 14


def tag(s, color=ACCENT):
    global y
    d.rounded_rectangle([M, y, M + 240, y + 34], radius=8, fill=color)
    d.text((M + 14, y + 5), s, font=f_s, fill=(255, 255, 255))
    y += 48


# 标题
text("学会使用大模型 · 第三课作业三 · 方向 A 一页结论", f_title, INK, dy=6)
text("银行业财报问答知识库（贴固收实习）｜ 12 家 A 股上市银行 2024 年报全文", f_s, MUTED, dy=4)
rule()

# 1 数据与切块
tag("① 数据获取与切块", ACCENT)
text("• 巨潮资讯（交易所指定披露平台）下载 12 家 A 股上市银行 2024 年报全文，约 136MB，标题过滤摘要/英文/H股/更正版。", f_b, dy=6)
text("• 提取文字并还原表格（按行切开，保留「科目 | 本期 | 上期」）；800 字/块、重合 120 字、句末收尾。", f_b, dy=6)
text("• 每块打四标签：公司 / 章节 / 页码 / 块序号；向量化文本带「公司名 + 章节名」，检索时分得清是谁的数。", f_b, dy=6)
text("• 数据坑：招商银行 A 股年报字体缺 ToUnicode 映射，pypdf / PyMuPDF 均无法还原中文，已剔除；清洗后知识库实纳 11 家、7,042 块 / 154,110 词项。", f_s, MUTED, dy=6)
rule()

# 2 索引与问答
tag("② 向量 + BM25 双通道检索与带出处页面", GREEN)
text("• 向量通道：TF-IDF 字符 bigram 余弦（语义相近）；BM25 通道：分词按词频×IDF 打分（专有名词/数字/年份字面精确）；RRF 融合两路排序。", f_b, dy=6)
text("• 公司名强锚：问句点名某家银行即锁定该公司；跨公司全景题按点名公司分组召回，保证每家必被覆盖。", f_b, dy=6)
text("• 页面：能提问、展示召回块与出处；top-8 拼上下文 → DeepSeek 只依据原文作答，每句带 [编号] 回指原文块，缺数据写「材料未涉及」。", f_b, dy=6)
rule()

# 3 评测
tag("③ 10 道题逐题评测（含 2 道跨公司全景题）", GREEN)
text("• 总正确率 10/10 = 100%；逐题记录召回块、对错、错因，见 eval_A.md 与 eval_A.json。", f_b, dy=6)
text("• Q9 失败→修复案例：初版跨公司题按全局分取 top-8，建设银行未进候选，模型如实答「材料未涉及」漏一家（课件 P32「碎块拼不出全景」典型失败）；", f_b, dy=6)
text("  改为按点名公司分组召回后三家全覆盖，正确得出 工行 365,863 > 建行 335,577 > 农行 282,083（百万元）。", f_s, MUTED, dy=6)
text("• 口径陷阱观察：归母 vs 普通股股东、合并(本集团) vs 母公司(本行)、营业收入 vs 业务总收入——靠公司名锚定 + 多块互证化解。", f_s, MUTED, dy=6)
rule()

# 结论
tag("结论", ACCENT)
text("向量检索解决「找得快、语义相近」，BM25 补「字面精确、专有名词与数字」，问题侧靠公司名锚定与分组召回补全景覆盖，"
     "回答侧用带出处约束把每句话钉回原文——让大模型在有限窗口里看到信息密度最高的正确的东西。", f_b, INK, dy=8)
rule()

text("交付：代码仓库（复现脚本 + 索引/检索/问答代码 + 评测记录）+ 问答页面截图 screenshot_A.png + 本一页结论。",
     f_s, MUTED, dy=4)

im.save(OUT, "PDF", resolution=150.0)
im.save(os.path.join(ROOT, "docs", "_check_A.png"))
print("->", OUT, "final y =", y, "/", H)
