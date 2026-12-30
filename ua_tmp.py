s = open('Script/chainScript.js', encoding='utf-8').read()
old = """        newConfig['proxy-providers'][pname] = {
          type: 'http',
          url: itemUrl,
          interval: 86400,
          path: `./providers/${pname}.yaml`,
        };"""
new = """        newConfig['proxy-providers'][pname] = {
          type: 'http',
          url: itemUrl,
          interval: 86400,
          path: `./providers/${pname}.yaml`,
          header: { 'User-Agent': ['clash-verge/v1.0.0'] },
        };"""
assert s.count(old) == 1
open('Script/chainScript.js', 'w', encoding='utf-8').write(s.replace(old, new))
print('provider UA header added')
