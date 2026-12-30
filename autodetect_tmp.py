s = open('Script/chainScript.js', encoding='utf-8').read()

old = """function isSelfHostedProxy(proxy) {
  const name = String(proxy.name || '');
  if (selfNodeNameRegex.test(name)) return true;
  if (selfNodeNames.indexOf(name) !== -1) return true;
  const type = String(proxy.type || '').toLowerCase();
  if (type === 'hysteria' || type === 'hysteria2' || type === 'tuic' || type === 'wireguard') return true;
  if (proxy['reality-opts']) return true;
  if (typeof proxy.encryption === 'string' && proxy.encryption && proxy.encryption !== 'none') return true;
  const host = String(proxy.server || '') + ' ' + String(proxy.sni || proxy.servername || '');
  if (selfNodeServers.length > 0 && selfNodeServers.some((s) => s && host.includes(s))) return true;
  return false;
}"""
new = """// 自动识别（按协议特征）：用在 edt-multi 这类订阅上没问题；用在普通机场订阅时，
// 机场自己的 reality / VLESS encryption / hysteria2 节点也会被认成自建节点，
// 这时把 autoDetectSelfNodes 改成 false，只用 selfNodeNames / selfNodeServers / customizeLinks 手动点名
const autoDetectSelfNodes = true;

function isSelfHostedProxy(proxy) {
  const name = String(proxy.name || '');
  if (selfNodeNameRegex.test(name)) return true;
  if (selfNodeNames.indexOf(name) !== -1) return true;
  const host = String(proxy.server || '') + ' ' + String(proxy.sni || proxy.servername || '');
  if (selfNodeServers.length > 0 && selfNodeServers.some((s) => s && host.includes(s))) return true;
  if (!autoDetectSelfNodes) return false;
  const type = String(proxy.type || '').toLowerCase();
  if (type === 'hysteria' || type === 'hysteria2' || type === 'tuic' || type === 'wireguard') return true;
  if (proxy['reality-opts']) return true;
  if (typeof proxy.encryption === 'string' && proxy.encryption && proxy.encryption !== 'none') return true;
  return false;
}"""
assert s.count(old) == 1
s = s.replace(old, new)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = "- 也可以直接粘贴分享链接：在脚本顶部 `customizeLinks` 数组里放 3x-ui 复制出来的链接（支持 `vless://`、`hysteria2://`、`trojan://`），一条一行，自动解析成节点（算自建节点）"
rnew = rold + "\n- 用在普通机场订阅：把自建节点链接填进 `customizeLinks`（或 `selfNodeNames` 点名），并把脚本顶部 `autoDetectSelfNodes` 改成 `false`（否则机场自带的 reality / VLESS encryption / hysteria2 节点也会被当成自建节点）"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('autodetect patch applied')
