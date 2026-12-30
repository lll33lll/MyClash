s = open('Script/chainScript.js', encoding='utf-8').read()
old = """      // 自建节点各生成一份「· 前置」副本（不带 dialer-proxy）放进「前置节点」组：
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
      }
      let selfGroup = newConfig['proxy-groups'].find((g) => g.name === '自建节点');
      if (!selfGroup) {
        selfGroup = { ...selectBaseOption, name: '自建节点', proxies: [], icon: `${iconBaseUrl}Server.svg` };
        newConfig['proxy-groups'].push(selfGroup);
      }
      for (const n of selfNames) {
        if (selfGroup.proxies.indexOf(n) === -1) selfGroup.proxies.push(n);
      }
"""
new = """      // 自建节点各生成一份「· 链式」副本（带 dialer-proxy: 前置节点）放进「自建节点」组；
      // 原版自建节点（在手动选择/地区组里）不带 dialer-proxy，选中就是直连，不链式
      const chainedNames = [];
      for (const p of newConfig.proxies.slice()) {
        if (selfNames.indexOf(p.name) === -1) continue;
        let chainedName = `${p.name} · 链式`;
        if (newConfig.proxies.some((x) => x.name === chainedName)) chainedName = `${chainedName} 2`;
        newConfig.proxies.push({ ...p, name: chainedName, 'dialer-proxy': chainFrontGroupName });
        chainedNames.push(chainedName);
      }
      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {
        newConfig['proxy-groups'].push({
          ...selectBaseOption,
          name: chainFrontGroupName,
          proxies: [...otherNames, ...selfNames],
          icon: `${iconBaseUrl}Proxy.svg`,
        });
      }
      let selfGroup = newConfig['proxy-groups'].find((g) => g.name === '自建节点');
      if (!selfGroup) {
        selfGroup = { ...selectBaseOption, name: '自建节点', proxies: [], icon: `${iconBaseUrl}Server.svg` };
        newConfig['proxy-groups'].push(selfGroup);
      }
      selfGroup.proxies = [...chainedNames];
"""
assert s.count(old) == 1
s = s.replace(old, new)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = """- 自动识别订阅里的**自建节点**：节点名含「自建」/ 带 CF 边缘节点没有的协议特征（`reality-opts`、VLESS `encryption`、hysteria2 等）/ `server`、`sni` 命中脚本顶部 `selfNodeServers` 列表（默认空，可自己加 IP 或域名）→ 放进「自建节点」组
- 自动生成「前置节点」`select` 组（订阅里除自建节点外的节点 + 自建节点的「· 前置」副本），并给自建节点自动挂 `dialer-proxy: 前置节点`
- 链路：本机 → 「前置节点」组里选的节点 → 自建节点 → 目标；在「前置节点」里选「xxx · 前置」就能拿自建节点当前置（自建链自建）"""
rnew = """- 自动识别订阅里的**自建节点**：节点名含「自建」/ 带 CF 边缘节点没有的协议特征（`reality-opts`、VLESS `encryption`、hysteria2 等）/ `server`、`sni` 命中脚本顶部 `selfNodeServers` 列表（默认空，可自己加 IP 或域名）
- 给每条自建节点生成一份「xxx · 链式」副本（带 `dialer-proxy: 前置节点`）放进「自建节点」组；原节点（手动选择 / 地区组里的）不带 `dialer-proxy`，选中就是直连，不链式
- 自动生成「前置节点」`select` 组（订阅里除自建节点外的节点 + 自建节点原版），在「前置节点」里选谁，链式时第一跳就走谁；选订阅里那条自建节点原版就能自建链自建
- 链路：本机 → 「前置节点」组里选的节点 → 「自建节点」组里选的「xxx · 链式」→ 目标"""
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('unchain-manual patch applied')
