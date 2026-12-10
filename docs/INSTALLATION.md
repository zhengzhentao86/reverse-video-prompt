# 视频反推提示词安装指南

请将下面这句话交给支持 Agent Skills 的助手。

> 从 https://github.com/zhengzhentao86/reverse-video-prompt 的 main 分支安装 reverse-video-prompt。入口为 SKILL.md，保留整个技能文件夹的相对结构。如有旧版，先核对用户改动。完成后检查入口和配套资源，并说明当前宿主的调用方法。

## 从终端安装

```bash
npx skills add zhengzhentao86/reverse-video-prompt --skill reverse-video-prompt
```

按提示选择宿主和安装范围。也可以[下载完整 ZIP](https://github.com/zhengzhentao86/reverse-video-prompt/releases/latest/download/reverse-video-prompt.zip)，解压后把直接包含 SKILL.md 的 reverse-video-prompt 目录放进当前工具的技能目录，刷新后新开会话。

## 使用检查

有权分析的参考视频或连续帧。排查翻车时再附生成结果和原提示词。 安装技能不提供账号、平台权限、模型或付费额度。禁止在聊天中粘贴登录凭据。

照着这条参考片的运镜换成我的随行杯，只反推提示词。

MIT，详见仓库许可文件。
