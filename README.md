# 刻刻 Keke

刻刻是一台用圆形 AMOLED 屏显示 Codex 额度的桌面设备。它基于 Dotii 和微雪 ESP32-S3-Touch-AMOLED-1.75 开发板，做了额度倒计时、语音交互和外壳试装。

## 先跑一下额度读取

需要 Python 3 和已登录的 Codex CLI。读取工具通过 Codex App Server 的 `account/rateLimits/read` 取数据，无需安装 Python 第三方库。

```sh
python3 tools/read_usage.py
```

可用 `--codex /path/to/codex` 指定 CLI。输出每个可用额度窗口的剩余百分比和重置时间，以及接口返回的最近一张可用重置卡到期时间。时间戳以 Unix 秒表示，接口未返回卡片明细时到期时间为 `null`。

电脑端运行 Codex 并读取额度，圆屏通过 USB 或 Wi-Fi 从管理中心接收数据。这个仓库的读取工具可以独立运行，给自制仪表盘提供 JSON。正式的电脑端与板端安装请参考 [Dotii 上游](https://github.com/ZeroOne000011/Dotii-Display#readme) 和 [官方 Codex App Server 文档](https://developers.openai.com/codex/app-server)。

## 外壳和按钮

外壳试装使用三个 M2×15 固定点，螺丝柱通过加强筋连接侧壁。侧键用壳体内的一体弹片按压板载微动开关。V28 给 USB 槽朝底座再增加了 2 mm 余量。将[按钮原理演示](docs/button-motion.html)下载到本地并在浏览器打开，可以互动查看按压和回弹。

[微雪硬件资料](https://docs.waveshare.net/ESP32-S3-Touch-AMOLED-1.75/) · [原版外壳及装配资料](https://makerworld.com.cn/zh/models/2918764-dotii-zhuo-mian-jiao-hu-ping#profileId-3421401)

## 真机进度

- 刻刻实验固件通过了三块板的应用写入校验和重启后的 USB 握手。
- USB 额度显示和一次语音问答已在原型机上试过。Wi-Fi 拔线后的持续同步仍待实测。
- MIT 许可证覆盖本仓库的额度读取工具和按钮原理演示。Dotii 原版和第三方模型请从各自上游获取。
