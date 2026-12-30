s = open('Script/chainScript.js', encoding='utf-8').read()
old = """          type: 'http',
          url: itemUrl,
          interval: 86400,"""
new = """          type: 'http',
          url: itemUrl,
          proxy: 'DIRECT',
          interval: 86400,"""
assert s.count(old) == 1
open('Script/chainScript.js', 'w', encoding='utf-8').write(s.replace(old, new))
print('proxy DIRECT added')
