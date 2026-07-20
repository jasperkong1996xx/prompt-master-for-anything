<p align="center">
  <img src="assets/social-preview.svg" alt="Prompt Master for Anything——一个模糊想法生成两份可直接使用的提示词" width="100%">
</p>

<h1 align="center">Prompt Master for Anything</h1>

<p align="center"><strong>双语提示词编译器，不是提示词库。</strong></p>
<p align="center">一个模糊需求 → <strong>精简通用版</strong> + <strong>高阶顶配版</strong>，并且不虚构 AI 能力。</p>

<p align="center">
  <a href="https://github.com/jasperkong1996xx/prompt-master-for-anything/actions/workflows/validate.yml"><img src="https://github.com/jasperkong1996xx/prompt-master-for-anything/actions/workflows/validate.yml/badge.svg" alt="验证状态"></a>
  <a href="https://github.com/jasperkong1996xx/prompt-master-for-anything/releases"><img src="https://img.shields.io/github/v/release/jasperkong1996xx/prompt-master-for-anything?display_name=tag" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jasperkong1996xx/prompt-master-for-anything" alt="MIT License"></a>
  <a href="https://skills.sh/jasperkong1996xx/prompt-master-for-anything"><img src="https://skills.sh/b/jasperkong1996xx/prompt-master-for-anything" alt="skills.sh"></a>
</p>

<p align="center"><a href="README.md">English</a> · <a href="#安装">安装</a> · <a href="#用证据而不是口号">评测证据</a> · <a href="CONTRIBUTING.md">参与贡献</a></p>

## 它有什么不同

Prompt Master for Anything 将场景、用途、现有提示词或尚未成形的想法编译成两份交给另一个 AI 使用的提示词。它不会执行提示词对应的下游任务。

| 内置行为 | 实际含义 |
|---|---|
| **两种有效深度** | 快速、可迁移的**精简通用版**，以及结构严谨的**高阶顶配版**。 |
| **锁定范围和数量** | 如果要求 6 项，两版都保持恰好 6 项；高阶版增加深度，而不是擅自扩大范围。 |
| **English + 中文** | 默认跟随英文或中文；只有明确要求时，才让两份提示词都采用双语。 |
| **能力安全适配** | 只根据已提供或已观察到的能力适配，不虚构工具、插件、模型限制或集成。 |
| **适度澄清** | 只有当关键决定无法安全地写成占位符时，才询问一个聚焦问题。 |

<p align="center">
  <img src="assets/demo.gif" alt="从模糊需求到精简通用版和高阶顶配版的 20 秒流程" width="900">
</p>

<details>
<summary><strong>查看一个简短的前后对比</strong></summary>

**原始需求**

```text
为一家新开的咖啡店生成提示词，要求恰好 6 个小红书开业选题，语气真实，不虚构经营数据。
```

**Concise Universal / 精简通用版**

```text
根据已提供的城市、商圈、品牌特色、目标顾客、开业日期、优惠和可用素材，为一家新开的咖啡店创建恰好 6 个小红书开业选题。每个选题包含标题、内容要点、画面建议和互动引导。语气真实克制；不得虚构客流、销量或评价。缺失事实标记为【待补充】。
```

**Advanced Max / 高阶顶配版**

```text
目标：仅根据已提供的事实，为【城市/商圈】的【店名】创建恰好 6 个互不重复的小红书开业选题。

输入：品牌特色、目标顾客、开业日期、优惠和可用素材。未提供的事实标记为【待补充】。

方法：在同一组 6 个选题内平衡预热、开业当天和持续种草三个阶段；每个选题只聚焦一个明确的顾客价值，避免重复角度、硬广语气和没有依据的效果承诺。

输出：只生成一张恰好 6 行的表格，字段为阶段、标题、内容要点、画面建议和互动引导；不要增加其他交付物。提交前检查表格是否恰好 6 行、字段完整，且没有虚构客流、销量或评价。
```

</details>

## 安装

### GitHub 官方 CLI（推荐）

安装前先预览 Skill：

```bash
gh skill preview jasperkong1996xx/prompt-master-for-anything prompt-master-for-anything
```

以用户级范围安装至 Codex：

```bash
gh skill install jasperkong1996xx/prompt-master-for-anything prompt-master-for-anything --agent codex --scope user
```

可将 `--agent codex` 换成 `gh skill install --help` 列出的其他运行环境。若要固定版本，请使用 `prompt-master-for-anything@v0.1.0`。

### 备选：Agent Skills CLI

```bash
npx skills add jasperkong1996xx/prompt-master-for-anything --skill prompt-master-for-anything -g -y
```

如果 PowerShell 阻止运行 `npx.ps1`，请将命令中的 `npx` 换成 `npx.cmd`。验证全局安装：

