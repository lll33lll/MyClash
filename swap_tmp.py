s = open('Script/chainScript.js', encoding='utf-8').read()
old = """    const moved = [
      ...groups.filter((g) => g.name === '自建节点'),
      ...groups.filter((g) => g.name === chainFrontGroupName),
    ];"""
new = """    const moved = [
      ...groups.filter((g) => g.name === chainFrontGroupName),
      ...groups.filter((g) => g.name === '自建节点'),
    ];"""
assert s.count(old) == 1
s = s.replace(old, new)
s = s.replace('// 把「自建节点」「前置节点」挪到「手动选择」组下面', '// 把「前置节点」「自建节点」挪到「手动选择」组下面')
open('Script/chainScript.js', 'w', encoding='utf-8').write(s)
print('order swapped')
