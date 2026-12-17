# 天竺图志 · 印度历史交互地图

沿时间轴探索公元前 500 年至 2010 年的印度次大陆。全图收录 26 个时间节点、55 个政权或历史地区、147 条分期记录。

**[在线打开天竺图志](https://bantmetor.github.io/india-history-atlas/)**　手机和电脑均可直接使用。

**离线使用**　[下载天竺图志.html](https://raw.githubusercontent.com/BantMetor/india-history-atlas/main/天竺图志.html)，保存后用浏览器打开。也可以通过 GitHub 的 Code → Download ZIP 下载并解压整个项目。阅读地图和正文无需联网，打开百科链接需要网络。

![1500 年的印度次大陆与德里苏丹国条目](desktop.png)

- 拖动时间轴或自动播放，点击彩色区域，切换当期事件与政权通史。
- 用左上角列表选择小块领地，或搜索人物、地名、政权和事件。
- 在正文下方跳转到同一地区的其他时期，也可以比较同时代的其他政权。

## 如何理解边界

时间轴按节点等距排列，时间跨度不等。彩色可表示政权、势力范围或多个地方政权组成的历史区域。浅灰表示未收录。部分年代共用邻近时期的简化轮廓，例如 1871 至 1945 年沿用同一殖民统治轮廓。具体处理见应用内的“读图说明”。地图仅供历史入门，无法用于判断精确疆界或现代主权。

## 构建与验证

仓库已包含生成的地图数据和单文件成品。修改正文 history.txt 或界面 template.html 后，在仓库根目录运行以下命令即可重新打包，无需安装第三方库。打包会同步更新离线版和 docs/index.html。将更新后的文件推送至 main 分支后，GitHub Pages 会从 docs 目录发布。

~~~sh
python pack.py
~~~

如需重新制作地图，可使用 Python 3、Shapely 2.2 和 curl.exe。在 Windows 下依次执行以下命令。上游数据可能更新，重新生成的轮廓可能存在差异。

~~~sh
python -m pip install shapely==2.2.0
mkdir data
python fetch.py
python build.py
python pack.py
~~~

界面测试使用 Microsoft Edge 和 Python Playwright。check.py 遍历区域及年代并更新两张预览图，interaction.py 检查桌面和模拟触屏操作。

~~~sh
python -m pip install playwright
python check.py
python interaction.py
~~~

## 资料来源

- 底图取自 André Ourednik 与贡献者维护的 [Historical Basemaps](https://github.com/aourednik/historical-basemaps)，经过裁剪、简化、合并及局部手绘。
- 中文史料参考维基百科贡献者撰写的各条目整理，具体链接见应用内的延伸阅读。整理文字依 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 共享。年代与疆域存在争议时，建议沿原条目注释核查相关研究。
