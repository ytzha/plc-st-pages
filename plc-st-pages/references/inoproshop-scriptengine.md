# InoProShop ScriptEngine 工程操作

在 Windows 本机检查、修改或编译 InoProShop 原生工程时，可用 ScriptEngine 按工程对象读写文本。只交付 ST 文本时沿用技能主流程。工程写入范围以用户要求为准。

## 环境与接口证据

已核对 InoProShop V1.9.1.6，ScriptEngine DLL 3.5.11.1、插件 3.5.11.10、IronPython 2.7.7。先识别实际 IDE、profile 和目标 Application，再用[接口索引](inoproshop-scriptengine-api-index.md)查对象和方法。索引链接随附帮助和实测记录，并记录安装驱动新增的接口。

- `projects`、`system` 等为 ScriptEngine 注入的变量。脚本用目标 IDE 的 IronPython 运行。Python 2.7 脚本含中文时加 UTF-8 编码声明，字符串使用 Unicode 字面量。
- 工程对象通过驱动扩展。`dir(obj)` 可能只返回包装对象自身的成员。对已知方法，用 `callable(getattr(obj, name, None))` 结合实际对象核实入口；调用和持久化以试跑或已验证的版本行为为准。
- 本机帮助位于安装目录下的 `CODESYS/Online Help/ScriptEngine.chm`。查阅 CODESYS 现行文档时，用接口索引核对本机版本和扩展。汇川专用轴、现场总线和可视化对象按实际设备及驱动核实。

## 工程副本工作流

1. 用户要另存当前打开的工程时，可从当前窗口执行「文件 → 工程另存为」，保留内存里的改动。只使用磁盘文件时，可先复制原生 `.project`，再在独立实例内操作副本。另存后读回当前工程路径。
2. 用实际的 `InoProShop.exe` 启动一个独立实例，参数为 `--profile="实际 profile" --runscript="脚本绝对路径"`。安装位置、profile 和工作目录从本机安装或当前进程确定。脚本可先确认 `list(projects.all)` 为空，再打开指定副本并核对 `project.path`。仅由任务启动的实例可在收尾时调用 `system.exit(code)`。
3. 用 `get_children(False)`、`get_name()` 或 `find(name, recursive)` 按实际工程路径定位对象。对同名对象约束父节点并要求结果唯一。修改前读取完整编辑区并校对最新基线。ST Action 写 `action.textual_implementation.replace(text)`。父 POU、GVL 和 DUT 的声明写 `textual_declaration.replace(text)`。GVL 在目标目录以 `create_gvl(name)` 创建。
4. 修改后读回受影响的编辑区。对工程交付执行保存和关开回读。需要编译时，调用 `project.active_application.build()`，再遍历 `system.get_message_categories()`，用 `system.get_message_objects(category.guid)` 读取编译摘要和严重级别。编译、保存和回读分别核对。

## 使用范围

- PLCopen XML 仍按主技能作为只读参考。文本赋值接口适用于有文本编辑区的对象。LD、FBD、SFC 图形实现和外部 HMI 工程按用户指定的工具及实际对象处理。
- 只读核对库引用时，先从对象树定位现有库管理器，或确认 `has_library_manager` 后读取。`get_library_manager()` 在管理器不存在时可能创建它。设备组态、任务周期及库安装按用户当前要求的范围操作。
- 离线编译、工程回读和现场验证分别报告。脚本接口索引覆盖在线能力的名称；登录 PLC、写值、强制、启停和下载需对应的用户授权。

## 本机离线试跑

在 InoProShop V1.9.1.6 的独立实例中，用工程副本测试。表中的结果适用于这次使用的工程和调用路径。

| 试跑项目 | 观察结果 |
| --- | --- |
| `projects.create()`、`projects.open()`、`save()`、`save_as()` | 空工程可创建保存。副本可另存，另存后路径返回目标路径，输入工程哈希一致。 |
| `get_children()`、`find()`、`create_folder()` | 查树和创建目录成功。该版本 `create_folder()` 返回 `None`，随后按父节点查找新目录。任务调用项可能与 PRG 同名，重开后用父节点和完整对象路径定位。 |
| `create_gvl()`、`create_dut()`、`create_pou()`、`create_action()` | 在副本创建全部四种 ST 对象并写入对应文本区。改动后的应用编译为 0 错误、32 条既有警告。 |
| 已有任务配置的 `create_task()`、`kind_of_task`、`interval`、`priority`、`pous.add()` | 在副本创建周期任务，挂入新 PRG 后编译通过。应用上新建任务配置的入口可解析。 |
| 保存、关闭、重开 | 按目录路径读回四种新对象的 ST，任务周期和调用也已读回。 |
| 库引用和设备、符号读取 | 查到 53 条库引用，并用 `add_library()` 将库仓中已有的 Standard 加入空白测试工程，回读引用成功。查到 44 个设备标识。设备顶层的 `device_parameters` 在样本里为空，88 个 `connectors` 的 `host_parameters` 读到 7,463 条记录，并用 `by_id()` 抽查。成功读取现有符号配置。 |
| `export_io_mappings_as_csv()` | CAN 映射导出得到非空 CSV。当前版本显示完成对话框，关闭对话框后脚本继续。 |
| `create_textlist()`、`create_imagepool()`、`sm_profiles.available_versions` | 在副本内创建文本列表并添加语言、创建图像池，读取到三个 SoftMotion profile 版本。 |
| `export_native()`、`import_native()` | GVL 导出后可在另一个空白测试工程导入并读回。向同一 Application 导入同名对象时，IDE 会弹出覆盖选择。 |
| `export_xml()`、`import_xml()` | 本轮测试的 XML 导出重载报无参数构造函数错误。已有隔离导入记录曾成功调用 `import_xml()`，本轮没有复测其真实工程兼容性。 |
| `save_archive()` | 只传路径与显式选项列表两种调用都遇到空引用异常，本机这一工程的脚本归档待验证。 |

## 文档入口

- [CODESYS 脚本机制](https://content.helpme-codesys.com/en/CODESYS%20Scripting/_script_scripting_with_codesys.html)
- [命令行启动脚本](https://content.helpme-codesys.com/en/CODESYS%20Scripting/_cds_starting_script_via_command_line.html)
- [CODESYS ScriptEngine 参考](https://content.helpme-codesys.com/en/ScriptingEngine/index.html)
- [文本编辑区](https://content.helpme-codesys.com/en/ScriptingEngine/ScriptTextualObject.html)
- [应用编译](https://content.helpme-codesys.com/en/ScriptingEngine/ScriptApplication.html)
