s = open('Script/chainScript.js', encoding='utf-8').read()

old1 = """// 手动粘贴节点链接（3x-ui 等客户端里直接复制出来的分享链接），一行一条
// 例：const customizeLinks = ['vless://uuid@host:443?type=ws&security=tls&...#备注'];
const customizeLinks = [];

// 额外订阅（比如机场订阅）：通过 proxy-providers 拉取，节点自动加入「前置节点」组当链式前置
// 例：const extraSubscriptions = ['https://example.com/sub?token=xxx'];
// 或带名字：const extraSubscriptions = [{ name: '机场', url: 'https://...' }];
const extraSubscriptions = [];"""
new1 = """// 手动粘贴节点链接（3x-ui 等客户端里直接复制出来的分享链接）
// 直接把链接粘到下面引号里面就行（引号已经加好），一条一行、用逗号隔开
const customizeLinks = [
  '', // ← 把节点链接粘在这对引号里（例如 vless://uuid@host:443?...）
];

// 额外订阅（比如机场订阅）：通过 proxy-providers 拉取，节点自动加入「前置节点」组当链式前置
// 直接把订阅链接粘到下面引号里面就行（引号已经加好）；想带名字可以用 { name: '机场', url: '...' }
const extraSubscriptions = [
  '', // ← 把机场订阅链接粘在这对引号里
];"""
assert s.count(old1) == 1
s = s.replace(old1, new1)

old2 = """        const item = typeof raw === 'string' ? { name: `额外订阅${extraProviderNames.length + 1}`, url: raw } : raw;
        if (!item || !item.url) continue;"""
new2 = """        const item = typeof raw === 'string' ? { name: `额外订阅${extraProviderNames.length + 1}`, url: raw } : raw;
        if (!item || !item.url) continue;
        const itemUrl = String(item.url).trim();
        if (!/^https?:\\/\\//i.test(itemUrl)) continue;"""
assert s.count(old2) == 1
s = s.replace(old2, new2)

old3 = """        newConfig['proxy-providers'][pname] = {
          type: 'http',
          url: String(item.url),
          interval: 86400,
          path: `./providers/${pname}.yaml`,
        };"""
new3 = """        newConfig['proxy-providers'][pname] = {
          type: 'http',
          url: itemUrl,
          interval: 86400,
          path: `./providers/${pname}.yaml`,
        };"""
assert s.count(old3) == 1
s = s.replace(old3, new3)

open('Script/chainScript.js', 'w', encoding='utf-8').write(s)
print('placeholder patch applied')
