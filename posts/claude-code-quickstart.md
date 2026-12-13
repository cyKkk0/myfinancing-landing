2026-12-13
# Claude Code 如何在 settings.json 里配置自己的 API

安装好 Claude Code 后，把 API 地址和密钥填进用户配置文件，保存一次，以后直接运行 claude 即可。

## 1. 打开配置文件

- **Windows**：按 Win + R，输入 `%USERPROFILE%\.claude`，回车。
- **macOS**：在 Finder 按 Command + Shift + G，输入 `~/.claude`，回车。
- **Linux**：在主目录按 Ctrl + H 显示隐藏文件，打开 `.claude` 文件夹。

用文本编辑器打开里面的 `settings.json`。没有就新建，注意文件名别变成 `settings.json.txt`。

## 2. 填入 API 地址和密钥

如果文件是空的，直接复制下面这段。已有其他配置时，只把这两项加到 `env` 里，保留原来的设置。

~~~json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.myfinancing.asia",
    "ANTHROPIC_AUTH_TOKEN": "替换成你的API密钥"
  }
}
~~~

**使用 ClaudePool**，只改第二个值，粘贴自己的 Key，保留双引号。**使用其他兼容网关**，还要把第一个值换成网关提供的基础地址。如果网关要求 `x-api-key`，把 `ANTHROPIC_AUTH_TOKEN` 改名为 `ANTHROPIC_API_KEY`。

密钥会以明文保存在本机。请使用上面的个人配置文件，不要把它放进项目仓库或分享截图。

## 3. 保存并启动

退出已打开的 Claude Code，在项目目录打开终端，运行：

~~~bash
claude
~~~

输入“只回复 OK”。收到回复后，在自己的 API 服务商后台核对这次用量，就能确认请求走的是你配置的接口。
