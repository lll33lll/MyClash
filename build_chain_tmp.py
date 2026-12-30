import sys

src = open('Script/mihomoScript.js', encoding='utf-8').read()

helper = '''
// ===== 链式代理（独立版）：自建节点识别配置 =====
// 识别规则：名字命中「自建」/ 协议带 CF 边缘节点没有的特征（reality、VLESS encryption、hysteria2 等）/
//           server 或 sni 命中下面 selfNodeServers 列表（默认空，可加自己的服务器地址或域名）
const selfNodeNameRegex = /自建/;
const selfNodeServers = [];
const chainFrontGroupName = '机场前置';

function isSelfHostedProxy(proxy) {
  const name = String(proxy.name || '');
  if (selfNodeNameRegex.test(name)) return true;
  const type = String(proxy.type || '').toLowerCase();
  if (type === 'hysteria' || type === 'hysteria2' || type === 'tuic' || type === 'wireguard') return true;
  if (proxy['reality-opts']) return true;
  if (typeof proxy.encryption === 'string' && proxy.encryption && proxy.encryption !== 'none') return true;
  const host = String(proxy.server || '') + ' ' + String(proxy.sni || proxy.servername || '');
  if (selfNodeServers.length > 0 && selfNodeServers.some((s) => s && host.includes(s))) return true;
  return false;
}
'''

marker = 'const customizeProxies = [];\n'
assert src.count(marker) == 1
src = src.replace(marker, marker + helper)

chain_block = '''  // ===== 链式代理（独立版）：识别自建节点 → 「机场前置」组 → dialer-proxy =====
  {
    const isChainable = (p) => ['direct', 'reject', 'reject-drop', 'pass'].indexOf(String(p.type || '').toLowerCase()) === -1;
    const selfNames = [];
    const otherNames = [];
    for (const p of newConfig.proxies) {
      if (!isChainable(p)) continue;
      (isSelfHostedProxy(p) ? selfNames : otherNames).push(p.name);
    }
    if (selfNames.length > 0 && otherNames.length > 0) {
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
      }
      let selfGroup = newConfig['proxy-groups'].find((g) => g.name === '自建节点');
      if (!selfGroup) {
        selfGroup = { ...selectBaseOption, name: '自建节点', proxies: [], icon: `${iconBaseUrl}Server.svg` };
        newConfig['proxy-groups'].push(selfGroup);
      }
      for (const n of selfNames) {
        if (selfGroup.proxies.indexOf(n) === -1) selfGroup.proxies.push(n);
      }
      for (const g of newConfig['proxy-groups']) {
        if (g.name === 'GLOBAL' || g.name === '默认代理') {
          for (const n of ['自建节点', chainFrontGroupName]) {
            if (g.proxies && g.proxies.indexOf(n) === -1) g.proxies.push(n);
          }
        }
      }
    }
  }

  return newConfig;
}'''

marker2 = '  return newConfig;\n}'
assert src.count(marker2) == 1
src = src.replace(marker2, chain_block)

open('Script/chainScript.js', 'w', encoding='utf-8').write(src)
print('wrote Script/chainScript.js', len(src))
