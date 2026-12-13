2026-12-13
# Claude Code 安装与使用教程：跳过网页登录，接入自己的 API

已经有 API Key？先安装 Claude Code，再设置接口地址和密钥，最后用一条命令测试。本文以 ClaudePool 为例，也适用于自建的 Anthropic 兼容网关和 Anthropic 官方 API Key。

## 先确认你的 API 用哪种认证

这里的“跳过登录”指用有效的 API Key 代替 Claude 账号网页登录。你需要的是终端里的 Claude Code CLI。已经装好的读者可以直接跳到对应系统的配置步骤。

- **ClaudePool 用户**用开通后取得的 Key，地址填 `https://api.myfinancing.asia`，按下方默认示例操作。不要在地址后加 `/v1` 或 `/v1/messages`。
- **自建或其他中转 API** 先确认服务支持 Anthropic Messages 接口和流式响应。把示例地址换成服务商提供的基础地址。如果只支持 OpenAI 的 `/v1/chat/completions`，仅换地址无法按本文接入。
- **Anthropic 官方 Key** 直接看下方“官方 Key”一节。请勿把官方密钥发给第三方网关。

服务商要求 `Authorization: Bearer` 时用 `ANTHROPIC_AUTH_TOKEN`，要求 `x-api-key` 时用 `ANTHROPIC_API_KEY`。两者选一个，输入原始密钥即可，不要自己加 Bearer 前缀。

## 安装 Claude Code

