# 刻刻 Keke

刻刻把 **Codex 剩余额度和重置倒计时**放到桌上的圆屏上，抬头就能看。它是我基于 [Dotii 桌面交互屏](https://github.com/ZeroOne000011/Dotii-Display)做的个人改造，用的是[微雪 ESP32-S3-Touch-AMOLED-1.75 开发板](https://docs.waveshare.net/ESP32-S3-Touch-AMOLED-1.75/)。

<img src="docs/media/keke-on-stand.jpg" alt="刻刻装在白色底座上，圆屏显示 Codex 剩余额度" width="240">

- **想打印外壳** → [下载 V28，照着试装](#打印和装配外壳)
- **只想读 Codex 额度** → [在电脑上运行读取工具](#读取-codex-额度)
- **想装电脑端或刷机** → [查看固件和连接说明](#固件和连接状态)
- **想先看看效果** → [看真机照片与视频](#真机照片与视频)

## 打印和装配外壳

[下载 V28 STL（用于切片）](hardware/keke-v28-deeper-usb.stl) · [下载 V28 STEP（用于修改模型）](hardware/keke-v28-deeper-usb.step)

装配时先确认裸板上的两个侧键都能按下并回弹。再把板子放进外壳，试一下两个侧键和 Type-C 插拔，都顺畅后再拧紧螺丝。V28 的螺丝柱按手头的 **M2×15** 螺丝校核过咬合深度。

如果你装的是 **Dotii 原版外壳**，原作者提醒要先把按帽推到最外侧，再装屏幕。 [原版模型与装配说明](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)

### V28 改了什么

| 装配时遇到的问题 | V28 的改法 |
| --- | --- |
| 按帽容易在装屏时折断，装好后有时按不到微动开关，或按下去卡住 | 把按帽和卡扣改成随外壳一体打印的弹片，加宽内侧接触面、修齐上沿，并给弹片留出回弹空间。 [看按钮按压演示](docs/button-motion.html) |
| 螺丝柱会从底板断开，柱子过高还会顶住表盘，让侧键和充电口错位 | 加粗柱根、加筋连到侧壁，再按实物降低柱高。 |
| Type-C 插头的外壳容易被槽口挡住 | 槽宽为 10.8 mm，朝底座方向比 V27 多开 2 mm。 |

## 读取 Codex 额度

这一步只用电脑。装好 **Python 3** 并登录 **Codex CLI**，然后在终端运行下面的命令，无需安装 Python 第三方库。

~~~sh
git clone https://github.com/klsdjft/keke-dotii.git
cd keke-dotii
python3 tools/read_usage.py
~~~

脚本输出 JSON，包含各额度窗口的剩余百分比、重置时间，以及接口返回的最近一张可用重置卡的到期时间。时间戳单位是 Unix 秒。接口未提供卡片明细时，到期时间为 `null`。如果脚本找不到 Codex CLI，可以用 `--codex /path/to/codex` 指定路径。

脚本调用 Codex App Server 的 `account/rateLimits/read`，也可以单独给自制仪表盘供数。 [Codex App Server 文档](https://developers.openai.com/codex/app-server)

## 固件和连接状态

这个仓库提供 V28 外壳、按钮演示和电脑上的额度读取工具。装 Dotii 的电脑端管理中心或刷原版固件，请从上游开始。 [Dotii 安装说明](https://github.com/ZeroOne000011/Dotii-Display#readme) · [Dotii 原版固件](https://github.com/ZeroOne000011/Dotii-Display/releases)

刻刻实验固件目前未随仓库发布。原型由电脑读取额度，再通过管理中心把数据发给圆屏。实验固件已在三块板上通过应用写入校验和重启后的 USB 握手。原型机试过 USB 额度显示和一次语音问答。拔掉 USB 后，Wi-Fi 能否持续同步还待实测。

## 真机照片与视频

### 圆屏试机

视频里能看到额度页、打印状态页和表情页。画面里的 68% 和 18.4k 是固件内置的演示数据。

https://github.com/user-attachments/assets/7bde93cc-f51b-4012-b205-107767af30aa

### 语音交互

按键开始录音，等刻刻语音回复。视频也拍到了外壳侧面。

https://github.com/user-attachments/assets/2d9dee45-8513-4aff-b4a2-a3ff5bbfeb82

<img src="docs/media/three-displays.jpg" alt="三台圆屏并排试机" width="360">
<img src="docs/media/board-and-connectors.jpg" alt="拆开外壳后的主板与接头" width="240">
<img src="docs/media/battery-fit.jpg" alt="电池与外壳试装" width="240">

## 为什么改了 28 版

一开始，我只是想给扬声器留够空间。试装时才发现，最难装的是按钮。Type-C 口略微凸出，板子装进圆壳时要先斜着放入按钮那侧，再压接口那侧。按帽和外壳贴得太紧，装屏时容易掰断按帽，或者顶到板上的微动开关。就算装进去了，按键也可能够不到开关，或按下去弹不回来。我前后修了两块屏幕。

我们试过分体按钮、加长侧翼、两半前框和旋转卡扣。每次改掉一两个问题，装回去又会碰到别的问题。到 V28 才把按钮回弹、螺丝柱高度和 Type-C 插拔逐一调过。把试装顺序和尺寸留下来，希望后来做的人少拆几次屏。

## 致谢与许可

感谢 **00001（ZeroOne000011）** 分享 Dotii 的源码、模型和装配资料，刻刻从这个项目做起。 [Dotii 源码](https://github.com/ZeroOne000011/Dotii-Display) · [MakerWorld 原模型与装配资料](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)

- **本仓库**的 MIT 许可证覆盖自写的额度读取工具、按钮演示和 V28 外壳。V28 从圆筒、底板和弹片等几何重新建模，按实物和原版的安装孔位适配。 [MIT 许可证](LICENSE)
- **Dotii 源码**公开在 GitHub。截至 2026-12-10，上游仓库根目录未找到项目级许可证。基于上游修改的固件需取得相应许可后再分发。 [上游仓库](https://github.com/ZeroOne000011/Dotii-Display)
- **Dotii 原版外壳**此前下载时标注的是 **Standard Digital File License**。请从原页面下载，并以当前页面显示的许可为准。 [MakerWorld 原模型](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)
