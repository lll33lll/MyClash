'use strict';
const fs = require('node:fs');
const read = (file) => fs.readFileSync(file, 'utf8');
const write = (file, text) => fs.writeFileSync(file, text);
const repo = process.env.GITHUB_REPOSITORY || 'lll33lll/MyClash';
if (repo === 'AIsouler/MyClash') process.exit(0);
function swap(src, from, to) {
  if (src.split(from).length !== 2) throw Error('请检查上游结构：' + from);
  return src.replace(from, () => to);
}
const local = (s) =>
  s.replace(
    /https:\/\/raw\.githubusercontent\.com\/AIsouler\/MyClash\/main\/(Script|Config)\//g,
    `https://raw.githubusercontent.com/${repo}/main/$1/`,
  );
for (const file of [
  'README.md',
  ...fs
    .readdirSync('Docs')
    .filter((n) => n.endsWith('.md'))
    .map((n) => 'Docs/' + n),
]) {
  let text = read(file);
  if (file === 'README.md' && !text.includes('#### mihomo 独立链式版')) {
    const marker = '#### FlClash (concord) 脚本';
    text = swap(text, marker, read('.github/chain.md') + '\n' + marker);
  }
  if (file === 'README.md' && !text.includes('普通版默认开启自动选择')) {
    const heading = '#### mihomo 脚本';
    text = swap(
      text,
      heading,
      heading +
        '\n\n普通版默认开启自动选择、节点自动选择组和链式代理，关闭广告拦截。可在 customizeLinks 预留的单引号中粘贴节点分享链接。未添加自定义节点时仍为单跳；填入自定义节点后，使用「链式中转」和「链式落地」。',
    );
  }
  write(file, local(text));
}

// 普通 mihomo 开启自动选择和链式代理，未填落地节点时不强制链式。
const noExitGuard = 'if (!customProxyConfigs.length) ruleOptionsEnable.链式代理 = false;';
// 普通版复用独立版的分享链接解析器，不复制任何节点或额外订阅设置。
// 普通版只调整策略组展示顺序，保留组内选项和默认路由。
const ordinaryOrder = `  if (chainGroup && customNodeGroup) {
    const manual = proxyGroups.findIndex((g) => g.name === '手动选择');
    const anchor = manual >= 0 ? manual : proxyGroups.findIndex((g) => g.name === '默认代理');
    proxyGroups.splice(proxyGroups.indexOf(chainGroup), 1);
    proxyGroups.splice(proxyGroups.indexOf(customNodeGroup), 1);
    proxyGroups.splice(anchor + 1, 0, chainGroup, customNodeGroup);
  }
`;
function ordinary(src, suffix) {
  const validate = '  validateUniqueNames(proxies, proxyGroups);';
  src = swap(src, validate, ordinaryOrder + validate);
  const marker = 'const customProxyConfigs = [];';
  const chain = read(`Script/chainScript${suffix}.js`);
  const parser = chain.match(/^function parseShareLinks\(links\) \{[\s\S]*?^\}/m)?.[0];
  if (!parser) throw Error('缺少分享链接解析器');
  const links = `// BEGIN ordinary-links
// 把节点分享链接粘在单引号内，每行一条，不用的留空。不是订阅地址。
const customizeLinks = [
  '', // 第 1 条（vless://、hysteria2:// 或 trojan://）
  '', // 第 2 条
  '', // 第 3 条
  '', // 第 4 条
];
customProxyConfigs.push(...parseShareLinks(customizeLinks));

${parser}
// END ordinary-links`;
  return swap(src, marker, [marker, links, noExitGuard].join('\n'))
    .replace(/^  (链式代理): false/gm, '  $1: true')
    .replace('；启用“链式代理”时必填', '；填入后默认使用链式代理');
}

