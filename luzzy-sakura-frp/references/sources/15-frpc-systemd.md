# systemd 配置 frpc 服务

> 来源：<https://doc.natfrp.com/frpc/service/systemd.html>
> 文档：frpc systemd 服务配置
> 抓取日期：2026-11-25（Asia/Shanghai）
> 来源类型：natfrp 官方文档
> 快照说明：以下为官方页面正文的本地 Markdown 快照；导航、页脚、脚本及样式已移除，正文链接与图片地址已转为绝对地址。

#

提示

SakuraFrp 核心服务已原生支持在 Linux 上运行，推荐您 [使用启动器](https://doc.natfrp.com/launcher/usage.html#linux) 而非直接运行 frpc

提示

查看此教程前请确保您已阅读 [frpc 基本使用指南](https://doc.natfrp.com/frpc/usage.html#linux) 中的 **Linux 安装** 部分

###

systemd 是 Linux 系统的一种初始化系统实现，它管理的各种服务叫做 **Unit** ，每个服务对应一个 **Unit 配置文件**

在本教程中，frpc 会被注册为一个服务，我们让 **systemd** 来自动管理 frpc，借此实现开机自启和后台运行

systemd 的服务有两种状态:

  * `运行中`/`已停止`/`错误`
  * `启用`/`禁用`

如果 **启用** 了服务，开机的时候服务就会自启，反之就不会

###

systemd 的 **Unit 配置文件** 通常位于这些目录中:

  * /lib/systemd/system （供软件包使用）
  * /etc/systemd/system （供管理员使用）

本教程将选用第二个目录来放置 frpc 的 **Unit 配置文件** ，并且 frpc 启用后报错退出时每分钟会自动重启一次

执行下面的命令以准备一个工作目录，您应该不会看到任何提示

    mkdir -p /usr/local/etc/natfrp

执行下面的命令开始编辑配置文件，您应该会看到图中的提示

    vi /etc/systemd/system/frpc@.service

![](https://doc.natfrp.com/assets/systemd-0-By0rrLWt.png)

按一下 `i` 键，左下角应该会出现 `-- INSERT --` 或者 `-- 插入 --` 字样

![](https://doc.natfrp.com/assets/systemd-1-Ckcj-mv7.png)

然后复制并粘贴下面提供的服务文件内容，请注意 **不要** 多复制或少复制任何东西

提示

如果您希望提高安全性，降低被入侵造成的危险，请反注释下面的 `DynamicUser` 配置项。 启用此功能将导致自动 HTTPS 等功能需要写入文件时出现不完全与教程相同的行为，请在确认您有相关能力的情况下启用。

    [Unit]
    Description=SakuraFrp Service
    After=network.target

    [Service]
    Type=idle
    #DynamicUser=yes
    Restart=on-failure
    RestartSec=60s
    ExecStart=/usr/local/bin/frpc -f %i
    WorkingDirectory=/usr/local/etc/natfrp

    [Install]
    WantedBy=multi-user.target

粘贴完成后按一下 `ESC`，左下角的 `-- INSERT --` 会消失，此时输入 `:wq` 并按回车退出

![](https://doc.natfrp.com/assets/systemd-2-CAAdCZMZ.png)

执行下面的命令重载 systemd，这样服务就配置完成了

    systemctl daemon-reload

提示

请记住后续操作中用到的 `Unit 名称` 是 `frpc@<启动参数>`，例如 `frpc@wdnmdtoken666666:12345`

下面本教程将介绍一些 systemd 的基本操作

###

启动/停止隧道非常简单，使用下面的命令即可，`start` 是启动，`stop` 是停止

    systemctl <start|stop> <Unit名称>

提示

如果您想开启多条不同隧道，只要更换 `Unit 名称` 中的启动参数并多次执行对应的指令即可

举个例子，开启访问密钥为 `wdnmdtoken666666` 的用户所拥有的 ID 为 `12345` 的隧道:

    systemctl start frpc@wdnmdtoken666666:12345

###

您可以通过下面的命令查看服务状态

    systemctl status <Unit名称>

举个例子，要查看上面开启的隧道状态可以使用

    systemctl status frpc@wdnmdtoken666666:12345

注意

**绝对不要** 开启重复的隧道，这会造成出现各种不可预计的 Bug
执行多次 `systemctl start` 是 **安全** 的
配置好 systemd 后，**不要** 再用 `frpc -f <启动参数>` 的形式开启隧道

如果您忘记了之前开启过哪些隧道，使用下面的命令可以列出当前运行中的隧道

    systemctl list-units "frpc@*"

下图中的信息表示我们开启了访问密钥为 `wdnmdtoken666666` 的用户所拥有的两条 ID 分别为 `12345` 和 `67890` 的隧道

![](https://doc.natfrp.com/assets/systemd-3-nBoWCRt3.png)

###

您可以通过下面的命令查看隧道日志：

    journalctl -u <Unit名称>

举个例子，要查看上面开启的隧道状态可以使用

    journalctl -u frpc@wdnmdtoken666666:12345

如果当前窗口无法显示所有日志，可以用 `↑`、`↓` 方向键滚动，输入大写的 `G` 跳转动到日志底部，输入 `q` 退出日志查看。更多使用方法请参阅 `man journalctl`。

###

装好服务后，实现开机自启非常简单，回顾一下前置知识

  * 我们只要 `启用` 服务就可以实现开机自启
  * 如果不想开机自启了，`禁用` 服务即可

使用下面的命令启用/禁用服务，`enable` 是启用，`disable` 是禁用，操作完成后再用 `status` 检查一下状态

    systemctl <enable|disable> <Unit名称>
    systemctl status <Unit名称>

如果一切正常，您会看到我图中的两个红色标注的内容

提示

没看到第一个创建符号链接的提示也是正常的，只要下面的状态显示为 `enabled` 就行

![](https://doc.natfrp.com/assets/systemd-4-C2b9UkPx.png)

如果您忘记了之前设置过的自启隧道，可以使用下面的命令列出

和上面是类似的，只是多了个 `--all` 确保停止了的服务也能被列出

    systemctl list-units --all "frpc@*"
