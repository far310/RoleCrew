# RoleCrew

**RoleCrew 是一套可交给 AI 的协作技能和角色说明。** 用它来比较方案、安排实现与审查、验证实际交付物。可以只让 AI 扮演一个代码审查员，也可以在支持子代理的工具里，让不同 Agent 分别实现、复核和试用。

[npx 安装](#用-npx-安装) · [角色表](#20-个角色怎么选) · [可复制示例](#复制这条示例) · [Skill 源码](skills/rolecrew/SKILL.md) · [原生 Agent 文件](agents/) · [下载包](#离线下载)

## 用 npx 安装

打开终端，在你要使用 RoleCrew 的项目根目录执行。需要 Node.js 22.20.0 或更新版本、npm 和 Git。可先运行 `node -v` 确认版本。本页用 `skills` 1.12.1 实测。下面以 Codex 为例。

```sh
npx -y skills add far310/RoleCrew --skill rolecrew -a codex -y
```

把 `-a codex` 换成你实际使用的工具。可以重复写 `-a`，同时安装到多个工具。

| 工具 | 参数 | 安装后怎么用 |
| --- | --- | --- |
| Codex | `-a codex` | 新开会话，输入 `$rolecrew` 加任务 |
| Claude Code | `-a claude-code` | 新开会话，输入 `/rolecrew` 加任务 |
| Gemini CLI | `-a gemini-cli` | 新开会话，用 `/skills list` 确认 `rolecrew`，再说「用 rolecrew 审查这个改动」 |

用 `npx -y skills list` 查看当前项目已安装的技能。此次实测中，Codex 和 Gemini CLI 共用 `.agents/skills/rolecrew/`，Claude Code 通过 `.claude/skills/rolecrew` 读取同一份技能。希望当前用户的多个项目都能用时，在安装命令末尾加 `-g`，再用 `npx -y skills list -g` 查看。[skills CLI 说明](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

这条命令安装 **RoleCrew Skill**，其中包含 20 个角色的参考说明。要在子代理列表里单独选中某个角色，请按下文的 **Agent** 步骤安装对应文件。网页用户可直接看 [ChatGPT](#chatgpt-网页) 或 [Gemini](#gemini-网页) 的配置方式。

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

## 20 个角色怎么选

每行链接到可复制给任意 AI 的 Markdown 角色说明。Codex 的调用名用下划线，例如 `code_reviewer`。Claude Code 和 Gemini CLI 的 Agent 名用连字符，例如 `code-reviewer`，从 [原生 Agent 文件](agents/) 选择。每次按任务选角色即可。

| 角色 | 什么时候找它 | 应该拿到什么 |
| --- | --- | --- |
| [问题分诊 · `issue_triager`](skills/rolecrew/references/issue_triager.md) | Issue 信息不全，或怀疑是重复报告 | 最小复现、受影响版本、归属和回复草稿 |
| [产品负责人 · `product_manager`](skills/rolecrew/references/product_manager.md) | 需求太大、方向未定或验收说不清 | 可比较的方案、范围和成功标准 |
| [架构师 · `architect`](skills/rolecrew/references/architect.md) | 变更跨模块或涉及迁移与兼容 | 职责边界、依赖关系和回退路径 |
| [库与工具工程 · `core_engineer`](skills/rolecrew/references/core_engineer.md) | 要做或修 SDK、CLI、离线工具 | 补丁、公开接口和旧调用的复测 |
| [前端工程 · `frontend`](skills/rolecrew/references/frontend.md) | 客户端组件、状态或跨端行为有问题 | 可运行的界面改动和相关操作验证 |
| [后端工程 · `backend`](skills/rolecrew/references/backend.md) | 问题出在 API、权限、并发或存储 | 服务端修复、契约和异常恢复证据 |
| [全栈工程 · `fullstack`](skills/rolecrew/references/fullstack.md) | 界面看似成功，但服务或数据对不上 | 一条贯穿客户端、服务和最终数据的复现与修复 |
| [用户体验 · `ux_designer`](skills/rolecrew/references/ux_designer.md) | 用户找不到下一步，或出错后无法恢复 | 操作路径、失败恢复及无障碍检查 |
| [界面设计 · `ui_designer`](skills/rolecrew/references/ui_designer.md) | 页面层级混乱，组件状态或手机布局不清楚 | 布局、状态和响应式设计 |
| [品牌视觉 · `visual_designer`](skills/rolecrew/references/visual_designer.md) | 新图标、插画、角色或场景要与品牌统一 | 原稿对照、可用素材和导出规格 |
| [交互动效 · `interaction_motion_designer`](skills/rolecrew/references/interaction_motion_designer.md) | 点按、拖动、转场、等待或取消衔接生硬 | 各操作状态的过渡和中断处理 |
| [角色动效 · `motion_designer`](skills/rolecrew/references/motion_designer.md) | 角色表演、道具接触、场景特效或声画不同步 | 动作节点、接触关系和带声回放 |
| [游戏策划 · `game_designer`](skills/rolecrew/references/game_designer.md) | 玩法状态、数值、资源或结算规则要调整 | 规则表、边界算例和反馈说明 |
| [Web3 工程 · `web3`](skills/rolecrew/references/web3.md) | 涉及钱包、签名、资产、报价或交易回执 | 模拟请求与回执核对、失败路径 |
| [代码审查 · `code_reviewer`](skills/rolecrew/references/code_reviewer.md) | 想知道当前补丁会破坏什么 | 有位置、触发条件及影响的只读发现 |
| [QA · `qa`](skills/rolecrew/references/qa.md) | 要验证契约、边界和旧版本是否仍可用 | 输入、预期、实测结果和未覆盖项 |
| [效果检测 · `effect_reviewer`](skills/rolecrew/references/effect_reviewer.md) | 要从用户视角试用实际交付物 | 用户卡住的步骤、证据和修后复验 |
| [应用安全 · `security`](skills/rolecrew/references/security.md) | 要核对权限、数据隔离或构建流程的防护 | 去敏风险说明和防护复测依据 |
| [技术文档 · `technical_writer`](skills/rolecrew/references/technical_writer.md) | 读者要按文档完成安装、迁移或贡献 | 在干净目录照做过的步骤与排错方法 |
| [构建发布 · `release_engineer`](skills/rolecrew/references/release_engineer.md) | 源码能跑，但候选包或升级流程有问题 | 构建产物、独立安装验证和回退路径 |

**怎么搭配。** 单个 Bug 可找对应工程师和 QA。若还担心补丁破坏旧调用，加代码审查。若担心用户拿到成品后仍不会用，加效果检测。发包问题让构建发布验证候选包，再请技术文档按说明重走安装。

## 接入现有 Codex 项目

1. **按角色挑选文件。** 解压 ZIP 时留意隐藏目录 `.codex/agents/`。用 TOML 中的 `name` 检查重名。已有同名角色时保留本地文件，按需合并职责。若文件名被别的角色占用，可另存为未占用的文件名，保留原来的 `name`。
2. **按需合并主控指南。** 空仓库可以直接复制包内的 `AGENTS.md`。已有指南时合并适用段落，保留本地约定。只安装部分角色时，岗位表只保留已安装的角色，链接指向实际文件。
3. **补充项目自己的依据。** 在你的 `AGENTS.md` 说明运行和测试命令、兼容约定、真实入口、需要保留的行为与授权范围。
4. **验证一次真实调用。** 在新会话检查可用角色。环境无法按名调用时，可让独立代理读取角色 TOML 的 `developer_instructions`。只有一个执行者时，按这些步骤自查，并在报告里说明验证方式。

从精简包升级到完整包时，补充需要的角色，再合并新增的分工说明和岗位链接。两包共用的八份角色配置相同。角色能否按名调用、并行执行以及使用哪些工具，取决于你的 Codex 环境和权限。

## 贡献

提交 Issue 时请附上 Codex 环境、使用的角色或包、触发步骤、预期行为与实际结果。提出角色改进时，给出一个能重现的遗漏，以及更新后应通过的检查。维护项目自己的品牌、技术栈和业务规则时，可以把它们放在本项目的 `AGENTS.md`，方便升级角色。

更新角色时，以 `.codex/agents/` 中的角色配置为来源。用 Python 3.11+ 在仓库根目录运行 `python3 scripts/build_portable_skill.py`，同步生成角色说明、原生 Agent 文件和通用技能 ZIP。