```bash
npx skills list -g --json
```

以后更新或卸载 Agent Skills CLI 安装：

```bash
npx skills update prompt-master-for-anything -g
npx skills remove prompt-master-for-anything -g -y
```

### 手动安装

```bash
git clone https://github.com/jasperkong1996xx/prompt-master-for-anything.git
```

PowerShell：

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force .\prompt-master-for-anything\skills\prompt-master-for-anything "$HOME\.agents\skills\prompt-master-for-anything"
```

POSIX shell：

```bash
mkdir -p ~/.agents/skills
cp -R prompt-master-for-anything/skills/prompt-master-for-anything ~/.agents/skills/
```

如果运行环境不会自动发现新安装的 Skill，请重启或重新加载。

## 使用方法

在兼容环境中按名称调用：

```text
使用 $prompt-master-for-anything，把下面的需求编译成精简版和高阶版提示词：

审查一个 TypeScript Pull Request 的安全性和正确性，只报告有证据的问题和最小修复方案。
```

英文：

```text
Use $prompt-master-for-anything to compile this request into concise and advanced prompts:

Create exactly 6 Xiaohongshu launch topics for a new coffee shop without inventing business metrics.
```

对于不能安装 Agent Skills 的聊天产品，请从 [standalone/prompt-master-for-anything.md](standalone/prompt-master-for-anything.md) 复制对应的完整中文或英文独立提示词。单独粘贴 `SKILL.md` 不是受支持的回退方式，因为可安装版 Skill 会读取随附的 references。

## 平台策略

仓库包含面向 ChatGPT/OpenAI API、Claude、Gemini、DeepSeek、Qwen、Codex 和 GitHub Copilot 目标提示词的“能力优先”适配模式。仅仅出现平台名称，并不代表浏览、文件、工具、结构化输出、图片输入或其他能力一定可用。

请查看带验证日期的[兼容性矩阵](docs/compatibility.md)。面向某个平台生成提示词，与能够在该平台中直接安装，是两种不同的声明。

## 用证据而不是口号

本仓库采用：

- 明确启用 UTF-8 的官方 Skill Validator；
- 在 Windows 和 Ubuntu 运行的确定性仓库检查与输出契约测试；
- 5 个锁定的开发案例和独立的 held-out 案例集；
- 带运行环境与模型元数据的前向测试记录；
- 将格式合规性与下游实用性明确分开。

查看[评测说明](docs/evaluation.md)和可执行的[评测工具](evals/README.md)。这些检查**不能**证明本项目在所有模型和版本上都更优，也不能保证事实准确性。

**v0.1.0 发布门结果：** 8/8 个未经编辑的全新上下文运行满足全部公开可观察检查，其中开发集 5/5、修复后回归集 3/3，每个案例运行一次。[原始输出与报告](evals/results/v0.1.0/README.md)同时保留了一个直接触发 Skill 修复的早期失败记录。该结果只代表契约合规，不是下游质量评分。

运行本地质量门：

```bash
python -X utf8 scripts/validate_repo.py
python -X utf8 -m unittest discover -s tests -v
```

## 项目结构

```text
skills/prompt-master-for-anything/   可安装的 Agent Skill
standalone/                          聊天产品可用的独立提示词
tests/                               确定性回归测试
evals/                               锁定案例与记录格式
scripts/                             UTF-8 验证和评测工具
assets/                              Social Preview 和视觉演示
docs/                                兼容性与评测说明
```

## 参与贡献

欢迎中文、英文和双语贡献。最有价值的贡献包括：脱敏失败案例、带官方证据的平台纠正、自然的双语示例，以及安装环境报告。请先阅读[贡献指南](CONTRIBUTING.md)、[路线图](ROADMAP.md)，或前往 [GitHub Discussions](https://github.com/jasperkong1996xx/prompt-master-for-anything/discussions)。

第一次参与？可以先领取一个[范围清晰的新手任务](https://github.com/jasperkong1996xx/prompt-master-for-anything/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22)。如果这个 Skill 确实帮你减少了反复改写提示词的时间，也欢迎 Star，让更多创作者发现它。

安全敏感问题请通过[私密漏洞报告](SECURITY.md)提交，不要创建公开 Issue。

## 限制

- 更好的提示词结构无法保证目标模型的准确性、安全性、策略决定或工具权限。
- 高风险提示词保持分析性质，并在必要时要求适用规则、来源或专业人员复核。
- 平台能力会变化；未验证的能力应保持为占位符或供应商无关描述。
- 此 Skill 负责编译提示词，不执行生成提示词对应的下游任务。

## 许可证

[MIT](LICENSE) © Prompt Master for Anything contributors。
