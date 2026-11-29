# PLC-st-pages 网页兼容包

此包从仓库的 `plc-st-pages/` 生成，版本见 `plugin.json`。网页版、个人安装与 GitHub 开发分支各自更新。

## 更新现有私有插件

用户明确要求同步网页版后，可用 Plugin Creator 更新现有个人插件 PLC-st-pages。附上本包 ZIP 和 `CREATE_IN_CHATGPT.md`，更新后核对插件身份、私有可见性和实际保存的 Skill 文件。网页账号中的插件可从新聊天的插件选择器调用。

## 从 GitHub 导入

若工作区提供插件市场导入功能，使用仓库 `https://github.com/ytzha/plc-st-pages`、分支 `develop/1.1`。目录清单位于仓库根目录下的 `.agents/plugins/marketplace.json`，导入私有仓库需要相应的读取权限。

## 在 ChatGPT 项目中使用

把 `PROJECT_INSTRUCTIONS.txt` 粘贴到项目指令，并上传 `REFERENCE_BUNDLE.md` 作为参考资料。汇编包含完整 Skill 入口和本版配套参考。在该项目里提供要修改的完整页面和需求即可。

## 复建

在仓库根目录执行 `python tools/build_chatgpt_package.py` 生成 `plugins/plc-st-pages/` 和 `dist/` 下的 ZIP，使用 `python tools/build_chatgpt_package.py --check` 核对文件与归档。`SOURCE-MANIFEST.json` 记录各文件的 SHA-256。
