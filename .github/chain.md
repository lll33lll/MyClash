#### mihomo 独立链式版

**[链式全量版](/Script/chainScript.js)**

```text
https://raw.githubusercontent.com/AIsouler/MyClash/main/Script/chainScript.js
```

**[链式精简版](/Script/chainScriptLite.js)**

```text
https://raw.githubusercontent.com/AIsouler/MyClash/main/Script/chainScriptLite.js
```

两版用法一致，不内置节点。只导入一个脚本，不要与普通版的「链式中转 / 链式落地」叠加。脚本默认关闭自动/智能选择和 AdBlock，不影响静态 YAML 的设置。普通精简版旧地址 `Script/Script.js` 仍可用。

1. **机场作为基础订阅**，由脚本处理基础订阅的 hosts 和私有 DNS。要手填链接，请在客户端用完整代码导入，更新前先备份填过的内容，切勿把私人链接提交到公开仓库。
2. **添加额外订阅**：找到 `extraSubscriptions`，把订阅 URL 粘到预留的单引号内。多条时每行一条，用逗号分隔，也支持 `{ name: '订阅名', url: '订阅地址' }`。节点可在「默认代理」「手动选择」及已有的香港、日本、美国、新加坡、台湾等对应地区组中选择；有「前置节点」时也会加入。使用 `use` + `filter` 按地区匹配，额外订阅不会单独创建地区组。provider 不带原订阅 hosts，必要时用 `extraHosts` 补充。
3. **指定链式出口**：自动识别基础订阅中名称含「自建」或具有 Reality、VLESS encryption、Hysteria/Hysteria2、TUIC、WireGuard 等特征的节点。也可在 `selfNodeNames` 填标准化后的节点名，或在 `selfNodeServers` 填服务器地址、SNI。机场节点误判时设 `autoDetectSelfNodes = false`，保留名称和手动匹配。
4. **直接加自建节点**：在 `customizeLinks` 的引号内粘贴 `vless://`、`hysteria2://` 或 `trojan://` 分享链接，也可在 `customizeProxies` 填完整节点对象。额外订阅由内核在脚本运行后加载，**仅填额外订阅不会把里面的节点识别为链式出口**，要用其中一条作出口可另贴分享链接。
5. **怎么选**：「手动选择」下面依次是「前置节点」「自建节点」。在前者选机场节点或另一条自建原版，在后者选 `节点名 · 链式`，再把「默认代理」或目标策略指向「自建节点」。路径为本机 → 前置 → 自建出口 → 目标。不要选同一节点做两跳。手动选择里保留原版，地区组内原版和链式副本都能选。没有可用的自建出口或前置时不生成链式副本。
