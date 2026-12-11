# 刻刻 Keke

刻刻是一台用圆形 AMOLED 屏显示 Codex 额度的桌面设备。它基于 Dotii 和微雪 ESP32-S3-Touch-AMOLED-1.75 开发板，做了额度倒计时、语音交互和外壳试装。

## 原项目与致谢

感谢 **00001（ZeroOne000011）** 分享 Dotii 桌面交互屏的源码、模型和装配资料。刻刻是从这台圆屏做起的个人改造。这篇记录主要想把外壳和按钮的装配经验留下来，让后来做的人少踩几个坑。 [Dotii 源码](https://github.com/ZeroOne000011/Dotii-Display) · [MakerWorld 原模型及装配资料](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)

## 为什么改了 28 版

一开始我只是想给扬声器留出空间。真装上去才发现，更折腾的是按钮。Type-C 口凸出一点，圆壳装配时要先斜着塞进按钮的一侧，再压接口那边。按帽和壳体贴得太紧，很容易在这个过程里掰断或顶到板上的微动开关。装上后也碰到过两种情况，有的按键够不到触点，有的按下去就卡住，松手也弹不回来。折腾下来，我前后修了两块屏幕。

我们试过分体按钮、加长侧翼、两半前框和旋转卡扣。每版都能解决一两个问题，装回板子后又会冒出新的卡点。到 V28，才把按钮、固定和充电口的配合逐一调过。

## 改了哪些地方

- **按钮**。把分离的按帽和卡扣改成壳体上一体打印的弹片。内侧加宽接触面，两边的上沿修齐，让弹片压到板载微动开关后还有空间回弹。 [按钮按压与回弹演示](docs/button-motion.html)
- **固定**。螺丝柱曾经在拧螺丝时从底板断开。后来加粗柱根、加筋连到侧壁，再按实物降低柱高。柱子顶住表盘时，即使螺丝能拧上，按钮和 USB 口也可能错位。改版按手头的 M2×15 螺丝校核了咬合深度。
- **Type-C**。V28 的槽宽是 10.8 mm，朝底座方向比 V27 多开 2 mm，给接头和插拔留空间。

如果也遇到按键卡住，可以先在壳外确认板载按钮能正常按下和回弹，再做一次松装试配。先试两个侧键和 Type-C 插拔，最后再拧紧螺丝。原作者的装配说明也提醒，装入屏幕前要把原版按帽推到最外侧。 [原版装配资料](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)

[V28 外壳（STL，切片用）](hardware/keke-v28-deeper-usb.stl) · [V28 外壳（STEP，建模用）](hardware/keke-v28-deeper-usb.step)

## 真机照片与视频

<img src="docs/media/keke-on-stand.jpg" alt="刻刻装在白色底座上" width="240">
<img src="docs/media/three-displays.jpg" alt="三台圆屏并排试机" width="470">
<img src="docs/media/board-and-connectors.jpg" alt="拆开外壳后的主板与接头" width="340">
<img src="docs/media/battery-fit.jpg" alt="电池与外壳试装" width="340">

试机视频展示了额度页、打印状态页和表情页。画面中的 68% 和 18.4k 是固件内置的演示数据。

https://github.com/user-attachments/assets/7bde93cc-f51b-4012-b205-107767af30aa

语音交互演示展示了按键启动录音、刻刻语音回复，以及外壳的侧面。

https://github.com/user-attachments/assets/2d9dee45-8513-4aff-b4a2-a3ff5bbfeb82

## 许可与文件来源

- **Dotii 源码**公开在 GitHub。截至 2026-12-10，仓库根目录未找到项目级许可证。 [上游仓库](https://github.com/ZeroOne000011/Dotii-Display)
- **原版外壳**在此前下载时，模型页标注的是 **Standard Digital File License**。请从原页面获取模型，并以页面当前显示的许可为准。 [MakerWorld 原模型](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)
- **本仓库**的 MIT 许可证覆盖自写的额度读取工具、按钮演示和 V28 外壳。V28 从圆筒、底板和弹片等几何重新建模，按实物和原版的安装孔位适配。原版外壳和基于上游修改的固件从各自来源获取许可后再分发。 [MIT 许可证](LICENSE) · [Dotii 原版固件下载](https://github.com/ZeroOne000011/Dotii-Display/releases)

## 先跑一下额度读取

需要 Python 3 和已登录的 Codex CLI。读取工具通过 Codex App Server 的 `account/rateLimits/read` 取数据，无需安装 Python 第三方库。

```sh
python3 tools/read_usage.py
```

可用 `--codex /path/to/codex` 指定 CLI。输出每个可用额度窗口的剩余百分比和重置时间，以及接口返回的最近一张可用重置卡到期时间。时间戳以 Unix 秒表示，接口未返回卡片明细时到期时间为 `null`。

电脑端运行 Codex 并读取额度，圆屏通过 USB 或 Wi-Fi 从管理中心接收数据。这个仓库的读取工具可以独立运行，给自制仪表盘提供 JSON。正式的电脑端与板端安装请参考 [Dotii 上游](https://github.com/ZeroOne000011/Dotii-Display#readme) 和 [官方 Codex App Server 文档](https://developers.openai.com/codex/app-server)。

硬件规格和主板接口见[微雪硬件文档](https://docs.waveshare.net/ESP32-S3-Touch-AMOLED-1.75/)。

## 真机进度

- 刻刻实验固件通过了三块板的应用写入校验和重启后的 USB 握手。
- USB 额度显示和一次语音问答已在原型机上试过。Wi-Fi 拔线后的持续同步仍待实测。