for (const suffix of ['', 'Lite']) {
  for (const kernel of ['mihomo', 'concord']) {
    const file = `Script/${kernel}Script${suffix}.js`;
    let src = local(read(file)).replace(/^  (智能选择|生成节点智能选择组|负载均衡|AdBlock): true/gm, '  $1: false');
    src = src.replace(
      'const selectBaseOption = {\n  ...groupBaseOption,',
      "const selectBaseOption = {\n  'empty-fallback': 'REJECT',",
    );
    // 上游新增的 nameserver-policy 通配 system，在手机上系统 DNS 不可用会 5 秒超时，移除后恢复同步前行为。
    src = src.replace(/^\s*'\*': 'system',\n/m, '');
    // 上游把走代理的 DNS 从 DoH 换成了 UDP 的 1.1.1.1（代理 UDP 不通会 5 秒超时），改回同步前的 DoH。
    src = src.replace(
      "const foreignDns = ['1.1.1.1#默认代理', 'https://dns.google/dns-query#默认代理'];",
      "const foreignDns = ['https://cloudflare-dns.com/dns-query#默认代理', 'https://dns.google/dns-query#默认代理'];",
    );
    if (!src.includes("'cloudflare-dns.com'")) {
      src = src.replace(
        "    'dns.google': ['8.8.8.8', '8.8.4.4'],",
        "    'cloudflare-dns.com': ['1.1.1.1', '1.0.0.1'],\n    'dns.google': ['8.8.8.8', '8.8.4.4'],",
      );
    }
    if (kernel !== 'mihomo') {
      write(file, src);
      continue;
    }
    // 国内镜像与 TUN 拥塞算法沿用同步前设置（jsdelivr 在国内不稳，bbr3 为新参数）。
    src = src
      .replace(
        /^const iconBaseUrl = 'https:\/\/fastly\.jsdelivr\.net\/gh\//m,
        "const iconBaseUrl = 'https://cdn.jsdmirror.com/gh/",
      )
      .replace(
        /^const ruleSetBaseUrl = 'https:\/\/fastly\.jsdelivr\.net\/gh\//m,
        "const ruleSetBaseUrl = 'https://cdn.jsdmirror.com/gh/",
      )
      .replace(/^\s*'congestion-controller': 'bbr3',\n/m, '');
    // mihomo 全量版沿用 1d5526a 的 Emby 双规则源、域名与进程匹配。
    if (!suffix) {
      const blocks = src.match(/^    name: 'Emby',\n[\s\S]*?^  \},/gm);
      if (blocks?.length !== 1) throw Error('请检查上游 Emby 分组结构');
      src = swap(src, blocks[0], read('.github/emby-legacy.txt').trimEnd());
    }
    // 先还原共同模板，再分别生成普通版和独立版。
    src = src
      .replace(/\/\/ BEGIN ordinary-links[\s\S]*?\/\/ END ordinary-links\n/, '')
      .replace(ordinaryOrder, '')
      .replace(noExitGuard + '\n', '')
      .replace(/^  链式代理: true/m, '  链式代理: false')
      .replace('；填入后默认使用链式代理', '；启用“链式代理”时必填');
    src = src.replace(/^  (自动选择|生成节点自动选择组): false/gm, '  $1: true');
    const normal = ordinary(src, suffix);
    write(file, normal);
    if (suffix) write('Script/Script.js', normal);
    if (process.argv.includes('--ordinary-only')) continue;
    const target = `Script/chainScript${suffix}.js`;
    const old = read(target);
    const start = old.indexOf('// ===== 链式代理（独立版）：自建节点识别配置');
    const end = old.indexOf('// 定义全局排除节点', start);
    if (start < 0 || end < 0 || !old.slice(start, end).includes('function parseShareLinks')) throw Error(target);
    const settings = old.slice(start, end).split('// 上游兼容常量')[0].trim();
    // 独立版仅生成链式副本，禁用上游替换原版节点的链式路径。
    src = src
      .replace(file, target)
      .replaceAll("'自建节点'", "'落地'")
      .replaceAll('“自建节点”', '“落地”')
      .replaceAll('customProxyConfigs', 'customizeProxies')
      .replace(/^  链式代理: false,.*\n/m, '')
      .replaceAll('ruleOptionsEnable.链式代理', 'false')
      .replace('；启用“链式代理”时必填', '');
    const point = 'const customizeProxies = [];';
    src = swap(src, point, point + '\n\n' + settings + '\n');
    src = src.replace(
      '链式代理启用时，自定义节点的 dialer-proxy 引用目标',
      '上游兼容常量，独立版实际使用 chainFrontGroupName',
    );
    src = swap(
      src,
      'buildCustomGroup(filteredProxies);',
      'buildCustomGroup(filteredProxies, [...customizeProxies, ...parseShareLinks(customizeLinks)]);',
    );
    src = swap(src, '  validateUniqueNames(proxies, proxyGroups);', '');
    src = swap(
      src,
      '  return newConfig;',
      '  applyChain(newConfig, filteredProxies, customProxyNames);\n  validateUniqueNames(proxies, proxyGroups);\n  return newConfig;',
    );
    write(target, src.trimEnd() + '\n\n' + read('.github/chain.js'));
  }
}

