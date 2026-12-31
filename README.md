# MyClash

基于 [Mihomo](https://github.com/MetaCubeX/mihomo/tree/Alpha) 的**覆写脚本与配置文件**，同时适配 mihomo 与 [Concord](https://github.com/concord-net/concord)（[FlClash](https://github.com/chen08209/FlClash) 新内核）两套内核

**手机快速入口**：[普通版](#mihomo-脚本) · [独立链式版](#mihomo-独立链式版) · [版本对比](#版本对比) · [填写示例](#填写示例) · [常见问题](#常见问题)

> [!IMPORTANT]
>
> - ⚠️ 使用脚本或配置时，请关闭代理软件的 DNS 覆写功能，以确保功能正常
> - 脚本仅用于覆写机场提供的配置文件，请勿用于覆写自行编写的配置
> - 在 Windows 上如需解决 DNS 泄露，需关闭系统“智能多宿主名称解析”，或在代理软件中开启 [严格路由](https://wiki.metacubex.one/config/inbound/tun/#strict-route)

## 特色功能

- 🧩 **丰富的分流策略组**：内置 AI、YouTube、Google、Telegram、Steam、Netflix、Spotify 等常用分流组，可按需启用
- 🎨 **精美图标**：策略组采用精心绘制的 SVG 图标，支持无损缩放与高清渲染，任意尺寸下均保持清晰
- 🌏 **地区节点自动分组**：自动识别香港、日本、美国、新加坡、台湾等地区，并生成对应策略组
- 🧹 **节点智能整理**：自动补国旗、优化节点名称、过滤无效节点，并按倍率自动分类
- ✨ **精准国内外分流**：区别于常见的 `cn-domain,直连` 分流方案，本仓库采用优化后的 `cn-ip,直连` 作为兜底规则，结合 `cn-domain` 国内 DNS 分流，减少国内流量误走代理、国外流量误判直连的情况，让分流更精准
- 🪶 **轻量规则方案**：采用 `rule-set` 按需加载规则，减少配置体积与内存占用
- 🛡️ **无 DNS 泄露**：DNS 配置与路由规则配套设计，解决 DNS 泄露问题
- 🔧 **私有 DNS 自动处理**：自动处理机场私有 DNS 与节点域名 hosts 映射，无需手动修改，完整流程见 **[DNS 与 hosts 处理流程](/Docs/DNSProcessingFlow.md)**
- 🪜 **高级代理功能**：支持自定义节点、链式代理、IPv4 / IPv6 优先及国外 QUIC 屏蔽
- 📱 **适配 [Bettbox](https://github.com/appshubcc/Bettbox) 图形化配置**：可直接在图形界面中开关策略组和功能选项，无需手动修改代码

---

## 使用方法

先在客户端确认内核。FlClash 请以实际内核为准：使用 **mihomo** 时选下面的普通版或独立链式版；使用 **Concord** 时选 [Concord 脚本](#flclash-concord-脚本)。同一个订阅只启用一份覆写脚本。

- **全量版**：提供更多应用分流和地区组，部分组需手动开启。
- **精简版**：只保留常用分流和地区组，同一系列的填写方法不变。

### 覆写脚本

**只用一个机场、想自动测速**，选普通版即可。**要加第二个订阅，或在单跳和两跳之间切换**，选独立链式版。需要修改脚本时请先看[填写示例](#填写示例)。

#### mihomo 脚本

普通版默认开启自动选择、节点自动选择组和链式代理，关闭广告拦截。可在 `customizeLinks` 预留的单引号中粘贴节点分享链接。未添加自定义节点时仍为单跳；填入自定义节点后，使用「链式中转」和「链式落地」。

- **全量版**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/mihomoScript.js
```

- **精简版**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/mihomoScriptLite.js
```

#### mihomo 独立链式版

**[链式全量版](/Script/chainScript.js)**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/chainScript.js
```

**[链式精简版](/Script/chainScriptLite.js)**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/chainScriptLite.js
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

#### FlClash (concord) 脚本

FlClash 新版已切换为 Concord 内核，与 mihomo 版的差异见 **[FlClash（Concord 内核）兼容性说明](/Docs/FlClashConcord.md)**

- **全量版**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/concordScript.js
```

- **精简版**

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Script/concordScriptLite.js
```

#### 脚本导入教程

以 Bettbox 为例，选择对应版本，将链接或完整代码按如图所示步骤导入支持脚本覆写的客户端即可

|                                                                                   |
| --------------------------------------------------------------------------------- |
| ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/import.webp) |

#### DNS 处理（脚本核心特色功能）

越来越多的机场开始使用私有 DNS 解析节点域名，普通公共 DNS 无法正确解析，更有甚者通过 hosts 映射节点域名，再通过本地监听回环到 DNS 解析，普通覆写手段根本无法处理，本项目脚本针对以上情况做了完善的处理，避免覆写后节点无法解析或被解析到垃圾线路（也就是常说的内鬼组），如果遇到解析问题请反馈。完整流程（私有 DNS 提取、hosts 改写判定、策略补齐与压缩）见 **[DNS 与 hosts 处理流程](/Docs/DNSProcessingFlow.md)**

#### 脚本可配置功能

使用 **[Bettbox](https://github.com/appshubcc/Bettbox)** 时，可以直接通过图形界面管理这些选项

| 分类     | 功能                                                                                                                                                                                                            |
| -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 策略组   | 内置多个分流策略组，每个都可单独开关；节点策略组（地区、低倍率、高倍率、家宽）均可单独开关，关闭地区组后其节点归入其他节点，另可选择地区智能选择（Concord 版）/地区自动选择（mihomo 版）及手动选择 |
| 节点处理 | 过滤高倍率、低倍率及非地区节点，可统一设置 IPv4 / IPv6 优先                                                                                                                                                     |
| 分流     | 可将全部节点加入分流策略组，也可启用极简国内外分流模式                                                                                                                                                          |
| 网络     | 可选屏蔽代理 QUIC 流量                                                                                                                                                                                          |
| 高级     | 支持自定义节点与链式代理                                                                                                                                                                                        |
| 兼容     | 自动处理节点 hosts 映射及机场私有 DNS                                                                                                                                                                           |

### 配置文件

配置文件仅提供**全量版**，与覆写脚本的整体效果基本一致，但由于 YAML 是静态配置，无法像脚本那样灵活处理

因此存在以下限制：

- 没有自定义配置项
- 无法根据节点动态生成地区策略组，未匹配到节点的地区会回退到 `REJECT`
- 使用私有 DNS 或 hosts 节点域名映射的机场，需要手动写入配置

导入后需在 `proxy-providers` 中把 `provider1` 的 `url` 换成你的订阅链接（订阅需要解密时再填 `age-secret-key`）

#### mihomo 配置

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Config/mihomoConfig.yaml
```

#### FlClash (concord) 配置

```text
https://raw.githubusercontent.com/lll33lll/MyClash/main/Config/concordConfig.yaml
```

---

## 效果预览

推荐使用 [Bettbox](https://github.com/appshubcc/Bettbox) 管理覆写脚本，可通过图形界面调整策略组和配置项

|                                                                                  |                                                                                  |                                                                                  |                                                                                  |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_1.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_2.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_3.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_4.webp) |
| ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_5.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_6.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_7.webp) | ![img](https://raw.githubusercontent.com/AIsouler/MyClash/main/Image/IMG_8.webp) |

## Star History

[![Star History Chart](https://api.star-history.com/chart?repos=aisouler/myclash&type=date&legend=top-left)](https://www.star-history.com/?repos=aisouler/myclash&type=date&legend=top-left)

## 致谢

感谢以下项目以及所有上游项目：

- [dahaha-365/YaNet](https://github.com/dahaha-365/YaNet)
- [YiXuanZX/rules](https://github.com/YiXuanZX/rules)
- [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules)
- [Koolson/Qure](https://github.com/Koolson/Qure)
