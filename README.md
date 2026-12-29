# workbuddy-auto-checkin

这是 WorkBuddy 自动签到和活跃地图打卡。用 GitHub Actions 领取「Buddy 加油站」每天 100 积分，电脑不用开着。活跃地图上的「轻轻路过」表示今天已经点亮。当天活跃分不超过 2 时，同一轮会再补一次有回复的短对话。

本仓库采用 [MIT 许可证](LICENSE)。你可以复制这份代码、修改它，并自己运行。

第一次使用，从下面的操作手册第 1 步做起，做到第 8 步核验完就可以停。后面的技术说明是给想看原理的人准备的，做任务时可以不看。

这不是官方工具。接口来自桌面端的公开行为，可能变更。请遵守 WorkBuddy 服务条款，风险自负。

## 新用户操作手册

请用电脑上的浏览器操作。手机上不好复制登录文件，也不好对页面。

签到跑在**你自己的仓库**里，用的是**你自己的登录态**。原仓库的 Actions 只读取仓库主人的 Secrets。请在你自己的页面上点「运行」，地址栏里要能看到你的 GitHub 用户名。

做完时，这三件事要同时成立：

1. 你的仓库里，这一次运行左边是绿色对勾。
2. 日志最后一行有 `"result":"CLAIMED"` 或 `"result":"ALREADY"`。活跃地图以「轻轻路过」为准：页面或日志里出现这四个字，就表示今天已经点亮。日志里的「活跃地图今天已点亮」也表示已经点亮。
3. 完全退出并重新打开 WorkBuddy。「Buddy 加油站」里今天的圆点是实心的。`CLAIMED` 表示这次新领到，连续天数加 1，本期累计加 100。`ALREADY` 表示今天早就领过，数字保持原样，这也算完成。

右上角还会过期的总额不能用来判断这次有没有领到。

### 第 1 步：准备一个 GitHub 账号