// 仅在验证自动/智能分组的场景显式开启对应开关，保留原断言。
const test = 'Test/suites/integration.js';
let cases = read(test);
for (const [title, options] of [
  ['极简国内外分流模式仅保留基础策略组', "[script.meta.smart ? '智能选择' : '自动选择']: true"],
  ['极简国内外分流模式生成隐藏的智能选择组', '智能选择: true'],
  ['生成节点自动选择组=true', '生成节点自动选择组: true'],
  ['生成节点智能选择组=true', '生成节点智能选择组: true'],
  ['地区组不生成自动选择组，Smart', '生成节点智能选择组: true'],
  ['隐藏节点手动选择组=true → 地区组与嵌套', '生成节点智能选择组: true'],
  ['正常模式生成隐藏的智能选择基础组', '智能选择: true'],
]) {
  const at = cases.indexOf(`h.test('${title}`);
  if (at < 0) continue;
  const next = cases.indexOf('h.test(', at + 1);
  const block = cases.slice(at, next < 0 ? undefined : next);
  if (block.includes('withOptions(api, { ' + options)) continue;
  cases = cases.replace(block, () =>
    block.replace(/const out = (api.main\(fx\.\w+\(\)\));/, `const out = withOptions(api, { ${options} }, () => $1);`),
  );
}
// 以下用例专门验证关闭链式时的行为，显式指定开关。
for (const title of ['配置自定义节点 → 自建节点组', '未启用链式代理：自定义节点保持']) {
  const at = cases.indexOf(`h.test('${title}`);
  if (at < 0) continue;
  const block = cases.slice(at, cases.indexOf('h.test(', at + 1));
  cases = cases.replace(block, () =>
    block.replace(
      /const out = (customApi.main\(.*\));/,
      'const out = withOptions(customApi, { 链式代理: false }, () => $1);',
    ),
  );
}
// 旧版 Emby 的外部 URL 与 Bettbox 内置路径不同，逐一核对两者。
const urlCheck = "        provider.url.endsWith(`/${bundlePath.slice('geo/'.length)}`),";
if (!cases.includes('const externalEmby =')) {
  const at = cases.indexOf(urlCheck);
  const before = cases.lastIndexOf('      h.assert(', at);
  if (at < 0 || before < 0) throw Error('请检查上游规则源测试结构');
  const checks = `      const externalEmby = {
        emby: 'https://cdn.jsdmirror.com/gh/666OS/rules@release/mihomo/domain/Emby.mrs',
        emos: 'https://cdn.jsdmirror.com/gh/binaryu/emos-proxy-rule@main/rules/emos-mihomo.mrs',
      }[name];
      if (externalEmby) {
        h.assertEqual(provider.url, externalEmby, name + ' 外部规则地址');
        h.assertEqual(bundlePath, 'geo/geosite/category-emby.mrs', name + ' 内置 Emby 映射');
        h.assertEqual(provider.path, './ruleset/' + name + '.mrs', name + ' 独立缓存路径');
      } else {`;
  const end = cases.indexOf('      );', at);
  if (end < 0) throw Error('规则源断言不完整');
  const original = cases.slice(before, end + 8).replace(/^/gm, '  ');
  cases = cases.slice(0, before) + checks + '\n' + original + '\n      }' + cases.slice(end + 8);
}
cases = cases.replace("['*', 'rule-set:private', 'rule-set:cn']", "['rule-set:private', 'rule-set:cn']");
cases = cases.replace(
  '[`1.1.1.1#${groupName}`, `https://dns.google/dns-query#${groupName}`]',
  '[`https://cloudflare-dns.com/dns-query#${groupName}`, `https://dns.google/dns-query#${groupName}`]',
);
write(test, cases);
