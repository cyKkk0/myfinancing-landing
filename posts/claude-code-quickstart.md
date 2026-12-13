2026-12-13
# Claude Code 使用教程：从安装到修好第一个 Bug

用一个购物车函数练习 Claude Code。你会看到为什么 0 元商品的结算价变成了 99 元，再让 Claude 找出原因、修改一行代码，最后亲手验证三种输入。

## 安装并检查版本

准备一个终端和一个可使用 Claude Code 的账号。练习用到 JavaScript，运行示例需要 [Node.js](https://nodejs.org/)，Claude Code 的原生安装命令本身无需 Node.js。

下面是 [Claude Code 官方快速入门](https://code.claude.com/docs/en/quickstart) 提供的安装方式。命令会下载并执行安装脚本，请核对域名并只运行适合你系统的那一条。

**macOS、Linux 或 WSL**

~~~bash
curl -fsSL https://claude.ai/install.sh | bash
~~~

**Windows PowerShell**

~~~powershell
irm https://claude.ai/install.ps1 | iex
~~~

安装后重新打开终端，分别检查两个工具。两行都输出版本号就可以继续。

~~~bash
claude --version
node --version
~~~

## 复现一个意外的价格

在你有写入权限的位置新建练习目录。以下命令在 PowerShell 和 Bash 中都可以逐行执行。

~~~bash
mkdir cart-demo
cd cart-demo
~~~

用编辑器在这个目录新建 **cart.js**，粘贴下面的内容并保存。文件名要以 `.js` 结尾。

~~~javascript
function checkout(price) {
  return price || 99;
}

console.log(checkout(0));
console.log(checkout(25));
console.log(checkout());
~~~

回到刚才的终端，运行程序。

~~~bash
node cart.js
~~~

你应该依次看到 **99、25、99**。第一件商品本来免费，结算时却被收了 99 元。我们的规则是只有价格缺失时才用默认价，明确传入的 0 要保留。

## 登录并请 Claude 读代码

在同一个目录启动 Claude Code。

~~~bash
claude
~~~

首次启动时按提示选择可用的登录方式，例如用支持 Claude Code 的 Claude 订阅账号或 Claude Console 账号完成授权。如果出现目录信任提示，确认路径指向自己刚建的 cart-demo。不要把登录凭据粘贴到对话里。

看到交互输入框后，直接输入下面这段中文。接下来的两段话都发给 Claude，无需在系统终端执行。

~~~text
请只阅读 cart.js，先不要修改文件。
解释为什么 checkout(0) 返回了 99，并指出哪一行导致了这个结果。
如果要求只有 null 和 undefined 使用默认价，你会怎么改？
~~~

检查它的解释是否提到了 `||`。在 JavaScript 中，0 在逻辑判断时会被当作假值，所以表达式会取右边的 99。换成空值合并运算符 `??` 就能保留 0。

## 限定修改范围并验证结果

继续在同一段对话里提出修改要求。写清要改的文件、不能动的部分和预期输出，便于你检查结果。

~~~text
只修改 cart.js 中 checkout 的返回语句，保留原来的三个打印语句。
用 node cart.js 验证输出依次是 0、25、99。
请展示修改前后的那一行和实际运行结果，不要安装依赖。
~~~

如果出现权限提示，检查文件路径和命令，再决定是否允许。打开 cart.js，确认函数里的返回语句变成了下面这样。

~~~javascript
return price ?? 99;
~~~

再打开一个终端，进入同一个 cart-demo 目录，自己运行一次 `node cart.js`。对照这三行输出检查结果。

~~~text
0
25
99
~~~

第一行说明免费商品保留了零价，第二行说明普通价格没变，第三行说明缺省价格仍然生效。还可以把 `console.log(checkout(null));` 加到末尾再运行一次，第四行应该是 99。

## 遇到问题时先检查什么

**找不到 claude 命令。** 关闭旧终端再打开，重新执行 `claude --version`。仍然失败时，按[官方安装排查指南](https://code.claude.com/docs/en/troubleshooting)检查 PATH。Windows 用户如果看到找不到 irm，请确认打开的是 PowerShell。

**找不到 cart.js。** 在终端运行 `pwd` 和 `ls`，检查当前目录和文件名。如果看到 cart.js.txt，先去掉末尾的 .txt。

**修改后第一行还是 99。** 先保存文件，确认你运行的是刚修改的那一份。再检查是否有人改了打印语句里的参数，或把默认价直接改成了 0。后一种改法会让第三个用例失败。

## 把这个方法用到自己的项目

下次可以从一条失败的测试开始。把复现命令、实际结果和期望结果发给 Claude，让它先定位问题。看过方案后再指定允许修改的文件，最后自己重跑测试并检查差异。

使用 Git 的项目可以用下面两条命令查看工作区状态和未暂存的改动。新建且未跟踪的文件要单独打开检查。

~~~bash
git status --short
git diff
~~~

想继续练习，可以阅读[官方常用工作流程](https://code.claude.com/docs/en/common-workflows)。已经使用 ClaudePool 的读者可另看[托管与客户端接入指南](/guides/claude-hosting-guide.html)。
