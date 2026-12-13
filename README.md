# ClaudePool · Claude 账号租借与托管

ClaudePool 提供 Claude 账号租借咨询和自有账号托管服务。租借通过中转 API 使用，不提供 Claude 登录凭据。托管可选自备、共享或独享出口 IP。

- 官方网站：https://claude.myfinancing.asia/
- 完整使用教程：https://claude.myfinancing.asia/guides/claude-hosting-guide.html
- 用户控制台：https://api.myfinancing.asia/manage/apikey-lookup
- 联系邮箱：1930151466@qq.com

## 核心特性

- **随时随地安心使用**：所有请求均经固定托管出口 IP 转发，不必担心切换 Wi-Fi、手机热点或忘开代理导致暴露真实位置信息。
- **四档早鸟价出口方案**（需自行提供 Claude 账号）：
  - 自备 IP 托管版：¥9.9 / 月
  - 共享 IP 托管版：¥19.9 / 月
  - 独享 ISP 出口版：¥39.9 / 月（可选日本、美国、英国、德国、土耳其等多地区 IP）
  - 独享住宅代理版：¥49.9 / 月（1GB 流量起步，多地区可选）
- **原生工具兼容**：支持 Claude Code CLI、Cursor、Cline、Roo Code、Cherry Studio 与标准 Anthropic / OpenAI 协议。

## 仓库结构

- `index.html`：主落地页
- `guides/claude-hosting-guide.html`：Claude 账号托管与接入完全指南
- `terms.html` / `privacy.html`：服务条款与隐私政策
- `robots.txt` / `sitemap.xml`：搜索引擎收录配置
