# ConstructionExam.org

**<https://constructionexam.org>** · [中文](https://constructionexam.org/zh/) · [Español](https://constructionexam.org/es/)

美国承包商和工种执照考试免费备考网站，中文、英文、西班牙语三语。第一部分是加州 CSLB（`/ca/`）。
A free U.S. contractor and trade license exam study site in English, Chinese and Spanish. First section: California CSLB (`/ca/`).

2026-12-22 从 cslbexam.org 搬来；旧网址逐页 301 跳到 `/ca/` 下对应页面（见 `vercel.json`）。

- **章节练习**：按考试大纲分部分练习，附解析、出处和错题本
- **模拟考试**：法律与商务、B 类总包，限时作答，按部分出分
- **知识点讲义**：常考的数字、期限和规范要点
- **申请指南**：申请步骤、材料、费用、免考和考试

## 修改页面

页面源文件在 `src/`（每页含三种语言）。改完运行 `python3 scripts/build.py`，生成网站首页（`src/hub.html` → `/`、`/zh/`、`/es/`）、加州部分英文版 `ca/`、中文 `zh/ca/`、西语 `es/ca/`、各章讲义页、sitemap、robots.txt 和 llms.txt。不要直接改生成的文件。

- 2026-12-01：新增 `llms.txt`（给 AI 读的站点目录）；每页加一段 JSON-LD 结构化数据（@graph：WebSite、WebPage、面包屑，讲义章节为 LearningResource，练习和模拟考为 WebApplication），都由 `scripts/build.py` 生成。

## 添加题目

在 `content/questions.js` 加题，在 `content/questions.es.js` 按题号加西语，然后先运行 `python3 scripts/build.py`，再运行 `node scripts/check.cjs` 检查全部题库（加州和 `assets/*-bank.js`）。格式参照文件里已有的题目，每题都要写出处。

发现错误欢迎提 [Issue](https://github.com/sissit/cslb/issues)。

## 许可

代码 MIT；题库和文字 CC BY-NC-SA 4.0。

本项目与 CSLB 无关，题目为原创练习题，不是真题，不构成法律意见。正式信息以 [cslb.ca.gov](https://www.cslb.ca.gov) 为准。
