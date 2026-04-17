<div align="center">

<img src="https://img.shields.io/badge/🎓-Classmate%20Skill-FF6B6B?style=for-the-badge" alt="Classmate Skill" />

# 👋 同学，别走！

### **把好友蒸馏成 AI，让聊天记录变成会说话的记忆 💭**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet?style=flat-square)](https://claude.ai/code)
[![GitHub Stars](https://img.shields.io/github/stars/huboyang040911/classmate-skill?style=flat-square&color=FFD700)](https://github.com/huboyang040911/classmate-skill/stargazers)

<br>

> ✨ *"毕业前不把同学们都蒸馏成 Skill，毕业后聊天记录就真的变成历史了"* ✨

<br>

🎓 **毕业季来了，室友各奔东西，社团伙伴渐渐失联...**

💔 **那些深夜的吐槽、考试的焦虑、食堂的八卦，难道只能留在回忆里？**

**不！用 AI 留住他们，让你的好友永远住在电脑里！** 🏠💻

<br>

[🚀 快速开始](#-使用) · [📦 安装](#-安装) · [🎯 特色](#-特色)

</div>

---

## 🌟 这是什么？

**classmate.skill** 是一个 Claude Code 技能，可以把你的同学/朋友"蒸馏"成专属 AI：

| 你能得到 | 说明 |
|---------|------|
| 🗣️ **他的说话方式** | 口头禅、语气、表情包使用习惯 |
| 💭 **共同回忆** | 你们聊过的八卦、经历的故事 |
| 🎮 **兴趣爱好** | 他喜欢的游戏、电影、音乐 |
| 🤝 **相处模式** | 你们之间的默契和互动方式 |

> 💡 **灵感来源**: 本项目是对 [colleague-skill](https://github.com/titanwings/colleague-skill) 的功能重构，专注于校园生活场景

---

## 🎯 三大特色

<table>
<tr>
<td width="33%" align="center">

### 📱 微信/QQ 原生支持

<img src="https://img.shields.io/badge/WeChat-07C160?style=flat-square&logo=wechat&logoColor=white" />
<img src="https://img.shields.io/badge/QQ-EB1923?style=flat-square&logo=tencent-qq&logoColor=white" />

直接导入聊天记录  
无需复杂配置

</td>
<td width="33%" align="center">

### 🧠 越用越像

追加新记录自动进化  
说"他不会这样"立即纠正  
版本控制随时回滚

</td>
<td width="33%" align="center">

### 🎓 只聊生活

没有工作技能  
只有兴趣爱好、校园故事  
朋友间的相处模式

</td>
</tr>
</table>

---

## 🚀 使用

### 第一步：启动技能

在 Claude Code 中输入：

```
/create-classmate
```

### 第二步：回答 3 个简单问题 📝

| 问题 | 示例 |
|------|------|
| **🎭 花名** | `xiao-ming`（怎么称呼他？） |
| **📚 基本信息** | `西科大 大三 计算机 室友` |
| **🔮 性格标签** | `INTJ 幽默搞笑 靠谱但偶尔掉链子` |

> ⚡ **全部可以跳过！** 即使只给一个名字也能生成基础版本

### 第三步：导入聊天记录（可选）📱

支持 WeChatMsg、PyWxDump 等工具导出的微信/QQ 聊天记录

---

## ⌨️ 命令速查

```
📋 /list-classmates              # 查看所有已创建的同学
👤 /xiao-ming                    # 调用完整的同学 AI
🎯 /xiao-ming-life               # 仅生活技能（兴趣爱好）
🎭 /xiao-ming-persona            # 仅人物性格（说话风格）
⏪ /classmate-rollback xiao-ming v3  # 回滚到 v3 版本
🗑️ /delete-classmate xiao-ming   # 删除
```

---

## 💬 真实示例

### 场景 1：日常聊天 💭

```
你       ❯ 在干嘛呢

攀哥     ❯ timi中，咋了
         ❯ 有事直说，别整那套
```

### 场景 2：求助 🍱

```
你       ❯ 帮我带个饭呗

c恒     ❯ 吃什么
         ❯ 食堂还是外卖
         ❯ 快点决定，等会忘了
```

### 场景 3：深夜emo 🌙

```
你       ❯ 好焦虑啊，不知道毕业去哪

小明     ❯ 正常，大家都这样
         ❯ 先别想那么多，明天去打球？
         ❯ 运动完就什么都好了
```

---

## 📦 安装

### 一键安装 ⚡

```bash
# 克隆到 Claude Code 技能目录
git clone https://github.com/huboyang040911/classmate-skill.git .claude/skills/create-classmate
```

> 💡 **无需 Python 依赖！** 除非你需要导出微信/QQ 聊天记录

### 聊天记录导出工具 📱

| 工具 | 平台 | 特点 |
|------|------|------|
| [WeChatMsg](https://github.com/LC044/WeChatMsg) | Windows | 功能全面，可视化界面 |
| [PyWxDump](https://github.com/xaoyaoo/PyWxDump) | Windows | 命令行工具，轻量快速 |
| [留痕](https://github.com/greyovo/留痕) | macOS | 简洁优雅，导出方便 |

> 🙏 导出工具推荐来自 [@therealXiaomanChu](https://github.com/therealXiaomanChu)，感谢！

---

## 🏗️ 项目结构

```
create-classmate/
├── 🎯 SKILL.md              # 技能入口
├── 📝 prompts/              # 提示词模板
│   ├── intake.md            # 信息收集
│   ├── life_analyzer.md     # 生活技能分析
│   ├── persona_analyzer.md  # 性格分析
│   ├── life_builder.md      # 生活技能构建
│   ├── persona_builder.md   # 性格构建
│   ├── merger.md            # 增量合并
│   └── correction_handler.md # 纠正处理
├── 🔧 tools/                # 工具脚本
│   ├── chat_parser.py       # 聊天记录解析
│   ├── skill_writer.py      # 文件管理
│   └── version_manager.py   # 版本控制
└── 👥 classmates/           # 生成的技能（不提交 git）
```

---

## ⚠️ 注意事项

| 💡 提示 | 说明 |
|---------|------|
| 📈 **原材料越多越好** | 聊天记录 + 长消息 > 简单描述 |
| 🎯 **优先要决策性内容** | 认真写的、认真回复的，比闲聊更有价值 |
| 🤖 **这不是完美的复制** | AI 会很像但不会 100% 一样，说"他不会这样"可以纠正 |
| 🔒 **隐私保护** | 所有数据本地处理，不会上传到云端 |

---

## 🗺️ 路线图

- [x] ✅ 基础 Skill 创建
- [x] ✅ 微信/QQ 聊天记录导入
- [x] ✅ 版本控制与回滚
- [ ] 🔄 多模态支持（语音、图片）
- [ ] 🔄 群聊模式（多个同学一起）
- [ ] 🔄 云端同步（可选）

---

<div align="center">

## 🌟 喜欢这个项目？

**给个 Star ⭐ 支持一下吧！**

[![Star History](https://img.shields.io/badge/Star%20History-View%20Chart-FFD700?style=for-the-badge)](https://star-history.com/#huboyang040911/classmate-skill)

<br>

**🎓 毕业季，别让回忆只留在聊天记录里**

<br>

MIT License © [huboyang040911](https://github.com/huboyang040911) · Powered by Claude Code 🤖

</div>
