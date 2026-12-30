cs = open('Script/chainScript.js', encoding='utf-8').read()
src = open('Script/Script.js', encoding='utf-8').read()

a1 = cs.index('const customizeProxies = [];\n') + len('const customizeProxies = [];\n')
a2 = cs.index('\n// 定义全局排除节点的正则表达式', a1)
helper = cs[a1:a2]

c1 = cs.index('  const { customProxies, customProxyNames, customGroup } = buildCustomizeGroups(filteredProxies, [')
c2 = cs.index(']);', c1) + 3
call_new = cs[c1:c2]

b1 = cs.index('  // ===== 链式代理（独立版）')
b2 = cs.index('  return newConfig;', b1)
blocks = cs[b1:b2]

anchor1 = 'const customizeProxies = [];\n'
anchor2 = '  const { customProxies, customProxyNames, customGroup } = buildCustomizeGroups(filteredProxies);'
anchor3 = '  return newConfig;\n}'
assert src.count(anchor1) == 1 and src.count(anchor2) == 1 and src.count(anchor3) == 1
out = src.replace(anchor1, anchor1 + helper).replace(anchor2, call_new).replace(anchor3, blocks + '  return newConfig;\n}')
open('Script/chainScriptLite.js', 'w', encoding='utf-8').write(out)
print('wrote Script/chainScriptLite.js', len(out))

r = open('README.md', encoding='utf-8').read()
anchor = "- 没识别到自建节点时，行为与全量版一致\n"
assert r.count(anchor) == 1
block = anchor + """
- **链式精简版（独立，基于精简版）**

[chainScriptLite.js](/Script/chainScriptLite.js) —— 精简版 + 链式代理改造（功能、配置项和「链式版」完全一致，只是分流策略组更少），复制下面这个链接使用👇👇👇

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/chainScriptLite.js
```

用法跟「链式版」一样：脚本顶部有 `selfNodeNameRegex` / `selfNodeServers` / `selfNodeNames` / `autoDetectSelfNodes` / `customizeLinks` / `extraSubscriptions` 这些配置项，「自建节点」「前置节点」两个组的用法也一样（见上面链式版说明）。
"""
open('README.md', 'w', encoding='utf-8').write(r.replace(anchor, block))
print('README updated')
