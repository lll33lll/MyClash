s = open('Script/chainScript.js', encoding='utf-8').read()

anchor = """  const host = String(proxy.server || '') + ' ' + String(proxy.sni || proxy.servername || '');
  if (selfNodeServers.length > 0 && selfNodeServers.some((s) => s && host.includes(s))) return true;
  return false;
}
"""
assert s.count(anchor) == 1

links_code = anchor + """
// 手动粘贴节点链接（3x-ui 等客户端里直接复制出来的分享链接），一行一条
// 例：const customizeLinks = ['vless://uuid@host:443?type=ws&security=tls&...#备注'];
const customizeLinks = [];

function parseShareLinks(links) {
  const result = [];
  for (const raw of links || []) {
    const link = String(raw || '').trim();
    if (!link) continue;
    const schemeEnd = link.indexOf('://');
    if (schemeEnd === -1) continue;
    const scheme = link.slice(0, schemeEnd).toLowerCase();
    let rest = link.slice(schemeEnd + 3);
    let remark = '';
    const hashIdx = rest.indexOf('#');
    if (hashIdx !== -1) {
      remark = decodeURIComponent(rest.slice(hashIdx + 1));
      rest = rest.slice(0, hashIdx);
    }
    let query = '';
    const qIdx = rest.indexOf('?');
    if (qIdx !== -1) {
      query = rest.slice(qIdx + 1);
      rest = rest.slice(0, qIdx);
    }
    const params = {};
    for (const kv of query.split('&')) {
      if (!kv) continue;
      const eq = kv.indexOf('=');
      const k = eq === -1 ? kv : kv.slice(0, eq);
      const v = eq === -1 ? '' : kv.slice(eq + 1);
      params[decodeURIComponent(k)] = decodeURIComponent(v);
    }
    const atIdx = rest.lastIndexOf('@');
    const cred = atIdx === -1 ? '' : decodeURIComponent(rest.slice(0, atIdx));
    const hostPort = (atIdx === -1 ? rest : rest.slice(atIdx + 1)).replace(/\\/+$/, '');
    let host = hostPort;
    let port = 443;
    if (hostPort.startsWith('[')) {
      const end = hostPort.indexOf(']');
      host = hostPort.slice(1, end);
      const tail = hostPort.slice(end + 1).replace(/^:/, '');
      if (tail) port = Number(tail) || 443;
    } else {
      const colon = hostPort.lastIndexOf(':');
      if (colon !== -1) {
        host = hostPort.slice(0, colon);
        port = Number(hostPort.slice(colon + 1)) || 443;
      }
    }
    if (!host) continue;
    const name = remark || host + ':' + port;
    const alpn = params.alpn ? params.alpn.split(',').map((x) => x.trim()).filter(Boolean) : null;
    const security = String(params.security || '').toLowerCase();

    if (scheme === 'vless') {
      const p = { name, type: 'vless', server: host, port, uuid: cred, udp: true };
      if (security === 'tls' || security === 'reality') {
        p.tls = true;
        p.servername = params.sni || params.host || host;
        if (params.fp) p['client-fingerprint'] = params.fp;
        if (alpn && alpn.length) p.alpn = alpn;
      }
      if (params.flow) p.flow = params.flow;
      if (params.encryption && params.encryption !== 'none') p.encryption = params.encryption;
      if (security === 'reality') {
        p['reality-opts'] = { 'public-key': params.pbk || '', 'short-id': params.sid || '' };
      }
      const net = (params.type || 'tcp').toLowerCase();
      p.network = net;
      if (net === 'ws' || net === 'httpupgrade') {
        p['ws-opts'] = { path: params.path || '/', headers: {} };
        if (params.host) p['ws-opts'].headers.Host = params.host;
        if (net === 'httpupgrade') p['ws-opts']['v2ray-http-upgrade'] = true;
      } else if (net === 'grpc') {
        p['grpc-opts'] = { 'grpc-service-name': params.serviceName || '' };
      }
      result.push(p);
    } else if (scheme === 'hysteria2' || scheme === 'hy2') {
      const p = { name, type: 'hysteria2', server: host, port, password: cred, sni: params.sni || host };
      if (params.obfs) {
        p.obfs = params.obfs;
        if (params['obfs-password']) p['obfs-password'] = params['obfs-password'];
      }
      if (alpn && alpn.length) p.alpn = alpn;
      // 忽略 mport/ports：3x-ui 的 hy2 链接常带 mport，但走 dialer-proxy 链式时端口跳跃不通
      if (params.insecure === '1' || params.insecure === 'true') p['skip-cert-verify'] = true;
      result.push(p);
    } else if (scheme === 'trojan') {
      const p = {
        name,
        type: 'trojan',
        server: host,
        port,
        password: cred,
        udp: true,
        sni: params.sni || params.peer || host,
      };
      if (alpn && alpn.length) p.alpn = alpn;
      if (params.fp) p['client-fingerprint'] = params.fp;
      if (params.type === 'ws') {
        p.network = 'ws';
        p['ws-opts'] = { path: params.path || '/', headers: {} };
        if (params.host) p['ws-opts'].headers.Host = params.host;
      }
      if (params.allowInsecure === '1' || params.insecure === '1') p['skip-cert-verify'] = true;
      result.push(p);
    }
  }
  return result;
}
"""
s = s.replace(anchor, links_code)

old_call = "  const { customProxies, customProxyNames, customGroup } = buildCustomizeGroups(filteredProxies);"
new_call = """  const { customProxies, customProxyNames, customGroup } = buildCustomizeGroups(filteredProxies, [
    ...customizeProxies,
    ...parseShareLinks(customizeLinks),
  ]);"""
assert s.count(old_call) == 1
s = s.replace(old_call, new_call)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = "- 手动添加自建节点：在 `customizeProxies` 里填完整节点定义（原版机制，会自动算作自建节点并挂 `dialer-proxy`）；或把订阅里已有节点的名字写进脚本顶部 `selfNodeNames`；或把服务器地址/域名写进 `selfNodeServers`"
rnew = rold + """
- 也可以直接粘贴分享链接：在脚本顶部 `customizeLinks` 数组里放 3x-ui 复制出来的链接（支持 `vless://`、`hysteria2://`、`trojan://`），一条一行，自动解析成节点（算自建节点）"""
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('links patch applied')
