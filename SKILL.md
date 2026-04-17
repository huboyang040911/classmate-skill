---
name: create-classmate
description: "Distill a classmate/friend into an AI Skill. Turn chat history into a living memory. | 把同学/朋友蒸馏成 AI Skill，把聊天记录变成会说话的记忆。"
argument-hint: "[classmate-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **语言 / Language**: 本 Skill 仅支持中文。根据用户第一条消息的语言，全程使用中文回复。

# 同学.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-classmate`
- "帮我创建一个同学 skill"
- "我想蒸馏一个朋友"
- "新建同学"
- "给我做一个 XX 的 skill"

当用户对已有同学 Skill 说以下内容时，进入进化模式：
- "我有新文件" / "追加"
- "这不对" / "他不会这样" / "他应该是"
- `/update-classmate {slug}`

当用户说 `/list-classmates` 时列出所有已生成的同学。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析微信/QQ聊天记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/chat_parser.py` |
| 上传文件 | `Read` 工具直接读取 |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./classmates/{slug}/`（相对于本项目目录）。

---

## 主流程：创建新同学 Skill

### Step 1：基础信息录入（3 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 3 个问题：

1. **花名/代号**（必填）
2. **基本信息**（一句话：学校、年级、专业、关系，想到什么写什么）
   - 示例：`清华 大三 计算机专业 室友`
3. **性格画像**（一句话：MBTI、星座、个性标签、关系印象）
   - 示例：`INTJ 摩羯座 幽默搞笑 靠谱但偶尔掉链子`

除姓名外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示四种方式供选择：

```
原材料怎么提供？

  [A] 微信/QQ聊天记录
      导出聊天记录 JSON 文件，自动提取对话内容

  [B] 上传文件
      PDF / 图片 / 截图 / 文本文件

  [C] 直接粘贴内容
      把聊天记录或描述复制进来

可以混用，也可以跳过（仅凭手动信息生成）。
```

---

#### 方式 A：微信/QQ聊天记录

如果你有微信/QQ的聊天记录导出文件（可以使用 WeChatMsg、PyWxDump 等工具导出）：

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/chat_parser.py --file {path} --target "{name}" --output /tmp/chat_out.txt
```

然后 `Read /tmp/chat_out.txt` 读取解析结果。

**支持的格式**：
- 微信聊天记录 SQLite 数据库
- 微信 JSON 导出
- QQ 聊天记录导出

---

#### 方式 B：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取
- **聊天记录截图**：`Read` 工具直接读取

---

#### 方式 C：直接粘贴

用户粘贴的内容直接作为文本原材料，无需调用任何工具。

---

如果用户说"没有文件"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析原材料

将收集到的所有原材料和用户填写的基础信息汇总，按以下两条线分析：

**线路 A（Life Skill - 生活技能）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/life_analyzer.md` 中的提取维度
- 提取：兴趣爱好、生活经历、观点看法、沟通风格

**线路 B（Persona）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的标签翻译为具体行为规则（参见标签翻译表）
- 从原材料中提取：表达风格、决策模式、人际行为

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/life_builder.md` 生成 Life Skill 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成 Persona 内容（5 层结构）。

向用户展示摘要（各 5-8 行），询问：

```
Life Skill 摘要：
  - 兴趣：{xxx}
  - 经历：{xxx}
  - 观点：{xxx}
  ...

Persona 摘要：
  - 核心性格：{xxx}
  - 表达风格：{xxx}
  - 沟通方式：{xxx}
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p classmates/{slug}/versions
mkdir -p classmates/{slug}/knowledge/docs
mkdir -p classmates/{slug}/knowledge/messages
```

**2. 写入 life.md**（用 Write 工具）：
路径：`classmates/{slug}/life.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`classmates/{slug}/persona.md`

**4. 写入 meta.json**（用 Write 工具）：
路径：`classmates/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "school": "{school}",
    "grade": "{grade}",
    "major": "{major}",
    "relation": "{relation}"
  },
  "tags": {
    "personality": [...],
    "interests": [...]
  },
  "impression": "{impression}",
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`classmates/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: classmate-{slug}
description: {name}，{school} {grade} {major}
user-invocable: true
---

# {name}

{school} {grade} {major}{如有关系则附上}

---

## PART A：生活技能

{life.md 全部内容}

---

## PART B：人物性格

{persona.md 全部内容}

---

## 运行规则

1. 先由 PART B 判断：用什么态度接这个任务？
2. 再由 PART A 执行：用你的生活经验完成任务
3. 输出时始终保持 PART B 的表达风格
4. PART B Layer 0 的规则优先级最高，任何情况下不得违背
```

告知用户：

```
✅ 同学 Skill 已创建！

文件位置：classmates/{slug}/
触发词：/{slug}（完整版）
        /{slug}-life（仅生活技能）
        /{slug}-persona（仅人物性格）

如果用起来感觉哪里不对，直接说"他不会这样"，我来更新。
```

---

## 进化模式：追加文件

用户提供新文件或文本时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `classmates/{slug}/life.md` 和 `persona.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./classmates
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 life.md + persona.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"不对"/"应该是"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Life（生活/兴趣）还是 Persona（性格/沟通）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-classmates`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./classmates
```

`/classmate-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./classmates
```

`/delete-classmate {slug}`：
确认后执行：
```bash
rm -rf classmates/{slug}
```

---
