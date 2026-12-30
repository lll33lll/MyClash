s = open('Script/chainScript.js', encoding='utf-8').read()
old = "          path: `./providers/${pname}.yaml`,"
new = "          path: `./providers/extra-sub-${extraProviderNames.length + 1}.yaml`,"
assert s.count(old) == 1
open('Script/chainScript.js', 'w', encoding='utf-8').write(s.replace(old, new))
print('provider path ascii')
