# myfinancing.asia 公开落地页

用于展示 Claude 账号托管与 API 中转服务的纯静态落地页。

## 文件说明

- `index.html`：主落地页（含按月/按年切换、共享 IP / 独享出口 IP / 自备 IP 三档套餐、快速接入示例、FAQ 与联系入口）
- `terms.html`：服务条款
- `privacy.html`：隐私政策
- `robots.txt` / `sitemap.xml`：搜索引擎收录配置
- `server.py`：本地轻量 HTTP 服务（默认 `127.0.0.1:8781`，用于本地预览或经 Cloudflare Tunnel 托管）

## 修改价格

打开 `index.html`，搜索 `data-monthly` 和 `data-yearly`，把 `¥ 待定` 替换为实际价格即可。

## 部署方式

### 方式一：Cloudflare Pages（推荐，方案 A）

1. 登录 Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Upload assets**（直接上传本目录中的 `index.html`、`terms.html`、`privacy.html`、`robots.txt`、`sitemap.xml`）。
2. 在该 Pages 项目的 **Custom domains** 中绑定 `myfinancing.asia`（以及可选的 `www.myfinancing.asia`）。
3. 绑定完成后，访问 `https://myfinancing.asia/`，并前往 Google Search Console / Bing Webmaster Tools 提交 `https://myfinancing.asia/sitemap.xml`。

### 方式二：通过本机 Cloudflare Tunnel 托管

1. 启动本地服务（默认监听 `127.0.0.1:8781`）：
   ```bash
   python3 /home/chen/apps/landing-page/server.py
   ```
2. 在 `/home/chen/.cloudflared/clirelay.yml` 的 `ingress:` 中新增：
   ```yaml
   - hostname: myfinancing.asia
     service: http://127.0.0.1:8781
   - hostname: www.myfinancing.asia
     service: http://127.0.0.1:8781
   ```
3. 为 `myfinancing.asia` 添加 Cloudflare Tunnel DNS 路由（`cloudflared tunnel route dns ...`）并重启 `cloudflared`。
