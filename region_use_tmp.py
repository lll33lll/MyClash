s = open('Script/chainScript.js', encoding='utf-8').read()
anchor = """    // 额外订阅的节点也放进「默认代理」「手动选择」组，可以直接选它们当出口（不链式）
    if (extraProviderNames.length > 0) {
      for (const g of newConfig['proxy-groups']) {
        if (g.name !== '默认代理' && g.name !== '手动选择') continue;
        const use = Array.isArray(g.use) ? g.use : [];
        for (const n of extraProviderNames) {
          if (use.indexOf(n) === -1) use.push(n);
        }
        g.use = use;
      }
    }
"""
assert s.count(anchor) == 1
add = anchor + """    // 额外订阅的节点也按地区分进「香港/日本/美国/新加坡/台湾」地区组（mihomo 的 use + filter，只作用于 provider 节点）
    if (extraProviderNames.length > 0) {
      const regionFilterPatterns = {
        香港: '(?i)🇭🇰|香港|HKG?|hong\\\\s*kong',
        日本: '(?i)🇯🇵|日本|东京|大阪|京都|JPN?|japan',
        美国: '(?i)🇺🇸|美国|USA?|america|united\\\\s*states',
        新加坡: '(?i)🇸🇬|新加坡|狮城|SGP?|singapore',
        台湾: '(?i)🇹🇼|台湾|台北|高雄|TWN?|taiwan',
      };
      for (const g of newConfig['proxy-groups']) {
        const baseName = String(g.name).replace(/-自动选择$/, '');
        const pattern = regionFilterPatterns[baseName];
        if (!pattern) continue;
        const use = Array.isArray(g.use) ? g.use : [];
        for (const n of extraProviderNames) {
          if (use.indexOf(n) === -1) use.push(n);
        }
        g.use = use;
        if (!g.filter) g.filter = pattern;
      }
    }
"""
s = s.replace(anchor, add)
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
rold = "- 想再加一个机场订阅当前置：在脚本顶部 `extraSubscriptions` 里填订阅链接（字符串或 `{ name, url }`），生成的配置用 `proxy-providers` 拉取，节点会出现在「前置节点」组里；如果那个订阅的节点域名需要 hosts 映射，可以写进脚本顶部 `extraHosts`（默认为空）；同时也会出现在「默认代理」「手动选择」组里，可以直接选它们当出口（不链式）"
rnew = rold + "；地区组（香港/日本/美国/新加坡/台湾）也会用 `use` + `filter` 把额外订阅里对应地区的节点带进来"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('region use/filter patch applied')
