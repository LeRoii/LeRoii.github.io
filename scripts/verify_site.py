#!/usr/bin/env python3
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
errors = []


def require_file(relative):
    path = ROOT / relative
    if not path.is_file():
        errors.append(f"missing file: {relative}")
    return path


required_files = [
    "_config.yml",
    "index.markdown",
    "archive.md",
    "about.markdown",
    "workshop/index.md",
    "workshop/electronics-foundations.md",
    "workshop/common-interface-foundations.md",
    "workshop/linux-basics-commands.md",
    "workshop/ubuntu-opencv-concepts.md",
    "workshop/python-opencv-devtools-concepts.md",
    "workshop/wokwi-gpio-interrupt-pwm-concepts.md",
    "workshop/wokwi-browser-demo.md",
    "tasks/index.md",
    "tasks/ubuntu-opencv-week1.md",
    "tasks/ubuntu-python-opencv-week2.md",
    "tasks/wokwi-gpio-interrupt-pwm-week3.md",
    "tasks/wokwi-adc-pwm-week4.md",
    "raspberry-pi/index.md",
    "raspberry-pi/200.md",
    "raspberry-pi/201.md",
    "_layouts/default.html",
    "_layouts/home.html",
    "_layouts/archive.html",
    "_layouts/article.html",
    "_layouts/post.html",
    "_includes/site-header.html",
    "_includes/site-footer.html",
    "assets/css/style.scss",
]
for filename in required_files:
    require_file(filename)

routes = {
    "index.markdown": "/",
    "archive.md": "/archive/",
    "about.markdown": "/about/",
    "workshop/index.md": "/workshop/",
    "workshop/electronics-foundations.md": "/workshop/electronics-foundations/",
    "workshop/common-interface-foundations.md": "/workshop/common-interface-foundations/",
    "workshop/linux-basics-commands.md": "/workshop/linux-basics-commands/",
    "workshop/ubuntu-opencv-concepts.md": "/workshop/ubuntu-opencv-concepts/",
    "workshop/python-opencv-devtools-concepts.md": "/workshop/python-opencv-devtools-concepts/",
    "workshop/wokwi-gpio-interrupt-pwm-concepts.md": "/workshop/wokwi-gpio-interrupt-pwm-concepts/",
    "workshop/wokwi-browser-demo.md": "/workshop/wokwi-browser-demo/",
    "tasks/index.md": "/tasks/",
    "tasks/ubuntu-opencv-week1.md": "/tasks/ubuntu-opencv-week1/",
    "tasks/ubuntu-python-opencv-week2.md": "/tasks/ubuntu-python-opencv-week2/",
    "tasks/wokwi-gpio-interrupt-pwm-week3.md": "/tasks/wokwi-gpio-interrupt-pwm-week3/",
    "tasks/wokwi-adc-pwm-week4.md": "/tasks/wokwi-adc-pwm-week4/",
    "raspberry-pi/index.md": "/raspberry-pi/",
    "raspberry-pi/200.md": "/raspberry-pi/200/",
    "raspberry-pi/201.md": "/raspberry-pi/201/",
}
for filename, route in routes.items():
    path = ROOT / filename
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        if not re.search(rf"(?m)^permalink:\s*{re.escape(route)}\s*$", text):
            errors.append(f"wrong or missing permalink in {filename}: {route}")

posts = sorted((ROOT / "_posts").glob("*"))
if len(posts) != 23:
    errors.append(f"historical post count changed: expected 23, got {len(posts)}")

