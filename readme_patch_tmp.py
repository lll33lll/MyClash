s = open('README.md', encoding='utf-8').read()
a = "https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/Script.js\n```\n"
block = """
- **链式版（独立，基于全量版）**

[chainScript.js](/Script/chainScript.js) —— 全量版 + 链式代理改造（不改原版脚本，不内置任何节点），复制下面这个链接使用👇👇👇

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/chainScript.js
```

链式版说明：

- 自动识别订阅里的**自建节点**：节点名含「自建」/ 带 CF 边缘节点没有的协议特征（`reality-opts`、VLESS `encryption`、hysteria2 等）/ `server`、`sni` 命中脚本顶部 `selfNodeServers` 列表（默认空，可自己加 IP 或域名）→ 放进「自建节点」组
- 自动生成「机场前置」`select` 组（订阅里除自建节点外的节点），并给自建节点自动挂 `dialer-proxy: 机场前置`
- 链路：本机 → 「机场前置」组里选的节点 → 自建节点 → 目标
- 没识别到自建节点时，行为与全量版一致
"""
assert s.count(a) == 1
open('README.md', 'w', encoding='utf-8').write(s.replace(a, a + block))
print('README patched')