1. 打开 [github.com](https://github.com)。
2. 还没有账号时，点 **Sign up**（注册），用邮箱完成注册，并打开邮箱里的验证信。
3. 注册或登录后，页面右上角能看到你的头像。

做完时你应该看到：右上角是你的头像，点开能看到你的用户名。

### 第 2 步：点 Star[doge]，再 Fork 一份到你的账号

1. 打开 [suows/workbuddy-auto-checkin](https://github.com/suows/workbuddy-auto-checkin)。
2. 页面右上角点 **Star**（星标）。按钮上的数字会加 1。Star 让更多人能找到这个项目。
3. 点旁边的 **Fork**（复刻）。
4. 在 **Create a new fork** 页面确认 **Owner** 是你的用户名。仓库名保持 `workbuddy-auto-checkin`。这个名字已被占用时，改成 `workbuddy-auto-checkin-2` 也可以。
5. 点绿色的 **Create fork**（创建复刻），等到页面自己跳走。

做完时你应该看到：

- 地址栏是 `https://github.com/你的用户名/仓库名`。
- 仓库名下面有一行 **forked from suows/workbuddy-auto-checkin**。

地址栏如果仍是 `github.com/suows/workbuddy-auto-checkin`，你还在原仓库。回到这一步重新 Fork。后面的按钮都点你自己的这份。

Fork 出来的页面别人也能打开。登录态放在 Secrets 里，别人看不到 Secret 的值。Actions 日志别人能看到，所以按本手册操作时不要新建 `WORKBUDDY_SHOW_BALANCE`。

### 第 3 步：打开你这份仓库里的自动任务

新建的 Fork 默认不跑定时任务。

1. 在你的仓库顶部点 **Actions**。
2. 如果页面中间有按钮 **I understand my workflows, go ahead and enable them**（我了解我的工作流程，现在启用它们），点它。
3. 左侧点 **WorkBuddy Daily Checkin**。
4. 如果页面上有 **Enable workflow**（启用工作流程），点它。
5. 点顶部 **Settings**（设置）。看不到 Settings，说明还停在原仓库，回到第 2 步。
6. 左侧点 **Actions**，再点 **General**。
7. 看 **Actions permissions**。选中 **Allow all actions and reusable workflows**（允许所有操作和可重用工作流程）。已经选中就不要改。改过的话，滚到页面最下方点 **Save**。
8. 这一步只做确认：左侧最上方的 **General** 里，**Default branch**（默认分支）是 `main`。不要改这个页面上的其他选项。

做完时你应该看到：再打开 **Actions → WorkBuddy Daily Checkin**，右侧有一个 **Run workflow**（运行工作流程）按钮。

### 第 4 步：在电脑上找出登录文件

先打开 WorkBuddy 桌面端并登录，版本用 5.3.8 或更新。登录成功后完全退出一次，让它把登录文件写到磁盘上。网页版登录不会写出这个文件。

然后按你的系统打开文件夹：

**Windows**

1. 按 `Windows + E` 打开文件资源管理器。
2. 点窗口顶部的地址栏，删掉里面的字。
3. 粘贴下面这一行，按回车：

```text
%LOCALAPPDATA%\CodeBuddyExtension\Data\Public\auth
```

**macOS**

1. 打开「访达」。
2. 屏幕最上方菜单点 **前往 → 前往文件夹**。
3. 粘贴下面这一行，按回车：

```text
~/Library/Application Support/CodeBuddyExtension/Data/Public/auth
```

**Linux**

打开文件管理器，进入：

```text
~/.config/CodeBuddyExtension/Data/Public/auth
```

文件夹里找到 `workbuddy-desktop.info`。Windows 用记事本打开，macOS 用文本编辑打开。找不到这个文件时，先确认桌面端已经登录，然后完全退出再找一次。

打开后，能直接复制的登录文件是一大段以 `{` 开头、以 `}` 结尾的文字，里面有 `accessToken`，并且没有 `$wbEncrypted`。看到这样，就去做第 5 步，把整份文件贴进 Secret。

如果里面是 `$wbEncrypted`，或者找不到 `accessToken`，这份文件贴进 GitHub 也不能用。不用反复重装桌面端。先用下面的浏览器登录换一行 refreshToken。短信还能收到时，也可以用再后面的短信办法。

### 登录文件不能用时：用浏览器登录换一行 refreshToken

这条路不发短信。短信提示「验证码请求频繁」、`12155`，或 PowerShell 报 `429 Too Many Requests` 时，用这一节，不要继续重发短信。

做完时你应该看到：终端最后打出一行以 `eyJ` 开头、中间正好两个英文句点 `.` 的文字。然后把它更新到 Secret，再手动跑一次签到。

#### 1. 打开 PowerShell

1. 在你自己的 Windows 电脑上，点开始菜单。
2. 搜索 **PowerShell**，打开 **Windows PowerShell**。
3. 窗口标题里有 `Windows PowerShell`，光标停在 `PS C:\Users\你的用户名>` 后面。

#### 2. 粘贴完整命令

把下面这一整段复制下来，在 PowerShell 窗口里右键粘贴，按回车。不要拆成几行分别执行。

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$headers = @{
  "Accept" = "application/json"
  "Content-Type" = "application/json"
  "X-Domain" = "www.codebuddy.cn"
  "X-No-Authorization" = "true"
  "X-No-User-Id" = "true"
  "X-No-Enterprise-Id" = "true"
  "X-No-Department-Info" = "true"
}

function Read-WorkBuddyError($err) {
  $resp = $err.Exception.Response
  if ($null -eq $resp) { return $err.Exception.Message }
  try {
    $reader = New-Object System.IO.StreamReader($resp.GetResponseStream())
    $text = $reader.ReadToEnd()
    if ($text) { return $text }
  } catch {}
  return $err.Exception.Message
}

try {
  $stateResp = Invoke-RestMethod -Method Post -Uri "https://www.codebuddy.cn/v2/plugin/auth/state?platform=workbuddy" -Headers $headers -Body "{}"
} catch {
  throw (Read-WorkBuddyError $_)
}
if ($stateResp.code -ne 0 -and $stateResp.code -ne 200) { throw ([string]$stateResp.msg) }
$state = [string]$stateResp.data.state
$authUrl = [string]$stateResp.data.authUrl
if (-not $state -or -not $authUrl) { throw "没有拿到登录链接" }

Write-Host "请在打开的页面登录。优先用微信扫码，先不要再点获取短信验证码。"
Write-Host $authUrl
Start-Process $authUrl

$refresh = ""
for ($i = 0; $i -lt 150; $i++) {
  Start-Sleep -Seconds 2
  try {
    $tok = Invoke-RestMethod -Method Get -Uri ("https://www.codebuddy.cn/v2/plugin/auth/token?state=" + $state) -Headers $headers
  } catch {
    continue
  }
  if ($tok.code -eq 11217) { continue }
  $candidate = [string]$tok.data.refreshToken
  if ($candidate -and $candidate.StartsWith("eyJ") -and (($candidate.ToCharArray() | Where-Object { $_ -eq '.' }).Count -eq 2)) {
    $refresh = $candidate
    break
  }
  if ($tok.code -ne 0 -and $tok.code -ne 200 -and $tok.msg) { throw ([string]$tok.msg) }
}
if (-not $refresh) { throw "5 分钟内没有完成登录。请重新粘贴这一整段，并在 5 分钟内完成页面登录。" }

Write-Host "登录成功。下面这一整行就是 refreshToken。"
Write-Host "把它整行贴进 GitHub Secret WORKBUDDY_ACCESS_TOKEN。不要发到聊天、Issue 或仓库。"
Write-Host $refresh
```

命令开始后，PowerShell 会打印一行登录链接，并尝试打开浏览器。窗口先不要关。它会每隔 2 秒查看一次，最多等 5 分钟。

#### 3. 在浏览器里登录

1. 如果浏览器没有自动打开，复制 PowerShell 里打印出来的那一行 `https://` 链接，贴到浏览器地址栏，按回车。
2. 页面提示「登录链接不完整」时，回到 PowerShell，按 `Ctrl + C` 停掉，再从第 2 步重新粘贴整段命令。
3. 用微信扫码，或用这个页面上已经能用的登录方式，登录你平时用的那个 WorkBuddy 账号。
4. 先不要在这个页面再点获取短信验证码。
5. 页面显示登录成功后，回到 PowerShell 窗口等待。

#### 4. 核对终端打出的那一行

登录成功后，PowerShell 最后会单独打出一行很长的文字。核对这三件事：

1. 以 `eyJ` 开头。
2. 中间正好有两个英文句点 `.`，也就是整行被分成三段。
3. 这一行前后没有引号，也没有空格。

用鼠标选中这一整行，按 `Ctrl + C` 复制。不要复制上面的中文说明。不要把这一行发到聊天、Issue 或仓库。

如果 5 分钟后出现「5 分钟内没有完成登录」，说明页面登录没有在等待时间内完成。重新从第 2 步粘贴整段命令，并在打开的新页面上登录。旧链接不能再用。

#### 5. 更新 Secret 并手动跑一次

1. 打开浏览器，进入**你自己的**仓库，地址栏里要有你的 GitHub 用户名。
2. 点 **Settings → Secrets and variables → Actions**。
3. 找到 `WORKBUDDY_ACCESS_TOKEN`，点右侧铅笔图标。还没有这一行时，点 **New repository secret**，Name 填 `WORKBUDDY_ACCESS_TOKEN`。
4. Secret 一格只粘贴刚才那一整行。不要另加引号，不要只粘贴最后几个字。
5. 点 **Update secret** 或 **Add secret**。
6. 打开 **Actions → WorkBuddy Daily Checkin → Run workflow**。
7. Branch 选 `main`，再点一次绿色的 **Run workflow**。
8. 等这次运行结束。成功时左边是绿色对勾，日志最后一行的 `result` 是 `CLAIMED` 或 `ALREADY`。

这次运行成功后，按下面的第 7 步看日志，再按第 8 步在 WorkBuddy 里核验。

#### 没有 Windows，或已经下载了本仓库

macOS 或 Linux 上，先安装 Python 3，再在仓库目录运行：

```bash
python3 scripts/login_browser.py
```

仓库是公开的，也可以只下载这一个脚本再运行：

```bash
curl -fsSL -o login_browser.py https://raw.githubusercontent.com/suows/workbuddy-auto-checkin/main/scripts/login_browser.py
python3 login_browser.py
```

它会打印登录页地址，并尝试打开浏览器。登录完成后，终端只打印 refreshToken。脚本不写文件，也不发短信。拿到那一行之后，仍按上面第 4 步和第 5 步更新 Secret。

### 短信还能收到时：用验证码换一行 refreshToken

在你自己的 Windows 电脑上打开 PowerShell。开始菜单里搜 **PowerShell**，打开后把下面这一整段粘贴进去，按回车。

它会先问手机号。短信到了之后再问验证码。最后只打出一行 refreshToken。这一行以 `eyJ` 开头，中间正好有两个英文句点 `.`。

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$phone = Read-Host "手机号"
if ($phone -notmatch '^\d{11}$') { throw "手机号应为 11 位数字" }
$bases = @(
  "https://www.codebuddy.cn",
  "https://www.workbuddy.cn",
  "https://copilot.tencent.com"
)
function Invoke-WorkBuddy($url, $json) {
  try {
    return Invoke-RestMethod -Method Post -Uri $url -ContentType "application/json" -Body $json
  } catch {
    $resp = $_.Exception.Response
    if ($null -eq $resp) { throw }
    $reader = New-Object System.IO.StreamReader($resp.GetResponseStream())
    $text = $reader.ReadToEnd()
    if (-not $text) { throw }
    return $text | ConvertFrom-Json
  }
}
$base = $null
foreach ($item in $bases) {
  $sent = Invoke-WorkBuddy "$item/v2/plugin/login/send-sms" ('{"phone":"' + $phone + '"}')
  if ($sent.code -eq 0 -or $sent.code -eq 200) { $base = $item; break }
}
if (-not $base) { throw "验证码没有发出去" }
Write-Host "验证码已发送。"
$code = Read-Host "验证码"
$loginBody = '{"login_method":"phone","phone":"' + $phone + '","sms_code":"' + $code + '"}'
$refresh = ""
foreach ($item in @($base) + @($bases | Where-Object { $_ -ne $base })) {
  $resp = Invoke-WorkBuddy "$item/v2/plugin/login/token" $loginBody
  $token = [string]$resp.data.refreshToken
  if ($token.StartsWith("eyJ") -and (($token.ToCharArray() | Where-Object { $_ -eq '.' }).Count -eq 2)) {
    $refresh = $token
    break
  }
}
if (-not $refresh) { throw "没有换到带两个点的 refreshToken" }
Write-Host "把下一行整行贴进 GitHub Secret WORKBUDDY_ACCESS_TOKEN。不要发到聊天、Issue 或仓库。"
Write-Host $refresh
```

这段会先打开 TLS 1.2，再向官网发短信，并用验证码换成这一行 token。手机号只在你这台电脑上输入，不要把验证码或这行 token 发到聊天、Issue 或仓库。

换到之后：

1. 打开你的仓库 **Settings → Secrets and variables → Actions**。
2. 更新 `WORKBUDDY_ACCESS_TOKEN`。只贴终端里最后那一整行。它应以 `eyJ` 开头，中间正好两个点。已经有这个 Secret 时，点右侧铅笔图标，替换旧内容再保存。
3. 打开 **Actions → WorkBuddy Daily Checkin → Run workflow**，分支选 `main`。
4. 成功时，日志最后一行的 `result` 是 `CLAIMED` 或 `ALREADY`，这次运行左边是绿色对勾。

如果 PowerShell 里出现「基础连接已经关闭」，改贴下面这一段。它是同一台电脑上能到达短信接口的另一条命令。

```powershell
$phone = Read-Host "手机号"
curl.exe -sS -X POST "https://www.codebuddy.cn/v2/plugin/login/send-sms" -H "Content-Type: application/json" -d "{\"phone\":\"$phone\"}"
$code = Read-Host "验证码"
curl.exe -sS -X POST "https://www.codebuddy.cn/v2/plugin/login/token" -H "Content-Type: application/json" -d "{\"login_method\":\"phone\",\"phone\":\"$phone\",\"sms_code\":\"$code\"}"
```

从打出来的 JSON 里只复制 `refreshToken` 的值，同样更新到 `WORKBUDDY_ACCESS_TOKEN`。复制时不要带两侧的引号。然后按上面的第 3 步手动跑一次。

如果发送验证码时出现 `12155`、`429`，或提示请求频繁，停下来，改用上面的浏览器登录。不要马上重试短信。

做完时你应该看到：Secret 里保存的是一行以 `eyJ` 开头、中间正好两个点的文字。接着从第 6 步看运行结果。

### 第 5 步：把登录态放进 Secret

登录文件能直接打开时，整份未加密文件就可以当作登录态，不必自己剪出 token。文件里可能有邮箱或手机号，只贴进你自己仓库的 Secret，不要贴到聊天、Issue 或本页。浏览器登录或短信换到的那一行，也贴进下面同一个名字，只贴那一行。

1. 在记事本里按 `Ctrl + A`（macOS 用 `Command + A`）全选，再复制。
2. 回到浏览器里**你的仓库**。
3. 点 **Settings → Secrets and variables → Actions**。
4. 点 **New repository secret**（新建仓库机密）。
5. **Name** 一格原样填入：

```text
WORKBUDDY_ACCESS_TOKEN
```

字母大小写要一致，前后不要空格。

6. **Secret** 一格粘贴刚才复制的整段文字。不要另加引号，也不要只粘贴最后几个字。
7. 点 **Add secret**（添加机密）。

做完时你应该看到：Secrets 列表里有一行 `WORKBUDDY_ACCESS_TOKEN`。列表只显示名字，不显示内容。这是正常的。贴错了就点这一行右侧的铅笔图标，重新粘贴再保存。

个人账号做到这里即可。企业账号如果第 7 步日志里写登录失败或没有权限，再新建一个 Secret，名字用 `WORKBUDDY_ENTERPRISE_ID`，值填企业 ID。

### 第 6 步：手动跑第一次

1. 在你的仓库点 **Actions**。
2. 左侧点 **WorkBuddy Daily Checkin**。
3. 右侧点 **Run workflow**。
4. **Branch** 选 `main`。下拉里如果没有 `main`，选带绿色默认标记的那一支。
5. 再点一次绿色的 **Run workflow**。
6. 几秒后，列表最上面出现一条黄色圆点的新记录。点进这条记录。

黄色圆点表示正在跑。多数时候一两分钟结束，最长大约 8 分钟。等它变成绿色对勾或红色叉。

### 第 7 步：在日志里核验

1. 点进这一次运行。
2. 点中间的任务名 **checkin**。
3. 点开 **Claim daily credits**。
4. 滚动到这段日志的最后一行。最后一行是一整行 JSON，以 `{"result":` 开头。

对照最后一行：

| 你看到的 | 说明 |
|----------|------|
| 运行左边是绿色对勾，且最后一行是 `"result":"CLAIMED"` | 这次新领到 100 积分 |
| 运行左边是绿色对勾，且最后一行是 `"result":"ALREADY"` | 今天已经领过，脚本没有重复领 |
| 同一行有「轻轻路过」或「活跃地图今天已点亮」 | 今天的活跃地图已经点亮 |
| 同一行有「今日活跃分」，数字大于 2 | 今天的活跃分已经高于「轻轻路过」，活跃地图也已经点亮 |
| 红色叉，最后一行是 `"result":"ERROR"` | 还没完成。看同一行 `"report"` 里的中文，对照下一节处理 |
| 红色叉，但最后一行已经是 `"result":"CLAIMED"` 或 `"result":"ALREADY"`，并且写着「轻轻路过」 | 签到已完成，活跃地图也已经点亮。同一行若还有「真实账户积分未增长」，再按下一节处理余额 |

绿色对勾表示签到和活跃地图这两项都过了。`CLAIMED` 和 `ALREADY` 都是签到成功，区别只在今天是不是这次新领的。红色叉时，先不要去加油站里反复领取，按「某一步失败时」处理。

### 第 8 步：在 WorkBuddy 里再核验一次

1. 完全退出 WorkBuddy。只点窗口右上角的关闭不够，请从任务栏或托盘图标里退出。
2. 重新打开 WorkBuddy。
3. 进入 **Buddy 加油站**。
4. 看今天：圆点是实心的。日志如果是 `CLAIMED`，连续天数比运行前多 1，本期累计比运行前多 100。日志如果是 `ALREADY`，这两项保持你运行前的数字。
5. 打开活跃地图，看今天这一格。写着「轻轻路过」，就表示今天已经点亮。

右上角那一个还会过期的总额，过期扣减也会让它变化，不能用它判断这次签到。

三件事都符合开头的完成标准后，这次就做完了。电脑可以关掉。后面每天会自动跑，不用再打开 WorkBuddy。

### 做完之后会怎样

你的 Fork 每天自动跑三次，北京时间 00:36、12:23、20:41。GitHub 可能推迟或丢掉其中一次，后面的次数会补上。今天已经领过时，再跑会得到 `ALREADY`，不会多领 100 积分。

登录大约过一段时间会失效。失效时这次运行是红色的，日志里有登录态失效或 HTTP 401。登录文件里还能复制 `accessToken` 时，重新打开桌面端并登录，再按第 4 步和第 5 步更新同一个 `WORKBUDDY_ACCESS_TOKEN`。文件里仍然没有可复制的 token 时，用上面的浏览器登录换一行新的 refreshToken，贴进同一个 Secret。短信还能收到时，也可以用短信办法。然后按第 6 步再跑一次。

原仓库有更新时：打开你的 Fork，点 **Sync fork**（同步复刻），再点 **Update branch**（更新分支）。Secret 还在，不用重填。

别人也能打开的仓库如果连续 60 天没有新的提交或设置变更，GitHub 会关掉定时任务。手动运行有时仍可用，定时不再触发。回到 **Actions → WorkBuddy Daily Checkin**，重新点 **Enable workflow**。

### 某一步失败时

先看运行是不是红色。是红色就打开 **Claim daily credits** 最后一行的 `"report"`。

| 日志里的意思 | 回到哪一步 |
|--------------|------------|
| 缺少 `WORKBUDDY_ACCESS_TOKEN`，或登录态不是可用的 | 第 5 步。名字要完全一致。登录文件能打开就贴整份；不能打开就贴浏览器登录或短信换到的那一行 |
| 看到 `$wbEncrypted`，或提示加密信封 | 用「登录文件不能用时」的浏览器登录，换一行带两个点的 refreshToken。短信被限流时不要重发 |
| 登录态失效、HTTP 401、HTTP 403 | 登录文件里还有 `accessToken` 就重做第 4 步和第 5 步。没有就用浏览器登录换新的一行，再重跑 |
| 网络错误，或接口暂时不可用 | 等 10 分钟，再做一次第 6 步 |
| 积分没增加 100，或真实账户积分未增长 | 先看第 8 步加油站。圆点没变实心就再跑一次；仍失败就等下一次自动运行 |
| 「活跃地图仍是轻轻路过」或只出现「轻轻路过」 | 今天的活跃地图已经点亮。到第 8 步看页面，今天这一格应显示「轻轻路过」 |
| 页面上找不到 **Run workflow** | 第 3 步。先启用 Actions，再启用这个工作流 |

要让失败时收到邮件：打开 [GitHub 通知设置](https://github.com/settings/notifications)，把 Actions 的邮件打开，可以只接收失败。

## 技术说明

Python 3.12，只用标准库，没有第三方依赖，也没有前端。定时任务在 GitHub Actions 上跑。登录态只放在仓库 Secrets 里。

```text
GitHub Actions（北京时间 00:36 / 12:23 / 20:41）
        │
        ▼
scripts/checkin.py
        ├─ 登录态    Secrets 里的 accessToken；401 时用 refreshToken 再换一次
        ├─ 加油站    查询今日是否已领 → 未领则领取 100 积分（重复跑不会多领）
        ├─ 余额      读取真实资源包，核对这次有没有新额度
        └─ 活跃地图  页面上的「轻轻路过」表示今天已经点亮。
                     当天分数不超过 2 时：
                     先上报 1 条桌面对话事件；仍不超过 2 分，
                     再发一句短对话并等到模型回复
```

| 部分 | 位置 |
|------|------|
| 签到脚本 | `scripts/checkin.py` |
| 浏览器登录 | `scripts/login_browser.py`（本机运行，不发短信，不写文件） |
| 测试 | `python3 scripts/test_checkin.py`（不访问网络） |
| 定时 | `.github/workflows/daily-checkin.yml` |
| 接口域名 | `https://www.codebuddy.cn`，备选 `https://copilot.tencent.com` |

三条定时都躲开整点。GitHub 可能推迟或丢掉其中一槽，后面的槽会补上。定时任务只在默认分支上运行。

### 每天实际做了什么

1. **领取 100 积分。** 今天领过就跳过。新领的必须正好增加 100；已经领过时，今日积分是 100，并且本期累计等于连续天数 × 100。
2. **核对真实余额。** 看资源包里有没有新额度。过期扣掉的剩余不记成负增长。领取那一次会比较领取前和领取后。比较用的数字写在运行器上的本地账本里，不提交到 Git。
3. **活跃地图。** 页面上的「轻轻路过」表示今天已经点亮。分数不超过 2 时，先上报 1 条桌面对话事件；分数仍不超过 2，再发送「你好，请只用一句话回答我。」并等待回复，输出上限 64 个 token。超过 2 分就不再发。不自动抽奖。

### 日志里会看到什么

Actions 上默认不打印账户总额、对比基准和历史签到日期。日志里仍有：

- 这次是领到还是已经领过
- 连续天数和本期累计（等于天数 × 100）
- 真实余额的增长额、失效额
- 今日活跃分，以及有没有补上对话

### 退出码

| 退出码 | 含义 | 怎么处理 |
|--------|------|----------|
| 0 | 成功，或今天已经领过，并且活跃地图已点亮 | 不用处理 |
| 1 | 没配登录态 | 检查 Secrets |
| 2 | 登录态失效 | 登录文件里还有 `accessToken` 就写回 Secret。没有就用浏览器登录换一行 refreshToken，再手动跑一次 |
| 3 | 网络或接口暂时不可用 | 等下一槽，或稍后手动跑 |
| 4 | 积分没增加 100，或余额没增长 | 打开日志看增长额。日志里的「轻轻路过」表示活跃地图已经点亮 |

accessToken 过期后，如果 Secret 里有 refreshToken 或整份未加密登录 JSON，脚本会先换一张新 accessToken 再重试。新 token 只在这一次运行里使用，不会写回仓库。登录文件里已经没有可复制的 token 时，用手册里的浏览器登录换一行新的 refreshToken，更新到 `WORKBUDDY_ACCESS_TOKEN`。短信被限流时不要重发验证码。

### 保管好登录态

仓库文件里没有 token、uid 或手机号。登录态放在你自己仓库的 GitHub Secrets 里，Secret 的值不会写进仓库文件。

请留意：

- 不要提交 `workbuddy-desktop.info`、`.env` 或 token 文件。`.gitignore` 已排除。
- 不要在 Issue、PR、README 里粘贴 token。
- 余额账本 `docs/wallet-daily.json` 不入库。
- 别人也能看到仓库时，不要把 `WORKBUDDY_SHOW_BALANCE` 设为 `1`。增长额仍会出现在日志里。
- 如果另一份仓库里已经跑过签到，旧的 Actions 日志和 Git 历史里可能有余额数字，早期日志还可能有 token 片段。复制代码时只带上现在这棵文件树。
