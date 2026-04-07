# Pi5 Offline Translation System

Raspberry Pi 5 上的全离线双语语音交互系统。

## Project Overview

在 Pi5 上部署离线 ASR + MT + TTS 模型，实现中英双语语音交互，支持历史记录和录音导出。

## Six Core Features

1. A 文字 → A 语音 (TTS)
2. B 语音 → B 文字 (ASR)
3. A 文字 → B 语音 (MT + TTS)
4. B 语音 → A 文字 (ASR + MT)
5. 历史记录：最近 5 条，可导出
6. 录音：单次 3 分钟上限，最多 5 个文件，可导出

## Tech Stack

| Component | Tool | Notes |
|-----------|------|-------|
| ASR | Vosk (primary) / Whisper-tiny (fallback) | 离线语音识别 |
| MT | Argos Translate (OpenNMT) | 离线神经机器翻译 |
| TTS | piper-tts (primary) / eSpeak-ng (fallback) | 离线语音合成 |
| Audio | ReSpeaker 2-Mics Pi HAT V2 + ALSA | I²S 双麦克风阵列 |
| Language | Python 3.11+ | 主开发语言 |
| API | Flask | 轻量级导出接口 |
| Platform | Raspberry Pi 5 (ARM64, 8GB RAM) | 目标硬件 |

## Directory Structure

```
pi5-translator/
├── main.py              # 入口
├── app/                 # 应用逻辑、模式控制
├── models/              # ASR/MT/TTS 模块封装
│   ├── asr.py
│   ├── mt.py
│   ├── tts.py
│   └── data/            # 模型文件
├── audio/               # 音频采集/播放模块
├── pipeline/            # ASR→MT→TTS 管线
├── api/                 # Flask 导出接口
├── storage/             # 历史记录/录音文件管理
├── hardware/            # 驱动脚本、ALSA 配置
├── scripts/             # 环境安装、模型下载
├── config/              # 配置文件
├── tests/               # 测试
├── benchmarks/          # 性能基准测试
├── data/                # 运行时数据
│   ├── history/         # 历史记录 (最多 5 条)
│   └── recordings/      # 录音文件 (最多 5 个)
└── docs/                # 文档
```

## Key Constraints

- **全离线运行**：所有功能不依赖网络
- **Pi5 资源限制**：所有模型内存总占用 < 2GB
- **实时性**：单句处理延迟 < 5 秒
- **音频标准**：16kHz, 16-bit, Mono WAV

## Agent Team

```
User (Product Owner)
  └── Tech Lead (opus) — 架构设计、跨模块协调
        ├── Embedded Engineer (sonnet) — 硬件/音频/ALSA/驱动
        ├── ML Engineer (sonnet) — ASR/MT/TTS 模型集成
        ├── Python Developer (sonnet) — 应用逻辑/API/存储
        └── QA Lead (sonnet) — 测试/验证
```

## Development Rules

- Python coding: `.claude/rules/python-coding-rules.md`
- Code review: `.claude/rules/code-review-rules.md`
- Commit format: `.claude/rules/commit-rules.md`
- Agent coordination: `.claude/rules/coordination-rules.md`

## Quick Reference

- 技术选型报告: `deep-research-report.md`
- 会话状态: `production/session-state/active.md`
