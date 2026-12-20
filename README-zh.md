<div align="center">

# 🤠 cowboy

### *"氛围编程就是在不理解代码的情况下编程"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![GnuCOBOL](https://img.shields.io/badge/COBOL-GnuCOBOL-blue)](https://gnucobol.sourceforge.io/)
[![GitHub Copilot](https://img.shields.io/badge/GitHub-Copilot%20Agent%20Mode-8A2BE2)](https://github.com/features/copilot)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)

<br />

> 以最狂野的方式学习 **GitHub Copilot Agent Mode**：  
> 让 AI 写 COBOL，而你只需提问。

**[🇧🇷 Português](./README.md) | [🇺🇸 English](./README-en.md) | 🇨🇳 中文**

</div>

---

## 这是什么？🤔

**cowboy** 是一个关于 **GitHub Copilot Agent Mode** 的实践教程。

理念简单而激进：

> 你不需要了解 COBOL。  
> 你不需要理解代码。  
> 你只需要体验这个过程。

我们之所以使用 COBOL，正是出于这个原因。这是一门诞生于 1959 年、冗长而陌生的语言。如果 Agent Mode 能写出完美的 COBOL，它就能在你最喜欢的技术栈中干任何事情。

---

## 什么是"氛围编程"？🎸

**氛围编程（Vibe Coding）** 是世界对一种全新编程方式的称呼：

- 用自然语言描述你想要的
- AI 来编写代码
- 你测试、迭代、优化
- 代码可以运行——即使你不理解每一行

这不是"糟糕的代码"，这是**与 AI 的协作**。这是未来正在到来。

这个仓库是以诚实、实用的方式探索这一概念的沙盒。

---

## 你将学到什么 🎯

| 主题 | 描述 |
|------|------|
| 🤖 **Agent Mode** | 如何激活和使用 Copilot 的 Agent 模式 |
| 📋 **自定义指令** | 如何教 Copilot 了解你的项目 |
| 🧠 **Skills（技能）** | 如何为特定领域创建可复用的技能 |
| 👥 **Agents（代理）** | 如何创建专业代理（计划者、编程者、审查者） |
| 💬 **Prompts（提示词）** | 如何为重复任务创建可复用的提示词 |
| 🖥️ **COBOL** | COBOL 基础——附赠福利 |

---

## 快速演示 ⚡

```
========================================
       CALCULADORA COBOL
   Soma, Subtracao, Multiplicacao, Divisao,
   Logaritmo e Juros Simples
========================================

Escolha a operacao:
  1 - Soma
  2 - Subtracao
  3 - Multiplicacao
  4 - Divisao
  5 - Logaritmo (base 10)
  6 - Juros Simples

Digite sua opcao (1, 2, 3, 4, 5 ou 6): 
6

Digite o capital inicial (ex: 1000.00): 
1000.00
Digite a taxa de juros percentual (ex: 5.00): 
5.00
Digite o tempo em periodos (ex: 2): 
2

========================================
RESULTADO DOS JUROS SIMPLES
========================================
Capital:  000100000
Taxa (%): 00500
Tempo:    002
Juros:         100.00
Montante:     1100.00
========================================

Programa encerrado com sucesso!
```

> 这段代码由 GitHub Copilot Agent Mode 编写。  
> 本项目中没有人工手写过任何一行 COBOL。

---

## 前置条件 🛠️

- 安装了 [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot) 扩展的 [VS Code](https://code.visualstudio.com/)
- 用于编译程序的 [GnuCOBOL](https://gnucobol.sourceforge.io/)

### 安装 GnuCOBOL

```bash
# macOS
brew install gnucobol

# Ubuntu/Debian
sudo apt-get install gnucobol

# 验证安装
cobc --version
```

### Windows（通过 WSL）

适用于 Windows 10 版本 2004（内部版本 19041）或更高版本，以及
Windows 11。以管理员身份打开 PowerShell 并安装 WSL。另请参阅
[Microsoft 官方 WSL 安装说明](https://learn.microsoft.com/en-us/windows/wsl/install)：

```powershell
wsl --install
```

按提示重启。从“开始”菜单打开 Ubuntu，创建 Linux 用户，然后在
Ubuntu 终端中安装 GnuCOBOL：

```bash
sudo apt-get update
sudo apt-get install gnucobol
cobc --version
```

请在 Ubuntu/WSL 终端中编译和运行本项目。

---

## 快速开始 🚀

```bash
# 1. 克隆仓库
git clone https://github.com/your-username/cowboy.git
cd cowboy

# 2. 在 VS Code 中打开
code .

# 3. 在 Copilot Chat 中激活 Agent Mode
# 点击 "Ask" 下拉菜单 → 选择 "Agent"

# 4. 编译 COBOL 程序
cobc -x -o calculadora src/CALCULADORA.cbl

# 5. 运行
./calculadora

# 6. 运行测试套件（单元测试与适应度测试）
make test
```

---

## 开发工具链（APM）🧰

开发工具链（钩子、阶段门和 SDLC 技能）不再保存在本仓库中。它是通过 `apm.yml` 声明的版本化依赖，由 [APM](https://github.com/emilianoeloi/apm) 包分发。

```bash
# 安装工具链（需要 GITHUB_APM_PAT 或 gh auth login）
make apm-install
```

由 APM 生成的 `.claude/` 和 `.github/` 目录是构建产物。如需修改工具链，请编辑软件包，而不是已安装的副本。

---

## 项目结构 📁

```
cowboy/
├── README.md                           ← 葡萄牙语版本
├── README-en.md                        ← 英语版本
├── README-zh.md                        ← 本文件
├── AGENTS.md                           ← 全局代理指令
├── CLAUDE.md                           ← Claude Code 专用规则
├── LICENSE                             ← MIT 许可证
├── CONTRIBUTING.md                     ← 贡献指南
├── SECURITY.md                         ← 安全政策
├── CODE_OF_CONDUCT.md                  ← 行为准则
├── Makefile                            ← 构建、测试和 APM 安装
├── apm.yml / apm.lock.yaml             ← Harness 清单和锁文件
├── src/
│   └── CALCULADORA.cbl                 ← COBOL 程序
├── tests/
│   ├── fitness/                        ← 架构适应度函数（传感器）
│   └── unit/                           ← 计算器功能单元测试
├── docs/
│   ├── index.md                        ← Wiki 目录
│   ├── AGENTS.md                       ← Wiki schema 和操作
│   ├── overview.md / setup.md
│   ├── structure.md / architecture.md
│   ├── calculadora.md / tutorial.md
│   ├── apm.md / collaboration.md
│   └── log.md                            ← 只追加历史
└── .github/
    ├── copilot-instructions.md         ← Copilot 指令
    ├── ISSUE_TEMPLATE/                 ← Issue 模板
    ├── PULL_REQUEST_TEMPLATE/          ← PR 模板
    ├── skills/conversa-release/
    └── workflows/                      ← CI
```

APM 安装的代理和提示词目录是由工具生成、并被 Git 忽略的输出。

---

## 如何使用教程 📖

更新后的教程位于 [docs/tutorial.md](./docs/tutorial.md)；当前架构和行为请参阅
[项目 wiki](./docs/index.md)。

### 第一步 — 准备环境

克隆仓库并在安装了 Copilot 的 VS Code 中打开。

### 第二步 — 激活 Agent Mode

在 Copilot Chat 中，将模式从 "Ask" 切换为 "Agent"。  
Copilot 会自动读取 `AGENTS.md` 和 `.github/` 中的指令。

### 第三步 — 按顺序执行提示词

```
.github/prompts/criar-programa.prompt.md
.github/prompts/implementar-soma.prompt.md
.github/prompts/implementar-subtracao.prompt.md
.github/prompts/implementar-log.prompt.md
.github/prompts/testar-programa.prompt.md
.github/prompts/atualizar-readme.prompt.md
```

### 第四步 — 观察并学习

看代理创建、编译并运行 COBOL 代码。  
一门 1959 年的语言，运行在 2026 年的 AI 上。

---

## 如何贡献 🤝

欢迎贡献！请查阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 了解详情。

有改进教程的想法？[提交一个 Issue](../../issues/new/choose)。

---

## 行为准则 📜

本项目遵循 [Contributor Covenant](./CODE_OF_CONDUCT.md)。  
友善待人，包容他人，共同振动。

---

## 许可证 📄

MIT © [cowboy contributors](./LICENSE)

---

<div align="center">

**由 🤠 和 GitHub Copilot Agent Mode 共同制作**

*本项目中没有人工手写过任何一行 COBOL。*

*「自我教育，我坚信，是唯一真正存在的教育。」* — 艾萨克·阿西莫夫

</div>
