// 独立版：原节点保持一跳；只有副本使用前置节点。此函数由 localize.js 嵌入两个脚本。
function applyChain(config, filtered, customNames) {
  const groups = config['proxy-groups'];
  const find = (name) => groups.find((g) => g.name === name);
  for (const [host, target] of Object.entries(extraHosts || {})) {
    if (target && config.hosts[host] === undefined) config.hosts[host] = target;
  }

  const use = [];
  for (const raw of extraSubscriptions || []) {
    const item = typeof raw === 'string' ? { url: raw } : raw;
    const url = String(item?.url || '').trim();
    if (!/^https?:\/\//i.test(url)) continue;
    const index = use.length + 1;
    const name = String(item.name || `额外订阅${index}`);
    const providers = (config['proxy-providers'] = config['proxy-providers'] || {});
    if (name in providers) continue;
    providers[name] = {
      type: 'http',
      url,
      proxy: 'DIRECT',
      interval: 86400,
      path: `./providers/extra-sub-${index}.yaml`,
      header: { 'User-Agent': ['clash-verge/v1.0.0'] },
    };
    use.push(name);
  }

  const regions = new Map(nodeGroupConfigs.filter((g) => g.type === 'region').map((g) => [g.name, g.regex]));
  if (use.length) {
    for (const g of groups) {
      const region = regions.get(g.name.replace(/-自动选择$/, ''));
      if (!region && g.name !== '默认代理' && g.name !== '手动选择') continue;
      g.use = [...new Set([...(g.use || []), ...use])];
      // 将上游缩写边界转换为兼容不支持前后查找的正则引擎的形式。
      if (region)
        g.filter =
          '(?i)' +
          region.source.split('(?<![A-Za-z])').join('(^|[^A-Za-z])').split('(?![A-Za-z])').join('($|[^A-Za-z])');
    }
  }

  // 对改写 hosts 前后的地址均可点名。已有上游链路的节点不加入前置池，避免嵌套或循环。
  const marked = new Set([...customNames, ...filtered.filter(isSelfHostedProxy).map((p) => p.name)]);
  const self = [],
    others = [];
  for (const p of config.proxies) {
    if (p['dialer-proxy'] || ['direct', 'reject', 'reject-drop', 'pass'].includes(String(p.type).toLowerCase()))
      continue;
    if (marked.has(p.name) || isSelfHostedProxy(p)) self.push(p);
    else others.push(p.name);
  }
  if (!self.length || (!others.length && self.length < 2 && !use.length)) return;
  const used = new Set([...config.proxies, ...groups].map((p) => p.name));
  const copies = [];
  for (const p of self) {
    const base = `${p.name} · 链式`;
    let name = base,
      i = 2;
    while (used.has(name)) name = `${base} ${i++}`;
    used.add(name);
    config.proxies.push({ ...p, name, 'dialer-proxy': chainFrontGroupName });
    copies.push(name);
    for (const g of groups) {
      if ((regions.has(g.name) || g.name === '其他节点') && g.proxies.includes(p.name)) g.proxies.push(name);
    }
  }
  const front = {
    ...selectBaseOption,
    name: chainFrontGroupName,
    icon: `${iconBaseUrl}Bypass.svg`,
    proxies: [...others, ...self.map((p) => p.name)],
    ...(use.length ? { use } : {}),
  };
  const exit = find('落地节点') || { ...selectBaseOption, name: '落地节点', icon: `${iconBaseUrl}Server.svg` };
  exit.proxies = copies;
  if (groups.includes(exit)) groups.splice(groups.indexOf(exit), 1);
  const anchor = find('手动选择') || find('默认代理');
  groups.splice(groups.indexOf(anchor) + 1, 0, front, exit);
  for (const g of [find('GLOBAL'), find('默认代理')]) {
    for (const n of [exit.name, front.name]) if (g && !g.proxies.includes(n)) g.proxies.push(n);
  }
}