**Windows** 打开 PowerShell，运行下面这一条。建议同时安装 [Git for Windows](https://git-scm.com/downloads/win)，以便 Claude Code 调用 Bash。

~~~powershell
irm https://claude.ai/install.ps1 | iex
~~~

**macOS、Linux 或 WSL** 打开终端，运行下面这一条。

~~~bash
curl -fsSL https://claude.ai/install.sh | bash
~~~

以上命令会下载并运行[官方安装脚本](https://code.claude.com/docs/en/quickstart)。安装完成后重新打开终端，检查版本。

~~~bash
claude --version
~~~

看到版本号即可。**先别运行裸命令 `claude`**。如果已经停在登录界面，按 Ctrl+C 退出，先在终端里配置 API。以下两节按系统选一节即可。

## Windows PowerShell 接入自己的 API

打开一个新的 PowerShell 窗口，复制下方整段。使用其他网关时先修改第二行。出现密钥提示后再粘贴 Key，按回车确认。

~~~powershell
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
$env:ANTHROPIC_BASE_URL = "https://api.myfinancing.asia"
$secret = Read-Host "输入网关 API Key" -AsSecureString
$env:ANTHROPIC_AUTH_TOKEN = [System.Net.NetworkCredential]::new("", $secret).Password
Remove-Variable secret
~~~

如果网关要求 **x-api-key**，在上面这段执行完后再运行以下两行，切换认证方式。

~~~powershell
$env:ANTHROPIC_API_KEY = $env:ANTHROPIC_AUTH_TOKEN
Remove-Item Env:ANTHROPIC_AUTH_TOKEN
~~~

接下来留在这个窗口，跳到“测试连接”。

## macOS、Linux、WSL 接入自己的 API

以下命令适用于 Bash 和 Zsh。使用其他网关时先修改第二行。看到提示后粘贴 Key 并按回车，输入时屏幕不会显示字符。

~~~bash
unset ANTHROPIC_API_KEY
export ANTHROPIC_BASE_URL="https://api.myfinancing.asia"
printf "输入网关 API Key: "; IFS= read -rs ANTHROPIC_AUTH_TOKEN; printf '\n'; export ANTHROPIC_AUTH_TOKEN
~~~

如果网关要求 **x-api-key**，再运行以下两行。ClaudePool 的默认示例可直接跳到“测试连接”。

~~~bash
export ANTHROPIC_API_KEY="$ANTHROPIC_AUTH_TOKEN"
unset ANTHROPIC_AUTH_TOKEN
~~~

## 官方 Key 直连 Anthropic

只在使用 Anthropic 官方 Key 时执行本节。先确认用户及项目设置中没有其他网关地址。以下命令会清除当前终端里的自定义地址和 Bearer 令牌。

**Windows PowerShell**

~~~powershell
Remove-Item Env:ANTHROPIC_BASE_URL, Env:ANTHROPIC_AUTH_TOKEN -ErrorAction SilentlyContinue
$secret = Read-Host "输入 Anthropic API Key" -AsSecureString
$env:ANTHROPIC_API_KEY = [System.Net.NetworkCredential]::new("", $secret).Password
Remove-Variable secret
~~~

**macOS、Linux 或 WSL**

~~~bash
unset ANTHROPIC_BASE_URL ANTHROPIC_AUTH_TOKEN
printf "输入 Anthropic API Key: "; IFS= read -rs ANTHROPIC_API_KEY; printf '\n'; export ANTHROPIC_API_KEY
~~~

## 测试连接，跳过账号网页登录

在**刚才配置密钥的窗口**中进入一个空白练习目录，运行一次性请求。真实接口会按服务商规则消耗额度。

~~~bash
mkdir claude-demo
cd claude-demo
claude -p "只回复 OK"
~~~

`-p` 表示回答后退出。看到 OK 或正常文字回复，说明模型调用成功。再去服务商的用量页面核对这次请求，确认走的是预期渠道。ClaudePool 用户可以打开[用量控制台](https://api.myfinancing.asia/manage/apikey-lookup)。

如果网关只给你开通了指定模型，用实际模型 ID 替换下面引号里的内容。启动交互模式时也可以带上相同的 `--model` 参数。

~~~bash
claude --model "服务商提供的模型ID" -p "只回复 OK"
~~~

## 开始使用 Claude Code

继续在同一个终端运行以下命令，进入对话模式。

~~~bash
claude
~~~

首次启动可能让你选择主题、确认使用检测到的 API Key 或信任当前目录。核对密钥来源和目录后再确认。这些提示与浏览器账号登录是不同的步骤。在 Claude Code 输入框中输入 `/status`，检查当前使用的认证方式和模型。

现在可以直接用中文发任务。例如在刚才的空目录里依次发送下面两条消息。

~~~text
请新建一个 index.html，做一个能点击加一和清零的计数器。使用原生 HTML、CSS 和 JavaScript，不安装任何依赖。
~~~

确认写入后，用浏览器打开 index.html。点击三次加一，再点清零，观察数字是否从 3 回到 0。然后继续输入：

~~~text
加一个减一按钮，最小值是 0。只修改 index.html，完成后告诉我怎么验证边界情况。
~~~

用 `/exit` 结束会话。要处理已有项目，先在终端用 `cd` 进入项目目录，再执行 `claude`。第一次可以要求它“先阅读项目，告诉我如何启动，不要修改文件”。

## 下次打开终端还要重新配置吗？

上面的设置只对当前终端及其子进程生效。想保留网关地址，可以把下面的配置合并到用户设置文件。Windows 路径为 `%USERPROFILE%\.claude\settings.json`，macOS 和 Linux 为 `~/.claude/settings.json`。已有文件时保留原有字段，把地址加入现有的 env 对象。

~~~json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.myfinancing.asia"
  }
}
~~~

该地址会作用于这个用户的所有项目。经常在官方接口和网关之间切换时，建议沿用临时配置。上面的 JSON 只保存地址，每次新开终端仍需提供密钥。要自动读取密钥，可按[官方认证文档](https://code.claude.com/docs/en/authentication)配置 `apiKeyHelper` 对接本机密钥管理器。不要把真实 Key 提交到项目仓库或发到聊天窗口。

## 仍然要求登录，或者请求失败怎么办？

- **启动后仍要求网页登录**。退出后确认在设置变量的同一窗口运行了 `claude -p`。如果此前用 `/login` 保存过其他凭据，先看 `/status`。确定要移除旧登录时才执行 `/logout`，然后重新配置并启动。受组织强制登录策略管理的设备需要联系管理员。
- **一次性请求成功，交互模式却没用自己的 Key**。如果用的是 `ANTHROPIC_API_KEY`，在 `/config` 检查 “Use custom API key” 是否启用。检查是否还设置了优先级更高的 `ANTHROPIC_AUTH_TOKEN`。
- **401 或 403**。核对密钥是否属于该服务、是否过期、认证头是否匹配，以及账号是否有模型权限。不要把完整密钥截图发给别人。
- **404 或找不到模型**。检查基础地址是否重复包含 `/v1`，再核对网关支持的模型 ID。若提示找不到 claude 命令，请参考[安装排查指南](https://code.claude.com/docs/en/troubleshooting)检查 PATH。
