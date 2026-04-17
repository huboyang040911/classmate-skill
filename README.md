<div align="center">

# classmate.skill

**毕业季了，把几个好哥们蒸馏一下，让他们永远留在我的电脑里吧🎓ヽ(￣ω￣(￣ω￣〃)ゝ**

本项目是对 https://github.com/titanwings/colleague-skill 的功能重构

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![Discord](https://img.shields.io/badge/Discord-Join%20Community-5865F2?logo=discord&logoColor=white)](https://discord.gg/aRjmJBdK)

<br>

> *"毕业前不把同学们都蒸馏成 Skill，毕业后聊天记录就真的变成历史了"*

<br>

毕业季临近，室友各奔东西，社团伙伴渐渐失联，学长学姐毕业带走所有经验...

**用 AI 留住他们。**

只需要：
1. **导出聊天记录** — 微信/QQ 聊天记录（支持 SQLite/JSON）
2. **描述一下他** — 一句话描述学校、性格、你们的关系
3. **得到一个 AI** — 会用他的语气说话，记得你们的故事

<br>

[快速开始](#使用) · [安装](#安装) · [技术报告](#技术报告)

</div>

---

## 🎯 特色

| 特色 | 说明 |
|------|------|
| **微信/QQ 为主** | 原生支持微信/QQ 聊天记录导出，别的不要 |
| **只聊生活** | 没有工作技能，只有兴趣爱好、校园故事、朋友间的相处模式 |
| **越用越像** | 追加新聊天记录会自动进化，说"他不会这样"可以立即纠正 |
| **版本控制** | 每次更新自动存档，可以随时回滚 |

---

## 📖 使用

在 Claude Code 中输入：

```
/create-classmate
```

然后回答 3 个简单问题：

1. **花名** — 怎么称呼他？（如 `xiao-ming`）
2. **基本信息** — 学校、年级、专业、关系（如 `西科大 大三 计算机 室友`）
3. **性格** — MBTI、星座、个性标签（如 `INTJ 幽默搞笑`）

全部可以跳过！即使只给一个名字也能生成。

### 命令

| 命令 | 作用 |
|------|------|
| `/list-classmates` | 查看已创建的所有同学 |
| `/xiao-ming` | 调用完整的同学 AI |
| `/xiao-ming-life` | 只调用生活技能（兴趣爱好等） |
| `/xiao-ming-persona` | 只调用人物性格（说话风格等） |
| `/classmate-rollback xiao-ming v3` | 回滚到 v3 版本 |
| `/delete-classmate xiao-ming` | 删除 |

---

## 💬 示例

> 输入：`西科大 大三 计算机 室友，INTJ，幽默搞笑但靠谱`

**日常聊天**

```
你       ❯ 在干嘛呢

攀哥     ❯ timi中，咋了
         ❯ 有事直说，别整那套
```

**求助**

```
你       ❯ 帮我带个饭呗

c恒     ❯ 吃什么
         ❯ 食堂还是外卖
         ❯ 快点决定，等会忘了
```

---

## 🛠️ 安装

```bash
# 克隆到 Claude Code 技能目录
git clone https://github.com/titanwings/classmate-skill .claude/skills/create-classmate
```

如果用不上微信/QQ 以外的采集工具，不需要装 Python 依赖。

### 聊天记录导出

推荐使用开源工具导出微信/QQ 聊天记录：

| 工具 | 平台 |
|------|------|
| [WeChatMsg](https://github.com/LC044/WeChatMsg) | Windows |
| [PyWxDump](https://github.com/xaoyaoo/PyWxDump) | Windows |
| [留痕](https://github.com/greyovo/留痕) | macOS |

> 导出工具推荐来自 [@therealXiaomanChu](https://github.com/therealXiaomanChu)，感谢！

---

## 🏗️ 项目结构

```
create-classmate/
├── SKILL.md              # 技能入口
├── prompts/              # 提示词模板
│   ├── intake.md         # 信息收集
│   ├── life_analyzer.md  # 生活技能分析
│   ├── persona_analyzer.md # 性格分析
│   ├── life_builder.md   # 生活技能构建
│   ├── persona_builder.md # 性格构建
│   ├── merger.md         # 增量合并
│   └── correction_handler.md # 纠正处理
├── tools/                # 工具
│   ├── chat_parser.py    # 聊天记录解析
│   ├── skill_writer.py   # 文件管理
│   └── version_manager.py # 版本控制
└── classmates/           # 生成的技能（不提交 git）
```

---

## ⚠️ 注意事项

- **原材料越多越好**：聊天记录 + 长消息 > 简单描述
- **优先要决策性内容**：他们认真写的、认真回复的，比闲聊更有价值
- **这不是完美的复制**：AI 会很像但不会 100% 一样，说"他不会这样"可以纠正

<div align="center">

MIT License © [titanwings](https://github.com/titanwings) · Powered by Claude Code

</div>
