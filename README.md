# CS 名人堂 · 选手抽卡

<p>
  <a href="https://github.com/8zvd6qgcsy-creator/cs-hall-of-fame/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/8zvd6qgcsy-creator/cs-hall-of-fame/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="offline" src="https://img.shields.io/badge/Offline-Single%20HTML-4fb67a">
</p>

打开 `index.html` 即玩，无需联网、无需安装、无后端依赖。

## ✨ 特性

- **331 位 CS 职业选手**：完整收录历史知名选手数据
- **评分评级体系**：基于 HLTV 2013–2025 年度 Top 20 历史排名
- **丰富视觉呈现**：真实战队队标 / 程序化像素形象 / 3D 奖杯陈列柜

## 🚀 快速开始

### 方式一：直接打开

双击或用浏览器直接打开仓库根目录的 `index.html` 即可开始抽卡。

### 方式二：本地静态服务器

```bash
python3 -m http.server 8000
```

然后在浏览器访问 `http://localhost:8000`。

## 🧪 验证与测试

仓库内置结构与语法校验测试，用于检查 `index.html` 的文档结构、标签配对以及内嵌 JavaScript 语法：

```bash
python3 -m unittest discover -s tests -v
```

## 📁 目录结构

```text
.
├── index.html                  # 单文件完整游戏（HTML / CSS / JS / 数据）
├── tests/
│   └── test_index.py           # HTML 结构与完整性校验测试
├── .github/workflows/
│   └── ci.yml                  # GitHub Actions 自动化校验工作流
├── .gitignore
└── README.md
```

## 📜 数据来源与声明

- 数据来源：HLTV 榜单、Steam 官方 Major 贴纸、csdailygame。
- 本项目仅供学习与个人娱乐，选手与战队相关权利归各自所有者。
