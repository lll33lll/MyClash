for f in ['Script/chainScript.js', 'README.md']:
    s = open(f, encoding='utf-8').read()
    s = s.replace('机场前置', '前置节点')
    open(f, 'w', encoding='utf-8').write(s)
print('renamed')
