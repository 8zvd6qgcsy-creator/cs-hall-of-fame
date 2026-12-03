# Changelog

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [Unreleased]

### 新增

- **GitHub Actions CI**：新增 `.github/workflows/ci.yml`，在 Push / PR 时自动执行 HTML 结构校验与内嵌 JavaScript 语法检查（`node --check`）。
- **项目配置**：新增 `.gitignore`（忽略 `.DS_Store`、`__pycache__/`、`node_modules/` 等本地文件）。

### 测试

- 新增 `tests/test_index.py`，校验 `index.html` 文档完整性、`<script>`/`<style>` 标签配对、Git 冲突标记及 `README.md` 引用。

### 文档

- 完善 `README.md`：补充 CI 状态徽章、特性说明、本地启动方式（直接打开或静态服务器）、测试命令与目录结构。
