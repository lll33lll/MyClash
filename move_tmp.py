s = open('Script/chainScript.js', encoding='utf-8').read()
anchor = "    }\n  }\n\n  return newConfig;\n}"
new = """    }
  }

  // 把「自建节点」「前置节点」挪到「手动选择」组下面
  {
    const groups = newConfig['proxy-groups'];
    const moved = [
      ...groups.filter((g) => g.name === '自建节点'),
      ...groups.filter((g) => g.name === chainFrontGroupName),
    ];
    if (moved.length > 0 && groups.some((g) => g.name === '手动选择')) {
      const rest = groups.filter((g) => g.name !== '自建节点' && g.name !== chainFrontGroupName);
      const at = rest.findIndex((g) => g.name === '手动选择');
      rest.splice(at + 1, 0, ...moved);
      newConfig['proxy-groups'] = rest;
    }
  }

  return newConfig;
}"""
assert s.count(anchor) == 1
open('Script/chainScript.js', 'w', encoding='utf-8').write(s.replace(anchor, new))
print('moved groups patch applied')
