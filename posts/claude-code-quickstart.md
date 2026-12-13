2026-12-13
# Claude Code 如何在 settings.json 里配置自己的 API

安装好 Claude Code 后，把 API 地址、密钥和模型填进用户配置文件，保存一次，以后直接运行 claude 即可。

使用桌面应用的读者请看 [Claude Desktop 多模型配置](/blog/claude-desktop-models/)。以下配置用于终端版 Claude Code。

## 1. 打开配置文件

- **Windows**：按 Win + R，输入 `%USERPROFILE%\.claude`，回车。
- **macOS**：在 Finder 按 Command + Shift + G，输入 `~/.claude`，回车。
- **Linux**：在主目录按 Ctrl + H 显示隐藏文件，打开 `.claude` 文件夹。

用文本编辑器打开里面的 `settings.json`。没有就新建，注意文件名别变成 `settings.json.txt`。

## 2. 填入 API 地址、密钥和模型

如果文件是空的，直接复制下面这段。已有其他配置时，只把下方各项加到 `env` 里，保留原来的设置。

~~~json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.myfinancing.asia",
    "ANTHROPIC_AUTH_TOKEN": "替换成你的API密钥",
    "ANTHROPIC_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
~~~

- **地址**：ClaudePool 用户保留示例地址，其他用户填自己的网关基础地址。
- **密钥**：粘贴自己的 Key，保留双引号。网关要求 `x-api-key` 时，把 `ANTHROPIC_AUTH_TOKEN` 改名为 `ANTHROPIC_API_KEY`。
- **模型**：把 `ANTHROPIC_MODEL` 设为你的 Key 有权调用的完整模型 ID。示例默认使用 Opus 5.5。后三行分别指定 opus、sonnet 和 haiku 的版本，按需保留。

密钥会以明文保存在本机。请使用上面的个人配置文件，不要把它放进项目仓库或分享截图。

## 3. 保存并启动

退出已打开的 Claude Code，在项目目录打开终端，运行：

~~~bash
claude
~~~

输入 `/status` 查看当前模型，再发送“只回复 OK”。如果提示模型不存在或无权访问，请核对服务商提供的模型 ID 和密钥权限。

## 4. 随时切换模型

在 Claude Code 对话框里输入 `/model sonnet` 切换到 Sonnet 5.5，输入 `/model haiku` 切换到 Haiku 5.5，输入 `/model opus` 切回 Opus 5.5。也可以直接输入 `/model claude-opus-5` 或 `/model claude-sonnet-4-6` 选择特定版本。

只需更改启动模型时，修改 `ANTHROPIC_MODEL` 即可。更多选项见 [Claude Code 官方模型配置](https://code.claude.com/docs/en/model-config)。
