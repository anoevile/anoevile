# Mod Diff

比较两个已解压的模组目录，列出新增、删除和内容有变化的文件。使用 Python 3.12+ 标准库，无需安装依赖。

## 用示例试跑

在本目录打开 PowerShell，运行 `py mod_diff.py demo/before demo/after`。

```text
+ lang/zh_CN.json
- old.ini
~ config.ini
```

示例里新增了中文翻译，删除了旧配置，另一个配置文件里的 `sound=1` 改成了 `sound=0`。两份配置大小一样，SHA-256 摘要却不同。

## 更新前检查

```powershell
py mod_diff.py "D:\Mods\原版" "D:\Mods\自用版"
py mod_diff.py "D:\Mods\原版" "D:\Mods\自用版" --json
py -m unittest -v
```

第一项是基准目录。更新前先备份自用版，再检查标有 + 和 ~ 的文件。工具只读取文件，不会自动备份或合并。忽略空目录、内部符号链接和目录联接。重命名会显示为删除与新增。Linux 或 macOS 可将 py 换成 python3。
