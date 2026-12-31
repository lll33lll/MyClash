s = open('Script/chainScript.js', encoding='utf-8').read()

anchor = """const extraSubscriptions = [
  '', // ← 把机场订阅链接粘在这对引号里
];
"""
assert s.count(anchor) == 1
add = anchor + """
// 额外订阅（机场订阅）自带 hosts 映射的话，填在这里（mihomo 的 proxy-provider 不会带上原订阅的 hosts 段）。
// LinkCube 这三个已经在下面填好：机场节点域名要映射到 -cloud.dev 那个才是优化入口，否则会解析到 89.167.156.x，延迟会高。
const extraHosts = {
  'linode-bj.linkcubecloud.dev': 'linode-bj.linkcube-cloud.dev',
  'linode-gz.linkcubecloud.dev': 'linode-gz.linkcube-cloud.dev',
  'linode-sh.linkcubecloud.dev': 'linode-sh.linkcube-cloud.dev',
};
"""
s = s.replace(anchor, add)

old = "  newConfig['hosts'] = hosts;\n"
new = """  newConfig['hosts'] = hosts;
  if (extraHosts && typeof extraHosts === 'object' && Object.keys(extraHosts).length > 0) {
    for (const [k, v] of Object.entries(extraHosts)) {
      if (v === undefined || v === null || v === '') continue;
      if (newConfig['hosts'][k] === undefined) newConfig['hosts'][k] = v;
    }
  }
"""
assert s.count(old) == 1
s = s.replace(old, new)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

cs = s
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
assert out.count(old) == 1
out = out.replace(old, new)
open('Script/chainScriptLite.js', 'w', encoding='utf-8').write(out)

r = open('README.md', encoding='utf-8').read()
rold = "- 想再加一个机场订阅当前置：在脚本顶部 `extraSubscriptions` 里填订阅链接（字符串或 `{ name, url }`），生成的配置用 `proxy-providers` 拉取，节点会出现在「前置节点」组里"
rnew = rold + "；如果那个订阅的节点域名需要 hosts 映射（比如 LinkCube 的 `*.linkcubecloud.dev` → `*.linkcube-cloud.dev`），把映射写进脚本顶部 `extraHosts`（LinkCube 的三条已经预置好）"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('extraHosts patched')
