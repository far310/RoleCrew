# RoleCrew

**RoleCrew 是一套可交给 AI 的协作技能和角色说明。** 用它来比较方案、安排实现与审查、验证实际交付物。可以只让 AI 扮演一个代码审查员，也可以在支持子代理的工具里，让不同 Agent 分别实现、复核和试用。

[安装方式](#安装-rolecrew) · [可复制示例](#复制这条示例) · [Skill 源码](skills/rolecrew/SKILL.md) · [原生 Agent 文件](agents/) · [下载包](#离线下载)

## 什么时候用

| 你遇到的问题 | 可以这样用 RoleCrew |
| --- | --- |
| 修完一个 Bug，担心旧用法一起被改坏 | 实现者修复，`code_reviewer` 沿现有调用查回归，`qa` 用原输入复测 |
| 本地测试全绿，用户安装后却用不了 | `release_engineer` 检查实际打包入口，`qa` 在源码目录外运行候选包 |
| 新用户照着文档走，第一步就卡住 | `technical_writer` 补齐可执行步骤，`effect_reviewer` 只带用户拿得到的文件，从头试一遍 |
| 界面流程还没定，想先看几种做法 | 主控组织产品和设计角色，按同一目标比较方案，说明各自的操作方式和取舍 |

## 安装 RoleCrew

**Skill** 是按需加载的协作流程，适合选角色、比较方案和组织验收。**Agent** 是有明确职责的专门执行者，例如代码审查员。想让同一个审查员独立检查改动，就装 Agent。想把分工和验收流程带进项目，就装 Skill。

| 工具 | 安装 Skill | 安装或配置 Agent |
| --- | --- | --- |
| Claude Code | 项目内 `.claude/skills/rolecrew/` | 项目内 `.claude/agents/` |
| Gemini CLI | `gemini skills install` 从 GitHub 直装 | 项目内 `.gemini/agents/` |
| Codex | 项目内 `.agents/skills/rolecrew/` | 项目内 `.codex/agents/` |
| ChatGPT 网页 | 工作区 Skills 编辑器，或项目指令 | 有创建权限时用自定义 GPT 的 Instructions |
| Gemini 网页 | Gem 的 Instructions | 每个角色可以保存成一个 Gem |

### Claude Code

在项目根目录运行你需要的那段命令。两段可以单独使用，已有同名配置时会保留原件。

**安装 Skill**

```sh
rolecrew_src="$(mktemp -d)"
git clone --depth 1 https://github.com/far310/RoleCrew.git "$rolecrew_src"

mkdir -p .claude/skills
test -e .claude/skills/rolecrew || cp -R "$rolecrew_src/skills/rolecrew" .claude/skills/rolecrew

```

**安装代码审查 Agent**

```sh
mkdir -p .claude/agents
test -e .claude/agents/code-reviewer.md || curl --fail --location --remove-on-error https://raw.githubusercontent.com/far310/RoleCrew/main/agents/code-reviewer.md -o .claude/agents/code-reviewer.md
```

新开 Claude Code 会话。用 `/rolecrew` 加下方示例调用 Skill，或者在 `/agents` 中确认 `code-reviewer` 已加载，再请 Claude 用该 Agent 审查示例。更多岗位可从 [Agent 目录](agents/) 选择。[Claude Code Skills](https://code.claude.com/docs/en/skills) · [Claude Code 自定义子代理](https://code.claude.com/docs/en/sub-agents)

**Claude 网页版**可直接把 [SKILL.md 正文](skills/rolecrew/SKILL.md#rolecrew) 和示例粘贴进聊天。网页版自定义 Skill 的文件上传方式见 [Claude 官方说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude)。

### Gemini CLI

在项目根目录执行原生安装命令。安装后进入 Gemini CLI，用 `/skills list` 查看 `rolecrew`，然后发送下方示例。

```sh
gemini skills install https://github.com/far310/RoleCrew.git --path skills/rolecrew --scope workspace
```

只想安装代码审查 Agent 时，在项目根目录执行以下命令。新会话用 `/agents list` 确认已加载，再请 Gemini 调用 `code-reviewer`。

```sh
mkdir -p .gemini/agents
test -e .gemini/agents/code-reviewer.md || curl --fail --location --remove-on-error https://raw.githubusercontent.com/far310/RoleCrew/main/agents/code-reviewer.md -o .gemini/agents/code-reviewer.md
```

[Gemini CLI Skills](https://geminicli.com/docs/cli/skills/) · [Gemini CLI 自定义子代理](https://geminicli.com/docs/core/subagents/)

### Codex

把仓库中的 `skills/rolecrew/` 整个目录复制到目标项目的 `.agents/skills/`，在新会话里用 `$rolecrew` 加下方示例。要安装真正独立运行的审查角色，把 [`code_reviewer.toml`](.codex/agents/code_reviewer.toml) 放到项目的 `.codex/agents/`，再请 Codex 调用 `code_reviewer`。[Codex 项目级技能说明](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)

### ChatGPT 网页

- **配置 Skill。** 有 Skills 的工作区打开 **Plugins → Skills → Add → Create with editor**，用 [SKILL.md](skills/rolecrew/SKILL.md) 中的名称、描述和正文创建 `rolecrew`。保存后在 Skills 确认它已启用，再新开聊天试用。如果看不到 Skills，在一个 **项目（Project）** 的 **••• → 项目设置 → 指令** 粘贴同一份正文，再在项目内发送示例。[ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [ChatGPT 项目指令](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- **配置一个角色。** 有自定义 GPT 创建权限时，从 GPTs 区域创建一个 GPT，命名为 `RoleCrew Code Reviewer`，把 [代码审查角色正文](skills/rolecrew/references/code_reviewer.md) 放进 **Instructions** 并保存。打开该 GPT 发送示例。项目指令也能保存同一份角色说明。[创建 GPT 官方说明](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts)

### Gemini 网页

在电脑上打开 [Gemini](https://gemini.google.com/app)，从侧栏或设置进入 **Gems → New Gem**。把 [SKILL.md 正文](skills/rolecrew/SKILL.md#rolecrew) 放进 **Instructions**，命名为 `RoleCrew`。想配置单个角色时，改用 [代码审查角色正文](skills/rolecrew/references/code_reviewer.md)，另存为 `RoleCrew Code Reviewer`。在 Gem 的预览中发送下方示例，确认效果后点 **Save**。[Gemini Gems 官方说明](https://support.google.com/gemini/answer/15146780?co=GENIE.Platform%3DDesktop)

### 复制这条示例

下面的提示包含完成任务所需的信息。装好技能后可直接使用，也可以在普通聊天中单独粘贴。

```text
用 RoleCrew 的代码审查职责，只读审查下面的 Python 改动。保护原有公开调用。指出触发条件、影响和复测方法。把依据区分为静态判断和实际运行。

--- a/greeting.py
+++ b/greeting.py
@@
-def label(name="guest"):
-    return name
+def label(name):
+    return name.upper()
```

自己核对两个结果。旧调用 `label()` 返回 `"guest"`，修改后会抛出 `TypeError`。旧调用 `label("Ada")` 返回 `"Ada"`，修改后返回 `"ADA"`。一份有用的报告会指出这两处变化，并给出复测方法。

### 本次验证范围

| 环境 | 实际结果 |
| --- | --- |
| Gemini CLI | 在临时项目中执行 GitHub 安装命令，确认技能写入项目目录 |
| Gemini 网页 | 未登录的普通聊天运行示例，识别出两处兼容性回归 |
| Claude、ChatGPT 网页 | Claude 测试请求停在站点验证页，ChatGPT 测试会话未取得回复。接入步骤已对照官网，账号内配置和调用仍待验证 |

如果你在验证原生安装，先从技能或代理列表确认已加载，或确认当前打开的是所建的项目、GPT 或 Gem。示例也可在普通聊天中回答。

## 一个实际演练

在 Python 3.12.4 的本地演练中，一个命令行裁剪工具收到负宽度时，两种入口都打印了同样的错误，但退出码不同。使用安装包的脚本因此继续执行。

| 同一个负宽度输入 | 修复前退出码 | 修复后退出码 |
| --- | ---: | ---: |
| 从源码运行 | 2 | 2 |
| 在空目录运行候选包 | **0** | **2** |

- `issue_triager` 对比两种入口的输出流和退出码，将问题交给发布工程。
- `release_engineer` 修正打包入口，让它把退出码传给调用进程。
- `code_reviewer` 发现旧构建命令仍会重新生成有缺陷的包，指出文档里的具体步骤。
- `technical_writer` 更新构建步骤，并按新说明独立重建。复验覆盖负宽度、合法输入和原来的 Python API。

这条路径把「能复现」「已修复」「用户下载后能用」「贡献者能重建」变成了分别可检查的结果。

## 离线下载

| 版本 | 适合 | 下载 |
| --- | --- | --- |
| 通用技能包 | 支持技能文件导入或离线复制的工具 | [下载技能包](downloads/rolecrew-skill.zip) |
| Codex 精简包 · 8 个角色 | 开源库、命令行、SDK、小团队 | [下载精简包](downloads/codex-agents-core-8.zip) |
| Codex 完整包 · 20 个角色 | 还需要产品、架构、前后端、设计、动效、游戏或 Web3 的项目 | [下载完整包](downloads/codex-agents-full-20.zip) |

精简包里的八个角色也包含在完整包里。通常一次任务只需要其中几位。

| 角色 | 交付 |
| --- | --- |
| [问题分诊](.codex/agents/issue_triager.toml) | 最小复现、受影响版本、问题归属和回复草稿 |
| [库与工具工程](.codex/agents/core_engineer.toml) | 实现补丁、旧调用与边界输入的复测 |
| [独立代码审查](.codex/agents/code_reviewer.toml) | 可触发的回归、代码位置和复测方法 |
| [QA](.codex/agents/qa.toml) | 契约用例的预期、实测结果和未覆盖范围 |
| [效果检测 Bot](.codex/agents/effect_reviewer.toml) | 用户实际卡住的步骤、证据和修后复验 |
| [技术文档](.codex/agents/technical_writer.toml) | 在干净目录照做过的入门、升级或排错步骤 |
| [构建与发布](.codex/agents/release_engineer.toml) | 候选包、独立安装验证和恢复路径 |
| [应用安全](.codex/agents/security.toml) | 权限、敏感数据和依赖风险的检查与复测依据 |

完整的 20 个岗位见 [协作指南](AGENTS.md#专业交付标准)。

## 接入现有 Codex 项目

1. **按角色挑选文件。** 解压 ZIP 时留意隐藏目录 `.codex/agents/`。用 TOML 中的 `name` 检查重名。已有同名角色时保留本地文件，按需合并职责。若文件名被别的角色占用，可另存为未占用的文件名，保留原来的 `name`。
2. **按需合并主控指南。** 空仓库可以直接复制包内的 `AGENTS.md`。已有指南时合并适用段落，保留本地约定。只安装部分角色时，岗位表只保留已安装的角色，链接指向实际文件。
3. **补充项目自己的依据。** 在你的 `AGENTS.md` 说明运行和测试命令、兼容约定、真实入口、需要保留的行为与授权范围。
4. **验证一次真实调用。** 在新会话检查可用角色。环境无法按名调用时，可让独立代理读取角色 TOML 的 `developer_instructions`。只有一个执行者时，按这些步骤自查，并在报告里说明验证方式。

从精简包升级到完整包时，补充需要的角色，再合并新增的分工说明和岗位链接。两包共用的八份角色配置相同。角色能否按名调用、并行执行以及使用哪些工具，取决于你的 Codex 环境和权限。

## 贡献

提交 Issue 时请附上 Codex 环境、使用的角色或包、触发步骤、预期行为与实际结果。提出角色改进时，给出一个能重现的遗漏，以及更新后应通过的检查。维护项目自己的品牌、技术栈和业务规则时，可以把它们放在本项目的 `AGENTS.md`，方便升级角色。

更新角色时，以 `.codex/agents/` 中的角色配置为来源。用 Python 3.11+ 在仓库根目录运行 `python3 scripts/build_portable_skill.py`，同步生成角色说明、原生 Agent 文件和通用技能 ZIP。
