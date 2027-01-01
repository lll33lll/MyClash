const fs = require('node:fs');
const p = '.github/localize.js';
let code = fs.readFileSync(p, 'utf8');
const anchor = "    if (kernel !== 'mihomo') {";
if (code.split(anchor).length !== 2) throw Error('锚点不唯一');
const patch = `    // 上游把走代理的 DNS 从 DoH 换成了 UDP 的 1.1.1.1（代理 UDP 不通会 5 秒超时），改回同步前的 DoH。
    src = src
      .replace(
        "const foreignDns = ['1.1.1.1#默认代理', 'https://dns.google/dns-query#默认代理'];",
        "const foreignDns = ['https://cloudflare-dns.com/dns-query#默认代理', 'https://dns.google/dns-query#默认代理'];",
      )
      .replace(
        "    'dns.google': ['8.8.8.8', '8.8.4.4'],",
        "    'cloudflare-dns.com': ['1.1.1.1', '1.0.0.1'],\\n    'dns.google': ['8.8.8.8', '8.8.4.4'],",
      );
`;
code = code.replace(anchor, () => patch + anchor);
const tw = 'write(test, cases);';
if (code.split(tw).length !== 2) throw Error('测试锚点不唯一');
code = code.replace(tw, () => `cases = cases.replace("[\`1.1.1.1#\${groupName}\`, \`https://dns.google/dns-query#\${groupName}\`]", "[\`https://cloudflare-dns.com/dns-query#\${groupName}\`, \`https://dns.google/dns-query#\${groupName}\`]");\n` + tw);
fs.writeFileSync(p, code);
