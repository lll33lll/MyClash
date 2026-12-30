s = open('Script/chainScript.js', encoding='utf-8').read()

old = """      const chainedNames = [];
      for (const p of newConfig.proxies.slice()) {
        if (selfNames.indexOf(p.name) === -1) continue;
        let chainedName = `${p.name} · 链式`;
        if (newConfig.proxies.some((x) => x.name === chainedName)) chainedName = `${chainedName} 2`;
        newConfig.proxies.push({ ...p, name: chainedName, 'dialer-proxy': chainFrontGroupName });
        chainedNames.push(chainedName);
      }"""
new = """      const chainedNames = [];
      const chainedPairs = [];
      for (const p of newConfig.proxies.slice()) {
        if (selfNames.indexOf(p.name) === -1) continue;
        let chainedName = `${p.name} · 链式`;
        if (newConfig.proxies.some((x) => x.name === chainedName)) chainedName = `${chainedName} 2`;
        newConfig.proxies.push({ ...p, name: chainedName, 'dialer-proxy': chainFrontGroupName });
        chainedNames.push(chainedName);
        chainedPairs.push({ orig: p.name, chained: chainedName });
      }"""
assert s.count(old) == 1
s = s.replace(old, new)

old2 = """      selfGroup.proxies = [...chainedNames];
"""
new2 = """      selfGroup.proxies = [...chainedNames];
      // 地区组（香港/日本/…/其他节点）里也放链式副本，原版和链式都可选
      for (const pair of chainedPairs) {
        const regionNames = getMatchedRegions(pair.orig).map((r) => r.name);
        for (const g of newConfig['proxy-groups']) {
          if (!g.proxies || g.name === '自建节点' || g.name === chainFrontGroupName) continue;
          const inRegion = regionNames.indexOf(g.name) !== -1;
          const inOther = g.name === '其他节点' && g.proxies.indexOf(pair.orig) !== -1;
          if ((inRegion || inOther) && g.proxies.indexOf(pair.chained) === -1) g.proxies.push(pair.chained);
        }
      }
"""
assert s.count(old2) == 1
s = s.replace(old2, new2)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = "- 链路：本机 → 「前置节点」组里选的节点 → 「自建节点」组里选的「xxx · 链式」→ 目标"
rnew = rold + "\n- 地区组（香港/日本/美国…）里也会带上对应的「xxx · 链式」副本，原版（不链式）和链式都能选"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('region-chain patch applied')
