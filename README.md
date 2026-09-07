# Anime MV Ref2V · MiniMax H3

面向 **MiniMax H3 Reference-to-Video（ref2va / r2v）** 的动漫 MV / PV 提示词与分镜编排 skill。

将角色参考图、参考音频和创作要求组织成带时间段的镜头提示词，覆盖角色绑定、镜头运动、动态排版、UI / HUD、漫画网点和高潮定格等视觉设计。

This agent skill helps compose anime music-video and promotional-video prompts for MiniMax H3 using character references, soundtrack references, timed cuts, and motion-graphics vocabulary.

## 内容

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | Skill 入口、提示词结构与音画同步流程 |
| [references/h3_prompt_patterns.md](references/h3_prompt_patterns.md) | 参考素材标签、镜头结构和节奏阶段示例 |
| [references/visual_design_vocab.md](references/visual_design_vocab.md) | 动漫 MV 构图、排版、图形与材质词汇 |
| [scripts/audio_beat_analyzer.py](scripts/audio_beat_analyzer.py) | WAV 音频每秒 RMS 能量分析辅助脚本 |

## 安装与使用

```bash
git clone https://github.com/SeOgi-Tsu/anime-mv-ref2v.git
```

将仓库文件夹放入你使用的 AI agent 支持的 skills 目录，保留 `SKILL.md`、`references/` 和 `scripts/` 的相对位置；也可以让 agent 直接读取本仓库的 `SKILL.md`。

示例请求：

```text
使用 anime-mv-ref2v，为 MiniMax H3 编写一段 10 秒动漫 MV 提示词。
以提供的角色图作为 <Picture 1>，音乐作为 <Audio 1>。
画面使用青色与洋红配色、动态歌词排版和漫画网点，
根据实际音乐安排镜头与高潮，最后以角色海报构图定格。
```

生成结果用于你已有的 H3 工作流。本仓库提供提示词指导和音频分析辅助，不包含模型权重、视频生成服务或参考素材。

## 音频分析辅助

需要 Python 3 和 NumPy：

```bash
python -m pip install -r requirements.txt
python scripts/audio_beat_analyzer.py path/to/audio.wav
```

当前脚本按 **16-bit PCM WAV、单声道或双声道** 解析输入；其他格式请先转换。它输出每秒 RMS 能量，并标出能量最高的秒级区间。它不检测 BPM，也不提供精确节拍或采样级 drop 时间；分镜时间仍需结合实际试听确定。

## 使用说明

- 10 秒镜头安排和配色都是可调整的创作示例。
- 参考标签与输入方式需与你使用的 H3 工作流保持一致。
- 本项目为社区 skill，与 MiniMax 无隶属关系。