lecture = require_file("workshop/electronics-foundations.md")
if lecture.is_file():
    lecture_text = lecture.read_text(encoding="utf-8")
    for heading in [
        "# 第1章 安全和基线测试",
        "# 第2章 焊接和返修",
        "# 第3章 万用表和直流电源",
    ]:
        if lecture_text.count(heading) != 1:
            errors.append(f"lecture heading count is not 1: {heading}")
    if re.search(r"(?m)^## .*实训任务", lecture_text):
        errors.append("lecture still contains training-task section")
    svg_refs = re.findall(r"\((/assets/images/electronics/[^)]+\.svg)\)", lecture_text)
    if len(svg_refs) != 5 or len(set(svg_refs)) != 5:
        errors.append(f"expected 5 unique SVG references, got {len(svg_refs)}")
    for reference in svg_refs:
        path = ROOT / reference.lstrip("/")
        if not path.is_file():
            errors.append(f"missing SVG reference target: {reference}")
            continue
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"invalid SVG XML {reference}: {exc}")

chapter4 = require_file("workshop/common-interface-foundations.md")
if chapter4.is_file():
    chapter4_text = chapter4.read_text(encoding="utf-8")
    if chapter4_text.count("# 第4章 共同接口基础") != 1:
        errors.append("Chapter 4 heading count is not 1")
    for phrase in ["示波器", "单片机最小系统", "GPIO", "UART", "统一接口表", "基线测试", "分组表"]:
        if phrase not in chapter4_text:
            errors.append(f"Chapter 4 missing content: {phrase}")
    svg_refs = re.findall(r"\((/assets/images/electronics/figure-4-[^)]+\.svg)\)", chapter4_text)
    if len(svg_refs) != 4 or len(set(svg_refs)) != 4:
        errors.append(f"expected 4 unique Chapter 4 SVG references, got {len(set(svg_refs))}")
    for reference in svg_refs:
        path = ROOT / reference.lstrip("/")
        if not path.is_file():
            errors.append(f"missing Chapter 4 SVG reference target: {reference}")
            continue
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"invalid Chapter 4 SVG XML {reference}: {exc}")

concepts = require_file("workshop/ubuntu-opencv-concepts.md")
if concepts.is_file():
    concepts_text = concepts.read_text(encoding="utf-8")
    for phrase in ["Ubuntu 与 OpenCV 开发基础概念", "ISO", "UEFI", "APT", "GCC", "CMake", "pkg-config", "cv::Mat", "概念与任务书对照表"]:
        if phrase not in concepts_text:
            errors.append(f"Ubuntu/OpenCV concepts missing content: {phrase}")
    svg_refs = re.findall(r"\((/assets/images/electronics/figure-uoc-[^)]+\.svg)\)", concepts_text)
    if len(svg_refs) != 3 or len(set(svg_refs)) != 3:
        errors.append(f"expected 3 unique Ubuntu/OpenCV SVG references, got {len(set(svg_refs))}")
    for reference in svg_refs:
        path = ROOT / reference.lstrip("/")
        if not path.is_file():
            errors.append(f"missing Ubuntu/OpenCV SVG reference target: {reference}")
            continue
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"invalid Ubuntu/OpenCV SVG XML {reference}: {exc}")

header = require_file("_includes/site-header.html")
if header.is_file():
    header_text = header.read_text(encoding="utf-8")
    for label, route in [
        ("电子创新工作室资料", "/workshop/"),
        ("任务分配", "/tasks/"),
        ("树莓派", "/raspberry-pi/"),
        ("过往资料", "/archive/"),
        ("关于", "/about/"),
    ]:
        if label not in header_text or route not in header_text:
            errors.append(f"navigation entry missing: {label} -> {route}")

task_page = require_file("tasks/ubuntu-opencv-week1.md")
if task_page.is_file():
    task_text = task_page.read_text(encoding="utf-8")
    for removed in ["教师确认栏", "教师签字", "安装前教师确认表"]:
        if removed in task_text:
            errors.append(f"task page still contains removed content: {removed}")
    for retained in ["安全红线", "备份", "目标硬盘", "SHA-256", "OpenCV 工程重建"]:
        if retained not in task_text:
            errors.append(f"task page missing required content: {retained}")
    if "/workshop/ubuntu-opencv-concepts/" not in task_text or "先阅读" not in task_text:
        errors.append("task page missing prerequisite concepts link")

