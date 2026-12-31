r = open('README.md', encoding='utf-8').read()
anchor = "- 没识别到自建节点时，行为与全量版一致\n"
assert r.count(anchor) == 1
add = anchor + """- **推荐用法（自动适配任意机场）**：让机场订阅做**基础订阅**，自建节点链接填进 `customizeLinks`、`autoDetectSelfNodes = false`。机场订阅自带的 `hosts` / 私有 DNS 会被脚本自动处理（节点 `server` 自动按 `hosts` 改写、`proxy-server-nameserver` 保留），换任何机场都不用改脚本。
- 只有把机场订阅填进 `extraSubscriptions`（proxy-provider）时，因 mihomo 的 provider 不带原订阅的 `hosts` 段，才需要把该机场的 `hosts` 映射写进 `extraHosts`（LinkCube 三条已预置）
"""
open('README.md', 'w', encoding='utf-8').write(r.replace(anchor, add))
print('readme ok')
