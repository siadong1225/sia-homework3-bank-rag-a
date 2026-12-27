# 学会使用大模型 · 第三课作业三 · 方向 A：银行业财报问答知识库

**选题**：银行业（贴固收实习）｜ 12 家 A 股上市银行 2024 年报全文

对照课件 P163 方向 A 要求：选一组公司（10 家以上）→ 从交易所网站下载年报全文 → 提取文字、表格按行列还原、切块带公司/章节/页码 → 建向量 + BM25 索引 → 做能提问、答案带出处的页面 → 出 10 道题（含 ≥2 道跨公司全景题）逐题记录召回块、对错、错因。

## 目录结构

```
├── bank_list.py                 12 家银行清单
├── download_reports.py          巨潮资讯下载 12 家 2024 年报全文
├── build_chunks.py              800字/块、重合120、句末收尾、表格按行还原
├── clean_chunks.py              剔除 PDF 字体编码损坏的乱码块
├── data/bank_reports/manifest.json  12 份年报下载清单（PDF 不进 git）
├── index/
│   ├── build_index.py           向量(TF-IDF bigram) + BM25 倒排索引
│   └── retriever.py             双通道 RRF 融合 + 公司名强锚 + 跨公司分组
├── app/
│   ├── qa_engine.py             top-k 拼上下文 → DeepSeek 带出处回答
│   ├── server.py                本地问答服务（127.0.0.1:8765）
│   ├── index.html               问答页面（能提问、点 [编号] 回原文）
│   ├── eval10.py                10 题评测（含 2 道跨公司全景题）
│   ├── make_eval_md.py          生成评测表
│   └── make_screenshot.py       生成页面截图
├── docs/
│   ├── eval_A.md / eval_A.json  10 题逐题评测与错因
│   ├── screenshot_A.png         问答页面截图
│   └── 一页结论.pdf             一页结论
├── make_conclusion_A.py         生成一页结论 PDF
└── 提交文本.txt                 作业提交文本
```

## 快速复现

```bash
pip install pypdf numpy
python download_reports.py        # 巨潮下载 12 份年报 PDF（约 136MB）
python build_chunks.py            # 提取文字+表格、切块打标签
python clean_chunks.py            # 剔除乱码块 → 7,042 块
python index/build_index.py       # 建向量 + BM25 索引
python app/server.py              # 打开 http://127.0.0.1:8765 提问
python app/eval10.py              # 复现 10 题评测（10/10）
```

## 数据说明

- 12 家银行 2024 年报来自巨潮资讯（交易所指定披露平台）；招商银行 A 股年报 PDF 内嵌字体缺 ToUnicode 映射，中文无法提取，已剔除，知识库实际纳入 11 家银行（7,042 块）。此坑记录于 `一页结论.pdf` 与 `eval_A.md`。
- 密钥不落盘、不进仓库；问答模型用环境变量中的 DeepSeek key（见 `app/qa_engine.py`）。
