# MyClash

基于 [Mihomo](https://github.com/MetaCubeX/mihomo/tree/Alpha) 的**覆写脚本与配置文件**，同时适配 mihomo 与 [Concord](https://github.com/concord-net/concord)（[FlClash](https://github.com/chen08209/FlClash) 新内核）两套内核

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

提供**全量版**和**精简版**，两者功能基本一致，仅策略组数量不同（全量版提供更完整的分流策略组与地区策略组，部分策略组默认关闭，可按需开启）：

- **全量版**：包含完整的分流策略组，适合需要精细分流的用户
- **精简版**：仅保留常用分流策略组，配置更加简洁

### 覆写脚本

按内核与版本选择复制对应的脚本链接导入到客户端即可，导入步骤见下方「脚本导入教程」

#### mihomo 脚本

普通版默认开启自动选择、节点自动选择组和链式代理，关闭广告拦截。未填 `customProxyConfigs` 时仍为单跳；填入自定义节点后，使用「链式中转」和「链式落地」。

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

两版用法一致，不内置节点。只导入一个脚本，不要与普通版的「链式中转 / 链式落地」叠加。脚本默认关闭自动/智能选择和 AdBlock，不影响静态 YAML 的设置。普通精简版旧地址 `Script/Script.js` 仍可用。

1. **机场作为基础订阅**，由脚本处理基础订阅的 hosts 和私有 DNS。要手填链接，请在客户端用完整代码导入，更新前先备份填过的内容，切勿把私人链接提交到公开仓库。
2. **添加额外订阅**：找到 `extraSubscriptions`，把订阅 URL 粘到预留的单引号内。多条时每行一条，用逗号分隔，也支持 `{ name: '订阅名', url: '订阅地址' }`。节点可在「默认代理」「手动选择」及已有的香港、日本、美国、新加坡、台湾等对应地区组中选择；有「前置节点」时也会加入。使用 `use` + `filter` 按地区匹配，额外订阅不会单独创建地区组。provider 不带原订阅 hosts，必要时用 `extraHosts` 补充。
3. **指定链式出口**：自动识别基础订阅中名称含「自建」或具有 Reality、VLESS encryption、Hysteria/Hysteria2、TUIC、WireGuard 等特征的节点。也可在 `selfNodeNames` 填标准化后的节点名，或在 `selfNodeServers` 填服务器地址、SNI。机场节点误判时设 `autoDetectSelfNodes = false`，保留名称和手动匹配。
4. **直接加自建节点**：在 `customizeLinks` 的引号内粘贴 `vless://`、`hysteria2://` 或 `trojan://` 分享链接，也可在 `customizeProxies` 填完整节点对象。额外订阅由内核在脚本运行后加载，**仅填额外订阅不会把里面的节点识别为链式出口**，要用其中一条作出口可另贴分享链接。
5. **怎么选**：「手动选择」下面依次是「前置节点」「自建节点」。在前者选机场节点或另一条自建原版，在后者选 `节点名 · 链式`，再把「默认代理」或目标策略指向「自建节点」。路径为本机 → 前置 → 自建出口 → 目标。不要选同一节点做两跳。手动选择里保留原版，地区组内原版和链式副本都能选。没有可用的自建出口或前置时不生成链式副本。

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

[![Star History Chart](https://api.star-history.com/chart?repos=aisouler/myclash&type=date&legend=top-left)](https://www.star-history.com/?repos=aisouler%2Fmyclash&type=date&legend=top-left)

## 致谢

感谢以下项目以及所有上游项目：

- [dahaha-365/YaNet](https://github.com/dahaha-365/YaNet)
- [YiXuanZX/rules](https://github.com/YiXuanZX/rules)
- [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules)
- [Koolson/Qure](https://github.com/Koolson/Qure)
