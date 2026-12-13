2026-12-13
# Claude Desktop 如何接入自己的 API 并切换模型

一份可导入的 JSON 模板，包含 Opus 5.5、Opus 5、Sonnet 5.5、Sonnet 5、Sonnet 4.6 和 Haiku 5.5，还可以设置默认模型与 1M 上下文。

这份配置用于 Claude Desktop 的第三方推理模式。终端用户请看 [Claude Code 的 settings.json 配置](/blog/claude-code-quickstart/)。

## 1. 保存配置文件

[打开 JSON 模板](/blog/claude-desktop-template.json)，另存为 `claude-desktop.json`，或复制下方内容新建文件。把 `inferenceGatewayApiKey` 换成自己的密钥。其他网关用户还需修改 `inferenceGatewayBaseUrl`，按服务商要求选择 `bearer` 或 `x-api-key`。

**导入前**，对照网关的模型列表，只保留密钥能调用的条目。示例假设 Opus 5.5 已开通 1M 上下文，未确认时请将 `supports1m` 改为 `false`。填好密钥的文件含明文凭据，请勿分享。

~~~json
{
  "inferenceProvider": "gateway",
  "inferenceGatewayBaseUrl": "https://api.myfinancing.asia",
  "inferenceGatewayApiKey": "替换成你的API密钥",
  "inferenceGatewayAuthScheme": "bearer",
  "desktopHome": "standard",
  "modelPrefer1mContext": true,
  "inferenceModels": [
    {
      "name": "claude-opus-5-5",
      "labelOverride": "claude-opus-5-5",
      "anthropicFamilyTier": "opus",
      "behavesAs": "claude-opus-5-5",
      "isFamilyDefault": true,
      "supports1m": true
    },
    {
      "name": "claude-opus-5",
      "labelOverride": "claude-opus-5",
      "anthropicFamilyTier": "opus",
      "behavesAs": "claude-opus-5"
    },
    {
      "name": "claude-sonnet-5-5",
      "labelOverride": "claude-sonnet-5-5",
      "anthropicFamilyTier": "sonnet",
      "behavesAs": "claude-sonnet-5-5"
    },
    {
      "name": "claude-sonnet-5",
      "labelOverride": "claude-sonnet-5",
      "anthropicFamilyTier": "sonnet",
      "behavesAs": "claude-sonnet-5"
    },
    {
      "name": "claude-sonnet-4-6",
      "labelOverride": "claude-sonnet-4-6",
      "anthropicFamilyTier": "sonnet",
      "behavesAs": "claude-sonnet-4-6"
    },
    {
      "name": "claude-haiku-5-5",
      "labelOverride": "claude-haiku-5-5",
      "anthropicFamilyTier": "haiku",
      "behavesAs": "claude-haiku-5-5"
    }
  ]
}
~~~

## 2. 导入 Claude Desktop

1. 在登录界面的应用菜单选择 **Help → Troubleshooting → Enable Developer Mode**。
2. 打开 **Developer → Configure Third-Party Inference…**，在右上角配置菜单选择 **Import configuration…**，选中刚保存的 JSON 文件。
3. 检查网关地址，点击 **Test connection** 测试。通过后选择 **Apply Changes → Relaunch now**。如果窗口只读，请联系设备管理员。

重启后打开模型选择器，选一个模型发送“只回复 OK”，再到网关后台核对实际请求的模型。

## 3. 修改默认模型和上下文

- **默认模型**：把想用的模型放在 `inferenceModels` 第一位。这份列表会替代自动发现的模型。要让 `opus` 指向 Opus 5，把 `isFamilyDefault: true` 从 Opus 5.5 移到 Opus 5。
- **模型名称**：`name` 是网关识别的 ID，`labelOverride` 是菜单显示名。`anthropicFamilyTier` 指定模型系列，`behavesAs` 告诉应用一个自定义别名对应哪款 Claude 模型。
- **长上下文**：`modelPrefer1mContext` 让应用优先使用 1M。手动列出模型时，还需为网关确实支持 1M 的条目设置 `supports1m: true`。这些设置不会扩大网关本身的限制。
- **桌面首页**：`desktopHome` 设为 `standard` 时显示 Chat 和 Cowork 的统一首页。设为 `off` 会关闭这两个入口。

参考 [Claude Desktop 官方导入说明](https://claude.com/docs/third-party/claude-desktop/in-app-configuration) 和 [配置字段说明](https://claude.com/docs/third-party/claude-desktop/configuration)。
