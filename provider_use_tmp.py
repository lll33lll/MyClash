s = open('Script/chainScript.js', encoding='utf-8').read()
start = s.index('  // ===== 链式代理（独立版）：识别自建节点')
end = s.index('  // 把「前置节点」「自建节点」挪到「手动选择」组下面', start)
block = s[start:end]

gate_start = block.index('    if (selfNames.length > 0 && otherNames.length > 0) {')
head = block[:gate_start]
gate = block[gate_start:]

p1 = gate.index('      // 额外订阅 → proxy-providers')
p2 = gate.index("      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {")
gate = gate[:p1] + gate[p2:]

extra = '''    // 额外订阅 → proxy-providers（不受自建节点识别影响：基础订阅里没有自建节点也能用）
    const extraProviderNames = [];
    for (const raw of extraSubscriptions || []) {
      const item = typeof raw === 'string' ? { name: `额外订阅${extraProviderNames.length + 1}`, url: raw } : raw;
      if (!item || !item.url) continue;
      const itemUrl = String(item.url).trim();
      if (!/^https?:\\/\\//i.test(itemUrl)) continue;
      const pname = String(item.name || `额外订阅${extraProviderNames.length + 1}`);
      newConfig['proxy-providers'] = newConfig['proxy-providers'] || {};
      if (newConfig['proxy-providers'][pname]) continue;
      newConfig['proxy-providers'][pname] = {
        type: 'http',
        url: itemUrl,
        proxy: 'DIRECT',
        interval: 86400,
        path: `./providers/extra-sub-${extraProviderNames.length + 1}.yaml`,
        header: { 'User-Agent': ['clash-verge/v1.0.0'] },
      };
      extraProviderNames.push(pname);
    }
    // 额外订阅的节点也放进「默认代理」「手动选择」组，可以直接选它们当出口（不链式）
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
'''

new_block = head + extra + gate
s2 = s[:start] + new_block + s[end:]
open('Script/chainScript.js', 'w', encoding='utf-8').write(s2)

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

r = open('README.md', encoding='utf-8').read()
rold = "- 想再加一个机场订阅当前置：在脚本顶部 `extraSubscriptions` 里填订阅链接（字符串或 `{ name, url }`），生成的配置用 `proxy-providers` 拉取，节点会出现在「前置节点」组里"
rnew = rold + "；同时也会出现在「默认代理」「手动选择」组里，可以直接选它们当出口（不链式）"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('patched chainScript / lite / README')
