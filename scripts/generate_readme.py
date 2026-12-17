#!/usr/bin/env python3
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "skills" / "_manifest.json"
README_PATH = ROOT / "README.md"
REPO_SLUG = "AxT-Team/uapi-agent-skills"
CATEGORY_TITLES = {
    "Misc": "常用工具",
    "Image": "图片处理",
    "Text": "文本处理",
    "Network": "网络工具",
    "Social": "社交平台",
    "Game": "游戏相关",
    "Random": "随机内容",
    "Translate": "翻译能力",
    "WebParse": "网页解析",
    "Convert": "格式转换",
    "Status": "状态查询",
    "Daily": "每日内容",
    "Poem": "语录内容",
    "Dictionary": "词典查询",
    "Food": "美食菜谱",
    "AI & Models": "AI 与模型",
    "代码执行": "代码执行",
    "水印与 AIGC 标识": "水印与 AIGC 标识",
}


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def render_category_block(skills: list[dict]) -> list[str]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for skill in skills:
        grouped[skill["tag"]].append(skill)

    ordered_groups = sorted(grouped.items(), key=lambda item: (-len(item[1]), item[0]))
    lines: list[str] = []

    for tag, entries in ordered_groups:
        category_title = CATEGORY_TITLES.get(tag, tag)
        ordered_entries = sorted(
            entries,
            key=lambda item: (item["summary"], item["method"], item["path"], item["skill_name"]),
        )
        lines.extend(
            [
                f"### {category_title}",
                "",
                "<details>",
                f"<summary>展开查看 {category_title}</summary>",
                "",
            ]
        )

        for entry in ordered_entries:
            install_command = f"npx skills add {REPO_SLUG} --skill {entry['skill_name']}"
            lines.extend(
                [
                    "<details>",
                    f"<summary>{entry['summary']}</summary>",
                    "",
                    f"- Skill：`{entry['skill_name']}`",
                    f"- 接口：`{entry['method']} {entry['path']}`",
                    f"- 安装命令：`{install_command}`",
                    "",
                    "</details>",
                    "",
                ]
            )

        lines.extend(["", "</details>", ""])

    return lines


def build_readme() -> str:
    manifest = load_manifest()
    skills = manifest["skills"]
    count = manifest["skill_count"]

    lines = [
        "# UAPI Agent Skills",
        "",
        "[![skills.sh](https://skills.sh/b/AxT-Team/uapi-agent-skills)](https://skills.sh/AxT-Team/uapi-agent-skills)",
        "[![GitHub](https://img.shields.io/github/stars/AxT-Team/uapi-agent-skills?style=social)](https://github.com/AxT-Team/uapi-agent-skills)",
        "[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)",
        "",
        "> Official Agent Skills for the [uapis.cn](https://uapis.cn) public API",
        f"> platform. **{count} single-endpoint skills**, each one wrapping a single",
        "> UAPI HTTP operation so an AI agent can pick exactly the tool it needs.",
        "",
        "## English summary",
        "",
        f"This repository ships **{count} [Agent Skills](https://agentskills.io)** that map",
        "1-to-1 to endpoints of the [UAPI](https://uapis.cn) public API platform",
        "(network lookups, text utilities, image processing, social-platform queries,",
        "translation, search, weather, time, OCR, and more).",
        "",
        "Install with the [`skills`](https://skills.sh) CLI by vercel-labs:",
        "",
        "```bash",
        "# Browse without installing",
        f"npx skills add {REPO_SLUG} --list",
        "",
        "# Install a single endpoint",
        f"npx skills add {REPO_SLUG} --skill uapi-get-misc-weather",
        "",
        "# Install everything globally",
        f"npx skills add {REPO_SLUG} --all -g",
        "```",
        "",
        "After installing, your AI agent (Claude Code, Codex, Cursor, OpenCode, Gemini,",
        "…) will have a pre-validated tool definition for that UAPI endpoint —",
        "including parameters, default values, response schema, and rate-limit",
        "guidance.",
        "",
        "See [`AGENTS.md`](./AGENTS.md) for the full agent-facing playbook, or browse",
        "the [uapis.cn docs](https://uapis.cn/docs/api-reference/introduction) for the",
        "underlying REST reference.",
        "",
        "## 中文说明",
        "",
        f"这个仓库包含 {count} 个单接口 skill，每个 skill 只对应一个 UAPI 接口。",
        "",
        "如果你只想让 AI 使用某一个具体接口，可以直接在下面按分类展开，找到对应的 skill 后复制安装命令。",
        "",
        "",
    ]
    lines.extend(render_category_block(skills))
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    README_PATH.write_text(build_readme(), encoding="utf-8")


if __name__ == "__main__":
    main()
