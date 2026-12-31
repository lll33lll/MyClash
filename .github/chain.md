#### mihomo 独立链式版

**[链式全量版](/Script/chainScript.js)**

```text
https://raw.githubusercontent.com/AIsouler/MyClash/main/Script/chainScript.js
```

**[链式精简版](/Script/chainScriptLite.js)**

```text
https://raw.githubusercontent.com/AIsouler/MyClash/main/Script/chainScriptLite.js
```

#### 版本对比

以下仅比较 mihomo 脚本。[上游原版](https://github.com/AIsouler/MyClash/tree/40aaa9d/Script)以本次同步的 `40aaa9d` 为准。普通精简版旧地址 [Script/Script.js](/Script/Script.js) 仍可用。

| 功能 | 上游原版 | 本仓库普通版 | 独立链式版 |
| --- | --- | --- | --- |
| 自动选择 / 节点自动选择组 | 开 / 开 | 开 / 开 | 开 / 开 |
| 广告拦截 `AdBlock` | 开 | 关 | 关 |
| 链式代理 | 默认关，需手动开启并填节点 | 填入自定义节点后默认开启 | 识别到出口且有前置时生成副本 |
| 开启链式但未手填节点 | 报错 | 自动单跳 | 可识别基础订阅中的自建节点 |
| 自定义节点对象 | `customProxyConfigs` | `customProxyConfigs` | `customizeProxies` |
| 粘贴节点分享链接 | 不支持 | 支持 | 支持 |
| 额外订阅 | 不支持 | 不支持 | 支持 |
| 同一出口可选单跳和两跳 | 不生成副本 | 不生成副本 | 保留原版和 `· 链式` 副本 |

**前置**是第一跳，**落地**是最终出口。普通版与独立版的组名不同，不要叠加使用。上表不改变静态 YAML 的设置。

#### 填写示例

先在客户端添加机场作为**基础订阅**。只用默认设置可直接导入脚本 URL；要填私人链接，请复制对应脚本的完整代码，在本地编辑后应用到基础订阅。

> [!IMPORTANT]
> 搜索变量名，修改没有 `//` 的那一处。下面是替换示例，不要把整段追加到脚本末尾，也不要重复声明 `const`。示例地址均为占位符。更新前先备份自己的设置，切勿把真实密码、UUID 或订阅链接提交到公开仓库。

##### 普通版：机场中转到自建节点

只用机场时不用改。添加落地节点有两种方式，同一节点选一种即可：

**方式一：直接粘贴链接。** 在本地脚本中搜索 `const customizeLinks`，把完整的 `vless://`、`hysteria2://` 或 `trojan://` 节点链接粘在英文单引号中，每行一条。已预留四行，不用的留空。这里不填订阅地址。

```js
const customizeLinks = [
  'trojan://REPLACE_ME@exit.example.com:443?sni=exit.example.com#HK-Exit',
  '',
  '',
  '',
];
```

**方式二：填写节点对象。** 把 `const customProxyConfigs = [];` 替换为自己的节点对象。以下是 Trojan 示例，域名、端口、密码和证书域名都要按服务端填写：

```js
const customProxyConfigs = [
  {
    name: '香港出口',
    type: 'trojan',
    server: 'exit.example.com',
    port: 443,
    password: '替换为实际密码',
    sni: 'exit.example.com',
    udp: true,
  },
];
```

启用后，「手动选择」下方依次是「链式中转」和「链式落地」。没有「手动选择」时，两组紧跟「默认代理」。

在「链式中转」选机场节点 →「链式落地」选刚添加的出口 →「默认代理」选「链式落地」。要保留自定义节点但不走中转，把脚本顶部的 `链式代理: true` 改成 `链式代理: false`。

##### 独立版：机场加第二个订阅

想让第二个订阅的节点出现在地区组中，**只需填 `extraSubscriptions`**。找到预留的 `''`，把完整订阅 URL 粘到两个英文单引号之间。添加多条时每条一行，用英文逗号隔开。

```js
const extraSubscriptions = [
  'https://sub.example.com/clash',
  // 也可指定名称：{ name: '备用订阅', url: 'https://backup.example.com/clash' },
];
```

保存并重新应用，先在「手动选择」查找节点，再看已有的香港、日本、美国、新加坡、台湾等地区组。额外节点也会加入「默认代理」和已生成的「前置节点」。**只想合并订阅，到这里就可以了。**

##### 独立版：添加或指定链式出口

按节点来源选择一种方式，不用全部填写：

- **有分享链接**：在 `customizeLinks` 的引号内粘贴完整的 `vless://`、`hysteria2://` 或 `trojan://` 链接。`#` 后是节点备注。

```js
const customizeLinks = [
  'trojan://REPLACE_ME@exit.example.com:443?sni=exit.example.com#HK-Exit',
];
```

- **已在基础订阅里**：按显示名称或服务器地址指定。节点名要包含脚本补上的国旗等字符；服务器也可按 SNI 匹配。以下是可分别修改的选项。

```js
const selfNodeNames = ['🇭🇰 香港 01'];
const selfNodeServers = ['exit.example.com'];
const selfNodeNameRegex = /自建/;
const autoDetectSelfNodes = false;
```

`autoDetectSelfNodes` 默认是 `true`，按 Reality、VLESS 加密、Hysteria/Hysteria2、TUIC、WireGuard 等特征识别。机场节点被误判时才改为 `false`，名称规则和手动指定仍有效。

- **有完整节点对象**：沿用上面的普通版示例，把变量名换成 `customizeProxies`。同一节点不必再填分享链接。

保存后在「手动选择」下方找「前置节点」和「落地节点」。例如想经日本节点访问香港出口：

1. 「前置节点」选日本机场节点，也可选另一条自建节点原版。不要用同一条节点做两跳。
2. 「落地节点」选 `HK-Exit · 链式`（名称可能带国旗）。
3. 「默认代理」选「落地节点」。若某应用单独分流，让它跟随「默认代理」或直接选「落地节点」。

此时路径是 **本机 → 日本前置 → 香港出口 → 目标网站**。想改回单跳，在「手动选择」或地区组中选不带 `· 链式` 的原版，并让目标策略使用它。

#### 常见问题

**为什么额外订阅能看到节点，却没有「前置节点」和「落地节点」？**

内核在脚本运行后才加载额外订阅，脚本不能把其中的节点自动识别为落地。要用其中一条做出口，另把该节点的分享链接填进 `customizeLinks`。还需要另一条可作前置的节点。若用的是普通版，请找「链式中转 / 链式落地」。

**为什么「手动选择」有节点，地区组却没有？**

`use` + `filter` 只把名称匹配的额外节点放进已有地区组，不会单独创建地区组。检查该地区开关、基础订阅或手填节点是否生成了该组，以及额外节点名是否包含对应国旗、地区名或缩写。若「手动选择」也没有，先检查订阅地址、格式和客户端的提供者更新结果。

**换机场后节点解析异常怎么办？**

优先把依赖私有 DNS 或 `hosts` 的机场作为基础订阅，关闭客户端 DNS 覆写。额外订阅不会自动带入原配置的 `hosts`。仅在确认映射关系后，才在独立版补充 `extraHosts`，不会覆盖已有键：

```js
const extraHosts = {
  'node.example.com': 'entry.example.com',
};
```

**粘贴链接后提示 `Unexpected token ':'`，或更新后填写的内容消失？**

检查链接是否放在英文引号内，多行之间是否有英文逗号。不要把订阅 URL 当作节点链接。重新导入远程脚本可能覆盖本地修改，请把备份的配置项填回新版。