week2_page = require_file("tasks/ubuntu-python-opencv-week2.md")
if week2_page.is_file():
    week2_text = week2_page.read_text(encoding="utf-8")
    for phrase in ["上周装好的 Ubuntu", "MobaXterm", "<details markdown=\"1\">", "conda create -n week2_cv", "/workshop/python-opencv-devtools-concepts/"]:
        if phrase not in week2_text:
            errors.append(f"week 2 task missing content: {phrase}")
    if week2_text.count("<details") != week2_text.count("</details>"):
        errors.append("week 2 reference code disclosure is not balanced")

week2_concepts = require_file("workshop/python-opencv-devtools-concepts.md")
if week2_concepts.is_file():
    concepts_text = week2_concepts.read_text(encoding="utf-8")
    for phrase in ["先与上周的 C/C++ 比一比", "Python 解释器", "GitHub", "SFTP", "conda 环境", "/tasks/ubuntu-python-opencv-week2/"]:
        if phrase not in concepts_text:
            errors.append(f"week 2 concepts missing content: {phrase}")

for page in [
    "tasks/wokwi-gpio-interrupt-pwm-week3.md",
    "tasks/wokwi-adc-pwm-week4.md",
    "workshop/wokwi-gpio-interrupt-pwm-concepts.md",
    "workshop/wokwi-browser-demo.md",
]:
    path = require_file(page)
    if not path.is_file():
        continue
    for reference in re.findall(r"(?:!?)\[[^]]*\]\((/assets/images/wokwi/[^)]+)\)", path.read_text(encoding="utf-8")):
        require_file(reference.lstrip("/"))

for index_file, route in [
    ("workshop/index.md", "/workshop/linux-basics-commands/"),
    ("_layouts/home.html", "/workshop/linux-basics-commands/"),
    ("tasks/index.md", "/tasks/ubuntu-python-opencv-week2/"),
    ("workshop/index.md", "/workshop/python-opencv-devtools-concepts/"),
    ("_layouts/home.html", "/workshop/python-opencv-devtools-concepts/"),
    ("tasks/index.md", "/tasks/wokwi-gpio-interrupt-pwm-week3/"),
    ("tasks/index.md", "/tasks/wokwi-adc-pwm-week4/"),
    ("workshop/index.md", "/workshop/wokwi-gpio-interrupt-pwm-concepts/"),
    ("_layouts/home.html", "/workshop/wokwi-gpio-interrupt-pwm-concepts/"),
    ("raspberry-pi/index.md", "/raspberry-pi/200/"),
    ("raspberry-pi/index.md", "/raspberry-pi/201/"),
]:
    if route not in (ROOT / index_file).read_text(encoding="utf-8"):
        errors.append(f"new content missing from {index_file}: {route}")

for board in ("200", "201"):
    page = require_file(f"raspberry-pi/{board}.md")
    if page.is_file():
        page_text = page.read_text(encoding="utf-8")
        for label in ("热点密码", "树莓派系统及 SSH 密码", "VNC 远程桌面密码"):
            if f"| {label} | 向项目组教师领取 |" not in page_text:
                errors.append(f"raspberry-pi/{board}.md needs a private-credential placeholder for {label}")
        if "公开阅读版" not in page_text:
            errors.append(f"raspberry-pi/{board}.md needs a public-copy notice")

css = require_file("assets/css/style.scss")
if css.is_file():
    css_text = css.read_text(encoding="utf-8")
    checks = {
        "rounded primary button": r"\.button-primary\s*\{[^}]*border-radius:\s*12px",
        "mobile breakpoint": r"@media\s*\(max-width:\s*720px\)",
        "wide-content scroll": r"overflow-x:\s*auto",
        "long-title wrapping": r"overflow-wrap:\s*anywhere",
    }
    for name, pattern in checks.items():
        if not re.search(pattern, css_text, flags=re.S):
            errors.append(f"missing CSS rule: {name}")

if errors:
    print("site verification: FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("site verification: PASS")
print(f"historical posts: {len(posts)}")
print("workshop chapters: 4")
print("workshop SVGs: 12")
