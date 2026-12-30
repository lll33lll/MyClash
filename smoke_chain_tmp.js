const fs = require('fs');
const src = fs.readFileSync('Script/chainScript.js', 'utf8');
const cfg = {
  proxies: [
    { name: '香港 01', type: 'ss', server: '1.2.3.4', port: 443, cipher: 'aes-128-gcm', password: 'x' },
    { name: '日本 02', type: 'ss', server: '1.2.3.5', port: 443, cipher: 'aes-128-gcm', password: 'x' },
    {
      name: '自建-US',
      type: 'vless',
      server: '9.9.9.9',
      port: 443,
      uuid: 'x',
      tls: true,
      'reality-opts': { 'public-key': 'p', 'short-id': 's' },
    },
    { name: '自建-HY2', type: 'hysteria2', server: '8.8.8.8', port: 443, password: 'p', sni: 'a.com' },
  ],
};
const out = new Function('config', src + '\nreturn main(config);')(cfg);
const g = (n) => out['proxy-groups'].find((x) => x.name === n);
const self = g('自建节点');
if (!self || self.proxies.length !== 2) throw new Error('自建节点组不对: ' + JSON.stringify(self && self.proxies));
const front = g('机场前置');
if (!front || front.proxies.length !== 2) throw new Error('机场前置组不对: ' + JSON.stringify(front && front.proxies));
for (const n of self.proxies) {
  const p = out.proxies.find((x) => x.name === n);
  if (p['dialer-proxy'] !== '机场前置') throw new Error(n + ' 缺 dialer-proxy');
}
if (!g('GLOBAL').proxies.includes('自建节点') || !g('GLOBAL').proxies.includes('机场前置')) {
  throw new Error('GLOBAL 缺组');
}
// 没有自建节点时不应新增组、不应报错
const out2 = new Function('config', src + '\nreturn main(config);')({
  proxies: [{ name: '香港 01', type: 'ss', server: '1.2.3.4', port: 443, cipher: 'aes-128-gcm', password: 'x' }],
});
if (out2['proxy-groups'].some((x) => x.name === '机场前置')) throw new Error('无自建节点时不应有 机场前置');
console.log('smoke ok: 自建节点 =', self.proxies.join(', '), '| 机场前置 =', front.proxies.join(', '));
