<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/launchhog-wordmark-light.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/launchhog-wordmark.svg">
  <img alt="LaunchHog" src="assets/launchhog-wordmark.svg" width="320">
</picture>

**354 个 2026 年火起来的独立 AI 产品，54,293 条关于它们的真实评论，加一个 Agent 技能：发布之前，先告诉你 Hacker News 和 Reddit 会怎么说你的产品。**

[🌐 逛网站](https://launchhog.com/) · [⚡ 快速开始](#快速开始) · [🧪 16 个发布的盲测](#真的有用吗) · [English](README.md)

![许可证：MIT](https://img.shields.io/badge/license-MIT-blue) ![2026 年爆款：354](https://img.shields.io/badge/2026_breakouts-354-black) ![真实评论：54,293](https://img.shields.io/badge/real_comments-54%2C293-black) ![Agent 技能，支持 Claude Code、Cursor、Codex](https://img.shields.io/badge/agent_skill-Claude_Code_%7C_Cursor_%7C_Codex-black)

</div>

https://github.com/user-attachments/assets/10a12300-4879-4177-b3f4-93ee41fa985e

<p align="center"><sub>22 秒演示：网站、抽卡，以及技能为你的产品写的评审。</sub></p>

## 快速开始

安装技能。适用于 Claude Code、Cursor、Codex 等能装 [Agent Skills](https://github.com/vercel-labs/skills) 的工具：

```bash
npx skills add launchhog/launchhog
```

然后在你的项目里对编程助手说：

> 发布前帮我审一下这个产品。我打算发 Show HN。

它会读你的代码，找出相似的 2026 年爆款和人们当时的真实评论，然后写出一页 `launch-review.html`：先补哪些短板、最可能收到哪些质疑（每条附带链接的真实原话和备好的回答），以及发布路线。

不需要 API key，也不需要注册。辅助脚本只用 Python 3 标准库，只下载公开数据文件，不上传任何东西。

<details>
<summary>其他安装方式（Claude Code 插件、手动、Claude 网页版和桌面版）</summary>

作为 Claude Code 插件安装：

```bash
claude plugin marketplace add launchhog/launchhog
claude plugin install indie-launch-review@launchhog
```

手动安装（Claude Code）：

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/launchhog/launchhog
git -C launchhog sparse-checkout set skills
cp -r launchhog/skills/indie-launch-review ~/.claude/skills/
```

Claude 网页版和桌面版：把 `indie-launch-review` 文件夹打成 zip（文件夹本身在 zip 顶层），在 Customize > Skills 里上传。

</details>

<details>
<summary>运行条件，以及哪些信息会离开你的电脑</summary>

运行条件：

- Python 3。
- 能联网。发布数据按需从 LaunchHog 网站下载，缓存在 `~/.cache/indie-launch-review`。
- 可选：网上搜索工具，用来查竞品。没有也能跑，报告里会写明没有上网核对。

哪些信息会离开你的电脑：

- 技能只从 LaunchHog 网站下载公开数据文件，托管方（Cloudflare Pages）能看到请求了哪些文件。你项目的任何内容都不会发过去。
- 助手有搜索工具时，技能要求它只用品类词和竞品名搜索，不把你的代码和未发布的细节放进搜索词，查你的产品名之前先问你。

评审用三种来源，每条结论都注明出处：你的项目和模型自己的判断（产品是什么、给谁用、需求是否真实），网上搜索（竞品和替代品），发布数据（人们对同类发布的反应、相似产品的传播路线）。

</details>

## 真的有用吗？

### 一个盲测例子：Caveman（GitHub 12.4 万星）

测试里 Caveman 被改名为“Grunt”。技能只看到一份产品文档，数据切到发布日前一天。它预测的前三条质疑，两个评审都判定对上了真实反应里的主要话题，其中包括 Hacker News 上一个 904 分的帖子。

| 发布前的盲测预测 | 发布后人们真实说的 |
|---|---|
| “这不会让 Claude 变笨吗？说话这么怪是有代价的。” | 被重复最多的质疑：token 是模型思考的单位，压缩输出会让模型变得不准。[“Someone didn't get the memo that for LLMs, tokens are units of thinking.”](https://news.ycombinator.com/item?id=47647907) |
| “输出 token 少 75% 不等于成本少 75%。输出的文字只是零头，何况我用的是包月套餐。” | 它只压缩了看得见的输出，思考和输入 token 才是账单的大头。 |
| “75%、100%、3 倍这些数字哪来的？一个例子不算基准测试。” | 第三方实测几乎没省多少，大家要求给出基准测试。 |

左列是报告原文的中文翻译。完整报告、真实话题表和两个评审的匹配结果在 [`eval/backtest-90/public/products/d08/`](eval/backtest-90/public/products/d08/)（英文）。

### 16 个发布，用和不用技能的对比

每个发布让同一个模型（Claude Opus）回答同一个创始人问题，一次用技能，一次不用。模型看到的是改了名字的产品文档，数据切到发布日前一天。然后由两个模型评审（Claude Sonnet 和 Claude Opus）把报告和发布后的真实评论对答案，它们不知道哪份是哪份。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results.zh-CN-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/results.zh-CN.svg">
  <img src="assets/results.zh-CN.svg" width="100%" alt="柱状图：用技能与不用技能的对比。盲评三选一排第一：56% 对 9%。评审打的有用性分（满分 100）：83 对 67。真实好评话题预测到：49.4% 对 31.5%。主要质疑里给出可用对策：49.0% 对 34.3%。头五条质疑预测应验：41.2% 对 31.2%。最受关注的三个产品问题抓到：30% 对 20%。">
</picture>

后五项指标，差距的 95% 区间都不含 0。另有两项原本想证明的提升没有显现，测试也说明不了一个发布会不会成功。

<details>
<summary>这个测试不能证明的</summary>

- **发布会成功。** 数据里的产品全是火了的，这里没有衡量失败的发布。
- **原本想证明的两项提升。** 预测到更多主要质疑（50.5% 对 42.9%），以及选对发布平台（47.5 对 33.8，另测 40 个产品）：两项的区间都包含 0。
- **人工评审的结论。** 话题归类和匹配都是模型做的。两个评审的召回分数相关系数为 0.95，但没有人工核对。
- **第三方立场。** 测试由技能作者和 AI 助手设计并执行。规则在任何报告写出来之前就定好了。
- **技能最新的几部分。** 测试之后，“产品本身”一节改成由模型自己判断，加了上网查竞品，报告改成了 HTML 页面。这几部分没有测；上面的数字来自测试时的版本。

</details>

<details>
<summary>同样的数字，表格版</summary>

| 指标 | 不用技能 | 用技能 |
|---|---:|---:|
| 盲评三选一排第一 | 9% | 56% |
| 评审打的有用性分（满分 100） | 67 | 83 |
| 真实好评话题预测到 | 31.5% | 49.4% |
| 主要质疑里给出可用对策 | 34.3% | 49.0% |
| 头五条质疑预测应验 | 31.2% | 41.2% |
| 最受关注的三个产品问题抓到 | 20% | 30% |

</details>

规则、每一份报告、两个评审的原始输出、分数和脚本都在 [`eval/backtest-90/public/`](eval/backtest-90/public/)（英文）。

## 数据和网站

暂时没有要发布的产品？[逛逛网站](https://launchhog.com/)：每个产品的发布路线和评论都能看，还能抽卡，随机抽一个爆款看它是怎么火的。九种语言，不用登录。助手可以从 [`llms.txt`](https://launchhog.com/api/llms.txt) 读起。

里面有什么：354 个 2026 年在英文互联网上火起来的 AI 产品（个人开发者 184 个，小团队 67 个，早期创业公司 93 个，开源社区 10 个；其中 223 个开源），以及 54,293 条来自 Hacker News、Reddit、X 和 Product Hunt 的公开评论。不含大公司和头部实验室的发布。每个产品有一份案例文件：第一帖发在哪、在哪个平台引爆、隔了几天、谁带火的，以及评论区的共识和分歧。

评论里能看到的三件事：

- Hacker News 和 Reddit 的帖子里，**84%** 的评论出现在头两天，53% 在第一天。
- 在 X 上，关于这些产品的帖子有 **62%** 读起来像推广。在 Product Hunt 上，79% 的评论是正面的，**29%** 是客套话。那里的好评说明不了产品的真实反响。
- Reddit 并不比 Hacker News 更负面（负面评论 **15.8%** 对 **15.4%**），但言辞尖刻的更多（15.2% 对 9.0%）。

<sub>时间分布：评论不少于 5 条的 642 个 Hacker News 和 Reddit 帖子。语气：随机抽取的 2,177 条评论，由模型打分（`platforms.json`）。</sub>

<details>
<summary>数据文件和仓库结构</summary>

`https://launchhog.com/api/v1/` 下的静态 JSON：

| 文件 | 内容 |
|---|---|
| `index.json` | 每个产品一行，从这里开始 |
| `cases/{id}.json` | 单个产品的完整案例 |
| `comments/{id}.json` | 该产品的全部评论，含平台、作者、日期、分数和链接。约 7% 带话题和立场标签 |
| `categories.json` | 各品类的发布规律 |
| `platforms.json` | 各平台的好评和批评该怎么读 |
| `meta.json` | 数量和取值表 |
| `llms.txt` | 给 AI 助手看的纯文本说明 |

本仓库有两个分支：

```
main
  skills/indie-launch-review/   技能：SKILL.md、参考文件、辅助脚本
  eval/backtest-90/public/      测评：规则、报告、评审输出、分数、脚本
  .claude-plugin/               Claude Code 插件安装用的清单
  assets/                       README 用的图片
site                            网站和数据文件（api/v1/），即 launchhog.com 上的内容
```

网站不需要服务器，也不需要构建：检出 [`site` 分支](https://github.com/launchhog/launchhog/tree/site)，用浏览器打开 `index.html` 即可。

</details>

## 许可证和删除请求

代码和技能文本采用 MIT 许可证（见 [LICENSE](LICENSE)）。数据中引用的帖子和评论来自公开页面，用于分析，保留了作者账号名和原文链接，版权属于原作者。需要删除某条评论或某个产品，请提 issue。
