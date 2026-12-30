s = open('Script/chainScript.js', encoding='utf-8').read()
old = """    if (selfNames.length > 0 && otherNames.length > 0) {
      for (const p of newConfig.proxies) {
        if (selfNames.indexOf(p.name) !== -1) p['dialer-proxy'] = chainFrontGroupName;
      }
      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {
        newConfig['proxy-groups'].push({
          ...selectBaseOption,
          name: chainFrontGroupName,
          proxies: otherNames,
          icon: `${iconBaseUrl}Proxy.svg`,
        });
      }"""
new = """    if (selfNames.length > 0 && otherNames.length > 0) {
      // 自建节点各生成一份「· 前置」副本（不带 dialer-proxy）放进「前置节点」组：
      // 前置节点里也能选自建节点（拿自建链自建），且不会自己链自己
      const frontNames = [...otherNames];
      for (const p of newConfig.proxies.slice()) {
        if (selfNames.indexOf(p.name) === -1) continue;
        let frontName = `${p.name} · 前置`;
        if (newConfig.proxies.some((x) => x.name === frontName)) frontName = `${frontName} 2`;
        newConfig.proxies.push({ ...p, name: frontName });
        frontNames.push(frontName);
      }
      for (const p of newConfig.proxies) {
        if (selfNames.indexOf(p.name) !== -1) p['dialer-proxy'] = chainFrontGroupName;
      }
      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {
        newConfig['proxy-groups'].push({
          ...selectBaseOption,
          name: chainFrontGroupName,
          proxies: frontNames,
          icon: `${iconBaseUrl}Proxy.svg`,
        });
      }"""
assert s.count(old) == 1
open('Script/chainScript.js', 'w', encoding='utf-8').write(s.replace(old, new))

r = open('README.md', encoding='utf-8').read()
rold = """- 自动生成「前置节点」`select` 组（订阅里除自建节点外的节点），并给自建节点自动挂 `dialer-proxy: 前置节点`
- 链路：本机 → 「前置节点」组里选的节点 → 自建节点 → 目标"""
rnew = """- 自动生成「前置节点」`select` 组（订阅里除自建节点外的节点 + 自建节点的「· 前置」副本），并给自建节点自动挂 `dialer-proxy: 前置节点`
- 链路：本机 → 「前置节点」组里选的节点 → 自建节点 → 目标；在「前置节点」里选「xxx · 前置」就能拿自建节点当前置（自建链自建）"""
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('self-chain patch applied')
