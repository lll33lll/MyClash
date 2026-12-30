s = open('Script/chainScript.js', encoding='utf-8').read()

a = "const customizeLinks = [];\n"
assert s.count(a) == 1
s = s.replace(a, a + """
// 额外订阅（比如机场订阅）：通过 proxy-providers 拉取，节点自动加入「前置节点」组当链式前置
// 例：const extraSubscriptions = ['https://example.com/sub?token=xxx'];
// 或带名字：const extraSubscriptions = [{ name: '机场', url: 'https://...' }];
const extraSubscriptions = [];
""")

b = """      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {
        newConfig['proxy-groups'].push({
          ...selectBaseOption,
          name: chainFrontGroupName,
          proxies: [...otherNames, ...selfNames],
          icon: `${iconBaseUrl}Proxy.svg`,
        });
      }"""
c = """      // 额外订阅 → proxy-providers，节点作为「前置节点」组的候选
      const extraProviderNames = [];
      for (const raw of extraSubscriptions || []) {
        const item = typeof raw === 'string' ? { name: `额外订阅${extraProviderNames.length + 1}`, url: raw } : raw;
        if (!item || !item.url) continue;
        const pname = String(item.name || `额外订阅${extraProviderNames.length + 1}`);
        newConfig['proxy-providers'] = newConfig['proxy-providers'] || {};
        if (newConfig['proxy-providers'][pname]) continue;
        newConfig['proxy-providers'][pname] = {
          type: 'http',
          url: String(item.url),
          interval: 86400,
          path: `./providers/${pname}.yaml`,
        };
        extraProviderNames.push(pname);
      }
      if (!newConfig['proxy-groups'].some((g) => g.name === chainFrontGroupName)) {
        newConfig['proxy-groups'].push({
          ...selectBaseOption,
          name: chainFrontGroupName,
          proxies: [...otherNames, ...selfNames],
          ...(extraProviderNames.length > 0 ? { use: extraProviderNames } : {}),
          icon: `${iconBaseUrl}Proxy.svg`,
        });
      }"""
assert s.count(b) == 1
s = s.replace(b, c)
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
rold = "- 用在普通机场订阅：把自建节点链接填进 `customizeLinks`（或 `selfNodeNames` 点名），并把脚本顶部 `autoDetectSelfNodes` 改成 `false`（否则机场自带的 reality / VLESS encryption / hysteria2 节点也会被当成自建节点）"
rnew = rold + "\n- 想再加一个机场订阅当前置：在脚本顶部 `extraSubscriptions` 里填订阅链接（字符串或 `{ name, url }`），生成的配置用 `proxy-providers` 拉取，节点会出现在「前置节点」组里"
assert r.count(rold) == 1
open('README.md', 'w', encoding='utf-8').write(r.replace(rold, rnew))
print('extra sub patch applied')
