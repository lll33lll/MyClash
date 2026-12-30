s = open('Script/chainScript.js', encoding='utf-8').read()

old_cfg = """const selfNodeNameRegex = /自建/;
const selfNodeServers = [];
const chainFrontGroupName = '前置节点';

function isSelfHostedProxy(proxy) {
  const name = String(proxy.name || '');
  if (selfNodeNameRegex.test(name)) return true;"""
new_cfg = """const selfNodeNameRegex = /自建/;
const selfNodeServers = [];
// 手动点名：把订阅里的节点名（标准化后）写进这个数组，也当成自建节点
const selfNodeNames = [];
const chainFrontGroupName = '前置节点';

function isSelfHostedProxy(proxy) {
  const name = String(proxy.name || '');
  if (selfNodeNameRegex.test(name)) return true;
  if (selfNodeNames.indexOf(name) !== -1) return true;"""
assert s.count(old_cfg) == 1
s = s.replace(old_cfg, new_cfg)

old_loop = """    for (const p of newConfig.proxies) {
      if (!isChainable(p)) continue;
      (isSelfHostedProxy(p) ? selfNames : otherNames).push(p.name);
    }"""
new_loop = """    for (const p of newConfig.proxies) {
      if (!isChainable(p)) continue;
      // customizeProxies 里手动添加的节点一律算自建节点
      const isSelf = isSelfHostedProxy(p) || customProxyNames.indexOf(p.name) !== -1;
      (isSelf ? selfNames : otherNames).push(p.name);
    }"""
assert s.count(old_loop) == 1
s = s.replace(old_loop, new_loop)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = "- 没识别到自建节点时，行为与全量版一致"
rnew = """- 手动添加自建节点：在 `customizeProxies` 里填完整节点定义（原版机制，会自动算作自建节点并挂 `dialer-proxy`）；或把订阅里已有节点的名字写进脚本顶部 `selfNodeNames`；或把服务器地址/域名写进 `selfNodeServers`
- 没识别到自建节点时，行为与全量版一致"""
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('manual-self patch applied')
