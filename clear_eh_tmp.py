cs = open('Script/chainScript.js', encoding='utf-8').read()
old = """// 额外订阅（机场订阅）自带 hosts 映射的话，填在这里（mihomo 的 proxy-provider 不会带上原订阅的 hosts 段）。
// LinkCube 这三个已经在下面填好：机场节点域名要映射到 -cloud.dev 那个才是优化入口，否则会解析到 89.167.156.x，延迟会高。
const extraHosts = {
  'linode-bj.linkcubecloud.dev': 'linode-bj.linkcube-cloud.dev',
  'linode-gz.linkcubecloud.dev': 'linode-gz.linkcube-cloud.dev',
  'linode-sh.linkcubecloud.dev': 'linode-sh.linkcube-cloud.dev',
};
"""
new = """// 额外订阅（机场订阅）自带 hosts 映射的话，可以填在这里（mihomo 的 proxy-provider 不会带上原订阅的 hosts 段）：
//   '节点域名': '优化入口域名或 IP'
// 默认空；机场订阅做「基础订阅」时不需要这个（脚本会自动处理订阅自带的 hosts）。
const extraHosts = {};
"""
assert cs.count(old) == 1
cs = cs.replace(old, new)
open('Script/chainScript.js', 'w', encoding='utf-8').write(cs)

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
merge = """  if (extraHosts && typeof extraHosts === 'object' && Object.keys(extraHosts).length > 0) {
    for (const [k, v] of Object.entries(extraHosts)) {
      if (v === undefined || v === null || v === '') continue;
      if (newConfig['hosts'][k] === undefined) newConfig['hosts'][k] = v;
    }
  }
"""
h = "  newConfig['hosts'] = hosts;\n"
assert out.count(h) == 1
out = out.replace(h, h + merge)
open('Script/chainScriptLite.js', 'w', encoding='utf-8').write(out)

r = open('README.md', encoding='utf-8').read()
r = r.replace("；如果那个订阅的节点域名需要 hosts 映射（比如 LinkCube 的 `*.linkcubecloud.dev` → `*.linkcube-cloud.dev`），把映射写进脚本顶部 `extraHosts`（LinkCube 的三条已经预置好）", "；如果那个订阅的节点域名需要 hosts 映射，可以写进脚本顶部 `extraHosts`（默认为空）")
r = r.replace("- 只有把机场订阅填进 `extraSubscriptions`（proxy-provider）时，因 mihomo 的 provider 不带原订阅的 `hosts` 段，才需要把该机场的 `hosts` 映射写进 `extraHosts`（LinkCube 三条已预置）", "- 只有把机场订阅填进 `extraSubscriptions`（proxy-provider）时，因 mihomo 的 provider 不带原订阅的 `hosts` 段，才需要把该机场的 `hosts` 映射写进 `extraHosts`（默认空）")
open('README.md', 'w', encoding='utf-8').write(r)
print('extraHosts cleared')
