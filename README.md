# 👋 你好，我是 anoevile

我喜欢折腾游戏模组，也在探索怎么用 8 GB 显存跑本地大模型。最近在研究两个问题：更新模组时，哪些文件值得先备份？在笔记本上跑千问时，量化精度和上下文长度怎么选？

## 🧩 [Mod Diff](https://github.com/anoevile/anoevile/tree/main/mod-diff)

模组更新前，把原版目录和自己改过的目录比一遍，就知道哪些文件需要保留。这个 Python 小工具按文件内容比较，即使文件大小没变，也能发现修改。

```diff
+ lang/zh_CN.json
- old.ini
~ config.ini
```

[运行示例](https://github.com/anoevile/anoevile/blob/main/mod-diff/README.md) · [查看源码](https://github.com/anoevile/anoevile/blob/main/mod-diff/mod_diff.py) · [测试用例](https://github.com/anoevile/anoevile/blob/main/mod-diff/test_mod_diff.py)

## 🔬 下一项实验

在同一台 Windows 笔记本上，用同一段提示词测试不同量化版本的千问。除了每秒生成多少个 token，我还想记录首字等待时间和显存峰值，看看哪种配置更适合日常对话。
