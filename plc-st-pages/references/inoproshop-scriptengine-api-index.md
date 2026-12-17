# InoProShop V1.9.1.6 随附 ScriptEngine 帮助索引

来源为本机安装目录下的 `CODESYS/Online Help/ScriptEngine.chm`。SHA-256 为 `CBD1577977333A8CEA8A143389826E8F93F6F06A32A4D3A3D054D1633F8E7483`。

覆盖 13 个命名空间、219 个类型、408 个方法和构造函数主题、578 个属性主题，以及事件汇总所列的 1 个继承事件。33 个枚举列出 167 个枚举值。各重载按各自的帮助主题列出。

签名保留帮助中的 .NET 类型、参数名和默认值。脚本调用时，通过已注入的对象和扩展属性访问相应成员，按具体对象类型核对签名。括号中的文件名可在解包后的帮助中定位原文。

查找本机帮助中缺少的接口时，参阅[本机程序集补充索引](#本机程序集补充索引)和[离线进程观测到的脚本入口](#离线进程观测到的脚本入口)。

## _3S.CoDeSys.Core

命名空间主题 `N__3S_CoDeSys_Core.htm`

### ObjectPermissionKind

`public enum ObjectPermissionKind`（`T__3S_CoDeSys_Core_ObjectPermissionKind.htm`）

- 枚举值 `View = 0`、`Modify = 1`、`Remove = 2`、`AddRemoveChildren = 3`

### PromptChoice

`public enum PromptChoice`（`T__3S_CoDeSys_Core_PromptChoice.htm`）

- 枚举值 `OK = 0`、`OKCancel = 1`、`YesNo = 2`、`YesNoCancel = 3`、`RetryCancel = 4`、`AbortRetryIgnore = 5`

### PromptResult

`public enum PromptResult`（`T__3S_CoDeSys_Core_PromptResult.htm`）

- 枚举值 `OK = 0`、`Cancel = 1`、`Yes = 2`、`No = 3`、`Retry = 4`、`Abort = 5`、`Ignore = 6`

## _3S.CoDeSys.Core.External

命名空间主题 `N__3S_CoDeSys_Core_External.htm`

### AutoUpdateMode

`public enum AutoUpdateMode`（`T__3S_CoDeSys_Core_External_AutoUpdateMode.htm`）

- 枚举值 `Always = 0`、`Prompt = 1`、`Never = 2`

## _3S.CoDeSys.Core.Messages

命名空间主题 `N__3S_CoDeSys_Core_Messages.htm`

### Severity

`[FlagsAttribute] public enum Severity`（`T__3S_CoDeSys_Core_Messages_Severity.htm`）

- 枚举值 `FatalError = 1`、`Error = 2`、`Warning = 4`、`Information = 8`、`Text = 16`

## _3S.CoDeSys.Core.Online

命名空间主题 `N__3S_CoDeSys_Core_Online.htm`

### AdditionalDirInfo

`[FlagsAttribute] public enum AdditionalDirInfo`（`T__3S_CoDeSys_Core_Online_AdditionalDirInfo.htm`）

- 枚举值 `None = 0`、`PlaceholderDirectory = 1`、`RedundantDirectory = 2`

### ApplicationState

`public enum ApplicationState`（`T__3S_CoDeSys_Core_Online_ApplicationState.htm`）

- 枚举值 `unknown = 4294967295`、`none = 0`、`run = 1`、`stop = 2`、`halt_on_bp = 3`、`debug_step = 4`、`single_cycle = 5`、`system_application = 255`

### CredentialSourceKind

`[FlagsAttribute] public enum CredentialSourceKind`（`T__3S_CoDeSys_Core_Online_CredentialSourceKind.htm`）

- 枚举值 `None = 0`、`CurrentProjectSession = 1`、`Interactive = 2`、`All = -1`

### DeviceUserManagementFlags

`[FlagsAttribute] public enum DeviceUserManagementFlags`（`T__3S_CoDeSys_Core_Online_DeviceUserManagementFlags.htm`）

- 枚举值 `Edit = 1`、`AddMember = 2`、`RemoveMember = 4`、`Create = 8`、`Delete = 16`、`RemoveAllMembers = 32`、`EditRights = 64`、`Owner = 128`、`NameEditable = 256`、`All = 4294967167`

### OperatingState

`public enum OperatingState`（`T__3S_CoDeSys_Core_Online_OperatingState.htm`）

- 枚举值 `none = 0`、`program_loaded = 1`、`download = 2`、`online_change = 4`、`store_bootproject = 8`、`force_active = 16`、`exception = 32`、`run_after_download = 64`、`store_bootproject_only = 128`、`exit = 256`、`delete = 512`、`reset = 1024`、`retain_mismatch = 2048`、`bootproject_valid = 4096`、`load_bootproject = 8192`、`flow_active = 16384`、`run_in_flash = 32768`、`core_dump_loaded = 131072`、`executionpoints_active = 262144`、`core_dump_creating = 524288`

### ParamType

`public enum ParamType`（`T__3S_CoDeSys_Core_Online_ParamType.htm`）

- 枚举值 `SByte = 17`、`Byte = 18`、`Int16 = 19`、`UInt16 = 20`、`Int32 = 21`、`UInt32 = 22`、`Int64 = 23`、`UInt64 = 24`、`Char = 25`、`Single = 26`、`Double = 27`、`Boolean = 28`、`StringAnsi = 29`、`StringUnicode = 30`

### ResetOption

`public enum ResetOption`（`T__3S_CoDeSys_Core_Online_ResetOption.htm`）

- 枚举值 `Warm = 0`、`Cold = 1`、`Original = 2`

### TargetProperties

`[FlagsAttribute] public enum TargetProperties`（`T__3S_CoDeSys_Core_Online_TargetProperties.htm`）

- 枚举值 `None = 0`、`TaskKillable = 1`、`ComplexMonitoring = 2`、`Monitoring2 = 4`、`TraceSupportsMonitoring2 = 8`

## _3S.CoDeSys.Core.Online.GwClient

命名空间主题 `N__3S_CoDeSys_Core_Online_GwClient.htm`

### BlockDriverType

`public enum BlockDriverType`（`T__3S_CoDeSys_Core_Online_GwClient_BlockDriverType.htm`）

- 枚举值 `Generic = 0`、`CmpBlkDrvTcp = 1`

## _3S.CoDeSys.DeviceObject

命名空间主题 `N__3S_CoDeSys_DeviceObject.htm`

### AccessRight

`[FlagsAttribute] public enum AccessRight`（`T__3S_CoDeSys_DeviceObject_AccessRight.htm`）

- 枚举值 `None = 0`、`Read = 1`、`Write = 2`、`ReadWrite = 3`

### ChannelType

`public enum ChannelType`（`T__3S_CoDeSys_DeviceObject_ChannelType.htm`）

- 枚举值 `None = 0`、`Input = 1`、`Output = 2`、`OutputReadOnly = 3`

### ConnectorRole

`public enum ConnectorRole`（`T__3S_CoDeSys_DeviceObject_ConnectorRole.htm`）

- 枚举值 `Parent = 0`、`Child = 1`

### DeviceTrackingMode

`public enum DeviceTrackingMode`（`T__3S_CoDeSys_DeviceObject_DeviceTrackingMode.htm`）

- 枚举值 `Name = 0`、`SystemAddress = 1`、`IPAddressUdp = 2`、`IPAddressTcp = 3`、`Gateway = 4`、`Dummy = 5`

### DiagType

`public enum DiagType`（`T__3S_CoDeSys_DeviceObject_DiagType.htm`）

- 枚举值 `None = 0`、`Diagnosis = 1`、`Acknowledge = 2`

### StopResetBehaviour

`public enum StopResetBehaviour`（`T__3S_CoDeSys_DeviceObject_StopResetBehaviour.htm`）

- 枚举值 `KeepCurrentValues = 0`、`SetToDefault = 1`、`ExecuteProgram = 2`

## _3S.CoDeSys.DocExport

命名空间主题 `N__3S_CoDeSys_DocExport.htm`

### Formatting

`public enum Formatting`（`T__3S_CoDeSys_DocExport_Formatting.htm`）

- 枚举值 `None = 1`、`Indented = 2`

## _3S.CoDeSys.ExternalFileObject

命名空间主题 `N__3S_CoDeSys_ExternalFileObject.htm`

### ReferenceMode

`public enum ReferenceMode`（`T__3S_CoDeSys_ExternalFileObject_ReferenceMode.htm`）

- 枚举值 `Link = 0`、`LinkAndEmbed = 1`、`Embed = 2`

## _3S.CoDeSys.OnlineUI

命名空间主题 `N__3S_CoDeSys_OnlineUI.htm`

### OnlineChangeOption

`public enum OnlineChangeOption`（`T__3S_CoDeSys_OnlineUI_OnlineChangeOption.htm`）

- 枚举值 `Never = 0`、`Try = 1`、`Force = 2`

## _3S.CoDeSys.PLCopenXML

命名空间主题 `N__3S_CoDeSys_PLCopenXML.htm`

### ConflictResolve

`public enum ConflictResolve`（`T__3S_CoDeSys_PLCopenXML_ConflictResolve.htm`）

- 枚举值 `Replace = 0`、`Copy = 1`、`Skip = 2`

## _3S.CoDeSys.ScriptEngine.BasicFunctionality

命名空间主题 `N__3S_CoDeSys_ScriptEngine_BasicFunctionality.htm`

### AlwaysUpdateVariablesMode

`public enum AlwaysUpdateVariablesMode`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_AlwaysUpdateVariablesMode.htm`）

- 枚举值 `Disabled = 0`、`OnlyIfUnused = 1`、`AlwaysInBusCycle = 2`

### DutType

`public enum DutType`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_DutType.htm`）

- 枚举值 `Structure = 1`、`Enumeration = 2`、`Alias = 3`、`Union = 4`、`EnumerationWithTextList = 5`

### IDeviceId

`public interface IDeviceId`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IDeviceId.htm`）

- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IDeviceId_id.htm`）
- `int type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IDeviceId_type.htm`）
- `string version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IDeviceId_version.htm`）

### IExportReporter

`public interface IExportReporter`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IExportReporter.htm`）

- `bool aborting { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IExportReporter_aborting.htm`）
- `void error( IExtendedObject<IScriptObject> obj, string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IExportReporter_error.htm`）
- `void nonexportable( IExtendedObject<IScriptObject> obj )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IExportReporter_nonexportable.htm`）
- `void warning( IExtendedObject<IScriptObject> obj, string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IExportReporter_warning.htm`）

### IImportReporter

`public interface IImportReporter`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter.htm`）

- `bool aborting { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_aborting.htm`）
- `void added( IExtendedObject<IScriptObject> obj )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_added.htm`）
- `void error( string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_error.htm`）
- `void replaced( IExtendedObject<IScriptObject> obj )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_replaced.htm`）
- `ConflictResolve resolve_conflict( IExtendedObject<IScriptObject> obj )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_resolve_conflict.htm`）
- `void skipped( string objectname )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_skipped.htm`）
- `void warning( string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IImportReporter_warning.htm`）

### ILibCategory

`public interface ILibCategory`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory.htm`）

- `string default_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_default_name.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_guid.htm`）
- `string localized_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_localized_name.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_name.htm`）
- `ILibCategory parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_parent.htm`）
- `Version version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibCategory_version.htm`）

### ILibManager

`public interface ILibManager`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager.htm`）

- `IList<Object> categories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_categories.htm`）
- `IList<Object> find_library( string display_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_find_library.htm`）
- `IList<Object> get_all_libraries( bool exclude_shadowed_libs = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_get_all_libraries_1.htm`）
- `IList<Object> get_all_libraries( ILibRepository repository )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_get_all_libraries.htm`）
- `ILibCategory get_category( Guid guid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_get_category.htm`）
- `string get_file_path( IManagedLib library )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_get_file_path.htm`）
- `IManagedLib get_library( string name, [OptionalAttribute] ILibRepository repository )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_get_library.htm`）
- `ILibRepository insert_repository( string rootfolder, string name, int index = -1 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_insert_repository.htm`）
- `IManagedLib install_library( string filepath, [OptionalAttribute] ILibRepository repository, bool overwrite = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_install_library.htm`）
- `void move_repository( ILibRepository repository, int new_index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_move_repository.htm`）
- `void remove_repository( ILibRepository repository, bool delete_on_disk = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_remove_repository.htm`）
- `IList<Object> repositories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_repositories.htm`）
- `IList<Object> top_level_categories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_top_level_categories.htm`）
- `void uninstall_library( ILibRepository repository, IManagedLib library )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_uninstall_library.htm`）
- `void update_repository( ILibRepository repository, [OptionalAttribute] string new_name, [OptionalAttribute] string new_location, bool copy_libraries = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibManager_update_repository.htm`）

### ILibRepository

`public interface ILibRepository`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibRepository.htm`）

- `bool editable { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibRepository_editable.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibRepository_name.htm`）
- `string root_folder { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ILibRepository_root_folder.htm`）

### ImageLinkType

`public enum ImageLinkType`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ImageLinkType.htm`）

- 枚举值 `Linked = 0`、`EmbeddedAndLinked = 1`、`Embedded = 2`

### IManagedLib

`public interface IManagedLib`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib.htm`）

- `IList<Object> categories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_categories.htm`）
- `string company { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_company.htm`）
- `string default_namespace { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_default_namespace.htm`）
- `IList<Object> dependencies { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_dependencies.htm`）
- `string displayname { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_displayname.htm`）
- `string title { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_title.htm`）
- `Version version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IManagedLib_version.htm`）

### IModuleId

`public interface IModuleId : IDeviceId`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IModuleId.htm`）

- `string module_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IModuleId_module_id.htm`）

### INativeExportReporter

`public interface INativeExportReporter`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeExportReporter.htm`）

- `void cancel( string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeExportReporter_cancel.htm`）
- `void skipped( string type_name, string serializable_value_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeExportReporter_skipped.htm`）
- `void warn( string message )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeExportReporter_warn.htm`）

### INativeImportHandler

`public interface INativeImportHandler`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeImportHandler.htm`）

- `NativeImportResolve conflict( string name, IExtendedObject<IScriptObject> existingObject, Guid newguid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeImportHandler_conflict.htm`）
- `void progress( string name, IExtendedObject<IScriptObject> pastedObject, Exception exception )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeImportHandler_progress.htm`）
- `void skipped( IList<Object> name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_INativeImportHandler_skipped.htm`）

### IScriptApplication

`public interface IScriptApplication : IScriptApplicationMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication.htm`）

- `void build()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_build.htm`）
- `void clean()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_clean.htm`）
- `void create_boot_application( string output_filename )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_create_boot_application.htm`）
- `void generate_code()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_generate_code.htm`）
- `bool is_active_application { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_is_active_application.htm`）
- `void rebuild()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication_rebuild.htm`）

### IScriptApplication2

`public interface IScriptApplication2 : IScriptApplication, IScriptApplicationMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication2.htm`）

- `void create_boot_application( string output_filename, bool update_compile_info = false, bool write_visu_files = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplication2_create_boot_application.htm`）

### IScriptApplicationComposerObjectMarker

`public interface IScriptApplicationComposerObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationComposerObjectMarker.htm`）

- `bool is_module_instance_object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationComposerObjectMarker_is_module_instance_object.htm`）
- `bool is_module_reference_object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationComposerObjectMarker_is_module_reference_object.htm`）

### IScriptApplicationComposerObjectMarker2

`public interface IScriptApplicationComposerObjectMarker2 : IScriptApplicationComposerObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationComposerObjectMarker2.htm`）

- `bool is_module_declaration_object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationComposerObjectMarker2_is_module_declaration_object.htm`）

### IScriptApplicationMarker

`public interface IScriptApplicationMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationMarker.htm`）

- `bool is_application { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptApplicationMarker_is_application.htm`）

### IScriptBuildProperties

`public interface IScriptBuildProperties`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties.htm`）

- `string compiler_defines { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_compiler_defines.htm`）
- `bool compiler_defines_is_valid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_compiler_defines_is_valid.htm`）
- `bool enable_system_call { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_enable_system_call.htm`）
- `bool enable_system_call_is_valid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_enable_system_call_is_valid.htm`）
- `bool exclude_from_build { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_exclude_from_build.htm`）
- `bool exclude_from_build_is_valid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_exclude_from_build_is_valid.htm`）
- `bool external { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_external.htm`）
- `bool external_is_valid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_external_is_valid.htm`）
- `bool link_always { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_link_always.htm`）
- `bool link_always_is_valid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptBuildProperties_link_always_is_valid.htm`）

### IScriptCommand

`public interface IScriptCommand`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommand.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommand_description.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommand_guid.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommand_name.htm`）
- `string[] tokens { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommand_tokens.htm`）

### IScriptCommandPermission

`public interface IScriptCommandPermission : IScriptPermission`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommandPermission.htm`）

- `Guid command_guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommandPermission_command_guid.htm`）

### IScriptCommands

`public interface IScriptCommands : IEnumerable<IScriptCommand>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommands.htm`）

- `IScriptCommand this[ Guid guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommands_Item.htm`）
- `IScriptCommand this[ params string[] tokens ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommands_Item_1.htm`）

### IScriptCommunicationSettings

`public interface IScriptCommunicationSettings`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings.htm`）

- `string device_address { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_device_address.htm`）
- `string device_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_device_name.htm`）
- `Guid gateway_guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_gateway_guid.htm`）
- `TimeSpan monitoring_interval { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_monitoring_interval.htm`）
- `int monitoring_interval_msec { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_monitoring_interval_msec.htm`）
- `bool prompt_at_login { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_prompt_at_login.htm`）
- `string scanned_device_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_device_name.htm`）
- `string scanned_ip_address_and_port { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_ip_address_and_port.htm`）
- `string scanned_target_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_target_id.htm`）
- `string scanned_target_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_target_name.htm`）
- `string scanned_target_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_target_type.htm`）
- `string scanned_target_vendor { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_target_vendor.htm`）
- `string scanned_target_version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_scanned_target_version.htm`）
- `bool secure_online_mode { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_secure_online_mode.htm`）
- `DeviceTrackingMode TrackingMode { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCommunicationSettings_TrackingMode.htm`）

### IScriptCompoundDataElement

`public interface IScriptCompoundDataElement : IList<IScriptDataElement>, ICollection<IScriptDataElement>, IEnumerable<IScriptDataElement>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCompoundDataElement.htm`）

- `bool contains( IScriptDataElement sub_element )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCompoundDataElement_contains.htm`）
- `bool contains( string stIdentifier )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCompoundDataElement_contains_1.htm`）
- `IScriptDataElement this[ string identifier ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptCompoundDataElement_Item.htm`）

### IScriptConnector

`public interface IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector.htm`）

- `int connector_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_connector_id.htm`）
- `ConnectorRole connector_role { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_connector_role.htm`）
- `IExtendedObject<IScriptObject> get_device_object()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_get_device_object.htm`）
- `IScriptDeviceParameterSet host_parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_host_parameters.htm`）
- `int host_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_host_path.htm`）
- `string interface { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_interface.htm`）
- `string interface_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_interface_name.htm`）
- `bool is_explicit { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_is_explicit.htm`）
- `int module_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector_module_type.htm`）

### IScriptConnector2

`public interface IScriptConnector2 : IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector2.htm`）

- `IList<Object> additional_interfaces { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptConnector2_additional_interfaces.htm`）

### IScriptDataElement

`public interface IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement.htm`）

- `long bit_size { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_bit_size.htm`）
- `bool can_access_online { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_can_access_online.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_description.htm`）
- `bool has_sub_elements { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_has_sub_elements.htm`）
- `string identifier { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_identifier.htm`）
- `bool is_enumeration { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_is_enumeration.htm`）
- `bool is_range_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_is_range_type.htm`）
- `bool is_union { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_is_union.htm`）
- `IScriptDeviceParameter parameter { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_parameter.htm`）
- `Object parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_parent.htm`）
- `string unit { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_unit.htm`）
- `string user_comment { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_user_comment.htm`）
- `string visible_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement_visible_name.htm`）

### IScriptDataElement2

`public interface IScriptDataElement2 : IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement2.htm`）

- `IScriptIoMapping io_mapping { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement2_io_mapping.htm`）
- `bool is_mappable_io { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDataElement2_is_mappable_io.htm`）

### IScriptDeviceCategory

`public interface IScriptDeviceCategory`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCategory.htm`）

- `int category_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCategory_category_id.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCategory_description.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCategory_name.htm`）
- `Guid parent_category { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCategory_parent_category.htm`）

### IScriptDeviceCollection

`public interface IScriptDeviceCollection : IEnumerable<IScriptDeviceDescription>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCollection.htm`）

- `int __len__()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCollection___len__.htm`）
- `IScriptDeviceCollection get_devices_of_vendor( string vendor )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCollection_get_devices_of_vendor.htm`）
- `IList<Object> vendors { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceCollection_vendors.htm`）

### IScriptDeviceConnector

`public interface IScriptDeviceConnector : IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnector.htm`）

- `IScriptDeviceConnectorSet parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnector_parent.htm`）

### IScriptDeviceConnector2

`public interface IScriptDeviceConnector2 : IScriptDeviceConnector, IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnector2.htm`）

- `bool io_always_mapping { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnector2_io_always_mapping.htm`）

### IScriptDeviceConnectorSet

`public interface IScriptDeviceConnectorSet : IList<IScriptDeviceConnector>, ICollection<IScriptDeviceConnector>, IEnumerable<IScriptDeviceConnector>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet.htm`）

- `IScriptDeviceConnector by_id( int id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_by_id.htm`）
- `bool contains( IScriptDeviceConnector element )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_contains.htm`）
- `bool contains( int id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_contains_1.htm`）
- `bool contains( string visible_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_contains_2.htm`）
- `IExtendedObject<IScriptObject> get_device_object()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_get_device_object.htm`）
- `IScriptDeviceConnector this[ string visible_name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceConnectorSet_Item.htm`）

### IScriptDeviceDescription

`public interface IScriptDeviceDescription`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceDescription.htm`）

- `IDeviceId device_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceDescription_device_id.htm`）
- `IScriptDeviceInfo device_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceDescription_device_info.htm`）

### IScriptDeviceFamily

`public interface IScriptDeviceFamily`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily_description.htm`）
- `int family_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily_family_id.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily_name.htm`）
- `string parent_family { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily_parent_family.htm`）
- `IList<Object> sub_families { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceFamily_sub_families.htm`）

### IScriptDeviceGroup

`public interface IScriptDeviceGroup`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup.htm`）

- `bool check_cyclic_membership( string new_group_member )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup_check_cyclic_membership.htm`）
- `DeviceUserManagementFlags flags { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup_flags.htm`）
- `IList<string> group_members { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup_group_members.htm`）
- `string name { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup_name.htm`）
- `IList<string> user_members { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroup_user_members.htm`）

### IScriptDeviceGroupList

`public interface IScriptDeviceGroupList : IEnumerable<IScriptDeviceGroup>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList.htm`）

- `[ObsoleteAttribute("The signature for this member is wrong, it should have been a method instead of a property. The implementationactually contains a correct method which will be found by the python binder.")] int __len__ { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList___len__.htm`）
- `IScriptDeviceGroup add( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_add.htm`）
- `void clear()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_clear.htm`）
- `DeviceUserManagementFlags flags { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_flags.htm`）
- `IScriptDeviceGroup this[ int index ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_Item.htm`）
- `IScriptDeviceGroup this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_Item_1.htm`）
- `bool remove( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceGroupList_remove.htm`）

### IScriptDeviceInfo

`public interface IScriptDeviceInfo`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo.htm`）

- `IList<Object> categories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_categories.htm`）
- `string custom { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_custom.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_description.htm`）
- `IList<Object> families { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_families.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_name.htm`）
- `string order_number { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_order_number.htm`）
- `string vendor { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceInfo_vendor.htm`）

### IScriptDeviceObject

`public interface IScriptDeviceObject : IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject.htm`）

- `void add( string name, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_add.htm`）
- `void add( string name, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_add_1.htm`）
- `void disable()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_disable.htm`）
- `void enable()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_enable.htm`）
- `string get_address()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_get_address.htm`）
- `IDeviceId get_device_identification()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_get_device_identification.htm`）
- `Guid get_gateway()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_get_gateway.htm`）
- `bool get_simulation_mode()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_get_simulation_mode.htm`）
- `void insert( string name, int index, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_insert.htm`）
- `void insert( string name, int index, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_insert_1.htm`）
- `bool is_enabled()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_is_enabled.htm`）
- `void plug( string name, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_plug.htm`）
- `void plug( string name, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_plug_1.htm`）
- `void set_gateway_and_address( Guid gateway, string address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_set_gateway_and_address.htm`）
- `void set_gateway_and_address( string stGateway, string address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_set_gateway_and_address_1.htm`）
- `void set_simulation_mode( bool simulation )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_set_simulation_mode.htm`）
- `void unplug()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_unplug.htm`）
- `void update( IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_update.htm`）
- `void update( int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject_update_1.htm`）

### IScriptDeviceObject2

`public interface IScriptDeviceObject2 : IScriptDeviceObject, IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject2.htm`）

- `string get_module_identification()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject2_get_module_identification.htm`）

### IScriptDeviceObject3

`public interface IScriptDeviceObject3 : IScriptDeviceObject2, IScriptDeviceObject, IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject3.htm`）

- `IList<string> allowed_interfaces_at( int index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject3_allowed_interfaces_at.htm`）
- `IScriptDeviceConnectorSet connectors { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject3_connectors.htm`）
- `IScriptDeviceParameterSet device_parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject3_device_parameters.htm`）

### IScriptDeviceObject4

`public interface IScriptDeviceObject4 : IScriptDeviceObject3, IScriptDeviceObject2, IScriptDeviceObject, IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4.htm`）

- `void export_io_mappings_as_csv( string file_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_export_io_mappings_as_csv.htm`）
- `IScriptCommunicationSettings get_device_communication_settings()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_get_device_communication_settings.htm`）
- `void import_io_mappings_from_csv( string file_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_import_io_mappings_from_csv.htm`）
- `void set_gateway_and_address( IScriptGateway gateway, string address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_address.htm`）
- `void set_gateway_and_device_name( Guid gateway_guid, string device_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_device_name_1.htm`）
- `void set_gateway_and_device_name( IScriptGateway gateway, string device_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_device_name.htm`）
- `void set_gateway_and_device_name( string gateway, string device_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_device_name_2.htm`）
- `void set_gateway_and_ip_address( Guid gateway_guid, IPAddress ip_address, ushort port = 11740 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_3.htm`）
- `void set_gateway_and_ip_address( Guid gateway_guid, string ip_address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_4.htm`）
- `void set_gateway_and_ip_address( Guid gateway_guid, string ip_address, ushort port )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_5.htm`）
- `void set_gateway_and_ip_address( IScriptGateway gateway, IPAddress ip_address, ushort port = 11740 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address.htm`）
- `void set_gateway_and_ip_address( IScriptGateway gateway, string ip_address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_1.htm`）
- `void set_gateway_and_ip_address( IScriptGateway gateway, string ip_address, ushort port )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_2.htm`）
- `void set_gateway_and_ip_address( string gateway, IPAddress ip_address, ushort port = 11740 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_6.htm`）
- `void set_gateway_and_ip_address( string gateway, string ip_address )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_7.htm`）
- `void set_gateway_and_ip_address( string gateway, string ip_address, ushort port )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject4_set_gateway_and_ip_address_8.htm`）

### IScriptDeviceObject5

`public interface IScriptDeviceObject5 : IScriptDeviceObject4, IScriptDeviceObject3, IScriptDeviceObject2, IScriptDeviceObject, IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject5.htm`）

- `IScriptDriverInfo driver_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObject5_driver_info.htm`）

### IScriptDeviceObjectMarker

`public interface IScriptDeviceObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObjectMarker.htm`）

- `bool is_device { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceObjectMarker_is_device.htm`）

### IScriptDeviceParameter

`public interface IScriptDeviceParameter : IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter.htm`）

- `ChannelType channel_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_channel_type.htm`）
- `DiagType diagnostic_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_diagnostic_type.htm`）
- `bool downloaded_with_ioconfig { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_downloaded_with_ioconfig.htm`）
- `IExtendedObject<IScriptObject> get_device_object()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_get_device_object.htm`）
- `long id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_id.htm`）
- `string iec_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_iec_type.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_name.htm`）
- `AccessRight offline_access_rights { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_offline_access_rights.htm`）
- `AccessRight online_access_rights { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_online_access_rights.htm`）
- `string param_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_param_type.htm`）
- `string section { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_section.htm`）
- `string type_string { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameter_type_string.htm`）

### IScriptDeviceParameterSet

`public interface IScriptDeviceParameterSet : IList<IScriptDeviceParameter>, ICollection<IScriptDeviceParameter>, IEnumerable<IScriptDeviceParameter>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet.htm`）

- `IScriptDeviceParameter by_id( long id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_by_id.htm`）
- `bool contains( IScriptDeviceParameter parameter )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_contains.htm`）
- `bool contains( long id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_contains_1.htm`）
- `bool contains( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_contains_2.htm`）
- `IExtendedObject<IScriptObject> get_device_object()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_get_device_object.htm`）
- `IScriptDeviceParameter this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_Item.htm`）
- `Object parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceParameterSet_parent.htm`）

### IScriptDeviceRepository

`public interface IScriptDeviceRepository`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository.htm`）

- `IDeviceId create_device_identification( int type, string id, string version )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_create_device_identification.htm`）
- `IModuleId create_module_identification( int type, string id, string version, string module_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_create_module_identification.htm`）
- `IScriptDeviceCollection get_all_devices()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_devices.htm`）
- `IScriptDeviceCollection get_all_devices( IDeviceId device_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_devices_1.htm`）
- `IScriptDeviceCollection get_all_devices( IDeviceId device_id, IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_devices_2.htm`）
- `IScriptDeviceCollection get_all_devices( IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_devices_3.htm`）
- `IList<Object> get_all_devices( string name, IScriptRepositorySource source = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_devices_4.htm`）
- `IList<Object> get_all_vendor_descriptions()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_vendor_descriptions.htm`）
- `IList<Object> get_all_vendor_descriptions( IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_all_vendor_descriptions_1.htm`）
- `IScriptDeviceDescription get_device( IDeviceId device_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_device.htm`）
- `IScriptDeviceCategory get_device_category( Guid category )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_device_category.htm`）
- `IScriptDeviceCategory get_device_category( int category_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_device_category_1.htm`）
- `IScriptDeviceFamily get_device_family( string family )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_device_family.htm`）
- `IScriptVendorDescription get_vendor_description( int vendor_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_get_vendor_description.htm`）
- `IDeviceId import_device( Stream stream, IScriptRepositorySource source, string source_path, bool save_device_cache = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_import_device.htm`）
- `IDeviceId import_device( string path, IScriptRepositorySource source, bool save_device_cache = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_import_device_1.htm`）
- `IScriptVendorDescription import_vendor_description( Stream stream, IScriptRepositorySource source, string source_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_import_vendor_description.htm`）
- `IScriptVendorDescription import_vendor_description( string path, IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_import_vendor_description_1.htm`）
- `void rebuild_device_cache()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_rebuild_device_cache.htm`）
- `void remove_device( IDeviceId device_id, IScriptRepositorySource source, bool save_device_cache = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_remove_device.htm`）
- `void remove_vendor_description( int vendor_id, IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_remove_vendor_description.htm`）
- `void save_device_cache()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_save_device_cache.htm`）
- `IScriptRepositorySourceList sources { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceRepository_sources.htm`）

### IScriptDeviceUser

`public interface IScriptDeviceUser`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUser.htm`）

- `DeviceUserManagementFlags flags { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUser_flags.htm`）
- `string name { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUser_name.htm`）
- `string password_hash { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUser_password_hash.htm`）
- `void set_password( string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUser_set_password.htm`）

### IScriptDeviceUserList

`public interface IScriptDeviceUserList : IEnumerable<IScriptDeviceUser>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList.htm`）

- `[ObsoleteAttribute("The signature for this member is wrong, it should have been a method instead of a property. The implementationactually contains a correct method which will be found by the python binder.")] int __len__ { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList___len__.htm`）
- `IScriptDeviceUser add( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_add.htm`）
- `void clear()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_clear.htm`）
- `DeviceUserManagementFlags flags { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_flags.htm`）
- `IScriptDeviceUser this[ int index ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_Item.htm`）
- `IScriptDeviceUser this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_Item_1.htm`）
- `bool remove( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserList_remove.htm`）

### IScriptDeviceUserManagement

`public interface IScriptDeviceUserManagement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement.htm`）

- `void download()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_download.htm`）
- `IScriptDeviceGroupList groups { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_groups.htm`）
- `void load( string xml_or_file_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_load.htm`）
- `void load( XmlElement element )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_load_1.htm`）
- `IScriptOnlineDevice online_device { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_online_device.htm`）
- `void reload_from_project()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_reload_from_project.htm`）
- `string save()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_save.htm`）
- `void save( string file_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_save_1.htm`）
- `void save( XmlWriter writer )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_save_2.htm`）
- `void store_to_project()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_store_to_project.htm`）
- `void upload()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_upload.htm`）
- `IScriptDeviceUserList users { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDeviceUserManagement_users.htm`）

### IScriptDirectoryInfo

`public interface IScriptDirectoryInfo`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo.htm`）

- `AdditionalDirInfo additional_dir_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_additional_dir_info.htm`）
- `DateTime creation_time { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_creation_time.htm`）
- `bool is_directory { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_is_directory.htm`）
- `bool is_file { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_is_file.htm`）
- `DateTime last_access_time { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_last_access_time.htm`）
- `DateTime last_modification_time { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_last_modification_time.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_name.htm`）
- `uint size { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDirectoryInfo_size.htm`）

### IScriptDriverInfo

`public interface IScriptDriverInfo`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo.htm`）

- `AlwaysUpdateVariablesMode always_update_variables { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_always_update_variables.htm`）
- `StopResetBehaviour behaviour_for_outputs_on_stop { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_behaviour_for_outputs_on_stop.htm`）
- `Guid bus_cycle_task_by_guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_bus_cycle_task_by_guid.htm`）
- `string bus_cycle_task_by_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_bus_cycle_task_by_name.htm`）
- `bool can_set_io_application { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_can_set_io_application.htm`）
- `bool enable_diagnosis { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_enable_diagnosis.htm`）
- `bool generate_force_variables { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_generate_force_variables.htm`）
- `Guid io_application { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_io_application.htm`）
- `void set_bus_cycle_task( Guid object_guid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_set_bus_cycle_task_1.htm`）
- `void set_bus_cycle_task( IExtendedObject<IScriptObject> task )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_set_bus_cycle_task.htm`）
- `void set_bus_cycle_task( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_set_bus_cycle_task_2.htm`）
- `void set_io_application( IExtendedObject<IScriptObject> application )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_set_io_application.htm`）
- `bool show_io_warnings_as_errors { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_show_io_warnings_as_errors.htm`）
- `bool update_ios_while_in_stop { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_update_ios_while_in_stop.htm`）
- `string user_program_for_stop_reset_behaviour { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptDriverInfo_user_program_for_stop_reset_behaviour.htm`）

### IScriptEnumerationDataElement

`public interface IScriptEnumerationDataElement : IScriptValueDataElement, IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement.htm`）

- `IEnumerable<IScriptEnumerationValue> allowed_values { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement_allowed_values.htm`）
- `IScriptEnumerationValue enum_value { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement_enum_value.htm`）
- `IScriptEnumerationValue read_online_enum_value( int nTimeout = 1000 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement_read_online_enum_value.htm`）
- `int value_index { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement_value_index.htm`）
- `void write_online_value( IScriptEnumerationValue value )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationDataElement_write_online_value.htm`）

### IScriptEnumerationValue

`public interface IScriptEnumerationValue`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_description.htm`）
- `string identifier { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_identifier.htm`）
- `int index { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_index.htm`）
- `IScriptEnumerationDataElement parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_parent.htm`）
- `string value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_value.htm`）
- `string visible_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptEnumerationValue_visible_name.htm`）

### IScriptExplicitConnectorObject

`public interface IScriptExplicitConnectorObject : IScriptExplicitConnectorObjectMarker, IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject.htm`）

- `void add( string name, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject_add.htm`）
- `void add( string name, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject_add_1.htm`）
- `IList<string> allowed_interfaces_at( int index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject_allowed_interfaces_at.htm`）
- `void insert( string name, int index, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject_insert.htm`）
- `void insert( string name, int index, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject_insert_1.htm`）

### IScriptExplicitConnectorObject2

`public interface IScriptExplicitConnectorObject2 : IScriptExplicitConnectorObject, IScriptExplicitConnectorObjectMarker, IScriptConnector`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject2.htm`）

- `void export_io_mappings_as_csv( string file_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject2_export_io_mappings_as_csv.htm`）
- `void import_io_mappings_from_csv( string file_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObject2_import_io_mappings_from_csv.htm`）

### IScriptExplicitConnectorObjectMarker

`public interface IScriptExplicitConnectorObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObjectMarker.htm`）

- `bool is_explicit_connector { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExplicitConnectorObjectMarker_is_explicit_connector.htm`）

### IScriptExternalFileObject

`public interface IScriptExternalFileObject : IScriptExternalFileObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject.htm`）

- `AutoUpdateMode auto_update_mode { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_auto_update_mode.htm`）
- `long calculate_checksum()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_calculate_checksum.htm`）
- `void change_modes( ReferenceMode reference_mode, AutoUpdateMode auto_update_mode = AutoUpdateMode.Never )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_change_modes.htm`）
- `string create_edit_path()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_create_edit_path.htm`）
- `string file_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_file_path.htm`）
- `byte[] get_data()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_get_data.htm`）
- `void get_data( Stream stream )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_get_data_1.htm`）
- `void get_data( string filename )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_get_data_2.htm`）
- `DateTime last_modification { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_last_modification.htm`）
- `long length { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_length.htm`）
- `ReferenceMode reference_mode { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_reference_mode.htm`）
- `void update()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObject_update.htm`）

### IScriptExternalFileObjectContainer

`public interface IScriptExternalFileObjectContainer : IScriptExternalFileObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObjectContainer.htm`）

- `IExtendedObject<IScriptObject> create_external_file_object( string file_path, string name = null, ReferenceMode reference_mode = ReferenceMode.Embed, AutoUpdateMode auto_update_mode = AutoUpdateMode.Never )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObjectContainer_create_external_file_object.htm`）

### IScriptExternalFileObjectMarker

`public interface IScriptExternalFileObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObjectMarker.htm`）

- `bool is_external_file_object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObjectMarker_is_external_file_object.htm`）
- `bool may_contain_external_file_objects { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptExternalFileObjectMarker_may_contain_external_file_objects.htm`）

### IScriptFactoryPermission

`public interface IScriptFactoryPermission : IScriptPermission`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptFactoryPermission.htm`）

- `Guid factory_guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptFactoryPermission_factory_guid.htm`）

### IScriptGateway

`public interface IScriptGateway`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway.htm`）

- `Object config_params { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_config_params.htm`）
- `string find_address_by_ip( IPAddress address, ushort port = 11740 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_find_address_by_ip.htm`）
- `string find_address_by_ip( string ip_or_name, ushort port = 11740 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_find_address_by_ip_1.htm`）
- `IScriptGatewayDriver gateway_driver { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_gateway_driver.htm`）
- `IEnumerable<IScriptScanTargetDescription> get_cached_network_scan_result()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_get_cached_network_scan_result.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_guid.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_name.htm`）
- `IEnumerable<IScriptScanTargetDescription> perform_network_scan()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateway_perform_network_scan.htm`）

### IScriptGatewayDriver

`public interface IScriptGatewayDriver`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDriver.htm`）

- `IScriptGatewayParameterDescriptions gateway_parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDriver_gateway_parameters.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDriver_guid.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDriver_name.htm`）

### IScriptGatewayDrivers

`public interface IScriptGatewayDrivers : IEnumerable<IScriptGatewayDriver>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDrivers.htm`）

- `IScriptGatewayDriver default_driver { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDrivers_default_driver.htm`）
- `IEnumerable<IScriptGatewayDriver> find_with_name( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDrivers_find_with_name.htm`）
- `IScriptGatewayDriver this[ Guid guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDrivers_Item.htm`）
- `IScriptGatewayDriver this[ string name_or_guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayDrivers_Item_1.htm`）

### IScriptGatewayParameterDescription

`public interface IScriptGatewayParameterDescription`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription.htm`）

- `Object default_value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_default_value.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_description.htm`）
- `long id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_id.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_name.htm`）
- `ParamType parameter_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_parameter_type.htm`）
- `void validate( Object value )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescription_validate.htm`）

### IScriptGatewayParameterDescriptions

`public interface IScriptGatewayParameterDescriptions : IEnumerable<IScriptGatewayParameterDescription>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescriptions.htm`）

- `IScriptGatewayParameterDescription this[ long id ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescriptions_Item.htm`）
- `IScriptGatewayParameterDescription this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGatewayParameterDescriptions_Item_1.htm`）

### IScriptGateways

`public interface IScriptGateways : IEnumerable<IScriptGateway>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways.htm`）

- `IScriptGateway add_new_gateway( string name, IDictionary<Object, Object> parameters, IScriptGatewayDriver driver = null, Nullable<Guid> gateway_guid = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_add_new_gateway.htm`）
- `Object convert_gateway_parameter( Object parameter, ParamType paramType )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_convert_gateway_parameter.htm`）
- `IEnumerable<IScriptGateway> find_with_name( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_find_with_name.htm`）
- `IScriptGateway this[ Guid guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_Item.htm`）
- `IScriptGateway this[ string name_or_guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_Item_1.htm`）
- `void remove_gateway( Guid guid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_remove_gateway_1.htm`）
- `void remove_gateway( IScriptGateway gateway )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGateways_remove_gateway.htm`）

### IScriptGroup

`public interface IScriptGroup : IScriptUserOrGroup`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup.htm`）

- `void add_member( IScriptUserOrGroup member )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_add_member.htm`）
- `IList<Object> get_group_members()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_get_group_members.htm`）
- `IList<Object> get_user_members( bool recursive )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_get_user_members.htm`）
- `IScriptGroupList grouplist { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_grouplist.htm`）
- `bool has_member( IScriptUserOrGroup member )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_has_member.htm`）
- `bool is_everyone_group { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_is_everyone_group.htm`）
- `bool is_owner_group { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_is_owner_group.htm`）
- `void remove()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_remove.htm`）
- `void remove_member( IScriptUserOrGroup member )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_remove_member.htm`）
- `void rename( string newname )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroup_rename.htm`）

### IScriptGroupList

`public interface IScriptGroupList : IEnumerable<IScriptGroup>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList.htm`）

- `IScriptGroup create( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_create.htm`）
- `IScriptGroup everyone_group { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_everyone_group.htm`）
- `IScriptGroup this[ Guid id ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_Item.htm`）
- `IScriptGroup this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_Item_1.htm`）
- `IScriptGroup owner_group { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_owner_group.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_project.htm`）
- `IScriptUserManagement user_management { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptGroupList_user_management.htm`）

### IScriptIecLanguageMemberContainer

`public interface IScriptIecLanguageMemberContainer`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageMemberContainer.htm`）

- `IExtendedObject<IScriptObject> create_action( string name, Nullable<Guid> language = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageMemberContainer_create_action.htm`）
- `IExtendedObject<IScriptObject> create_method( string name, string return_type = null, Nullable<Guid> language = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageMemberContainer_create_method.htm`）
- `IExtendedObject<IScriptObject> create_property( string name, string return_type = "int", Nullable<Guid> language = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageMemberContainer_create_property.htm`）
- `IExtendedObject<IScriptObject> create_transition( string name, Nullable<Guid> language = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageMemberContainer_create_transition.htm`）

### IScriptIecLanguageObjectContainer

`public interface IScriptIecLanguageObjectContainer`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageObjectContainer.htm`）

- `IExtendedObject<IScriptObject> create_dut( string name, DutType type = DutType.Structure, string baseType = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageObjectContainer_create_dut.htm`）
- `IExtendedObject<IScriptObject> create_gvl( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageObjectContainer_create_gvl.htm`）
- `IExtendedObject<IScriptObject> create_interface( string name, string baseInterfaces = "__System.IQueryInterface" )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageObjectContainer_create_interface.htm`）
- `IExtendedObject<IScriptObject> create_pou( string name, PouType type = PouType.FunctionBlock, Nullable<Guid> language = null, string return_type = null, string base_type = null, string interfaces = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIecLanguageObjectContainer_create_pou.htm`）

### IScriptImagePoolItem

`public interface IScriptImagePoolItem`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItem.htm`）

- `string filepath { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItem_filepath.htm`）
- `string id { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItem_id.htm`）
- `ImageLinkType linktype { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItem_linktype.htm`）
- `AutoUpdateMode updatemode { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItem_updatemode.htm`）

### IScriptImagePoolItems

`public interface IScriptImagePoolItems : IEnumerable<IScriptImagePoolItem>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems.htm`）

- `int __len__()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems___len__.htm`）
- `IScriptImagePoolItem add( string id, string path, ImageLinkType linktype, [OptionalAttribute] AutoUpdateMode updateMode )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems_add.htm`）
- `IScriptImagePoolItem this[ int index ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems_Item.htm`）
- `IScriptImagePoolItem this[ string id ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems_Item_1.htm`）
- `void move( int indexSrc, int indexDst )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems_move.htm`）
- `void remove( string id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolItems_remove.htm`）

### IScriptImagePoolMarker

`public interface IScriptImagePoolMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolMarker.htm`）

- `bool is_imagepool { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolMarker_is_imagepool.htm`）

### IScriptImagePoolObject

`public interface IScriptImagePoolObject : IScriptImagePoolMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObject.htm`）

- `bool download_only_used_images { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObject_download_only_used_images.htm`）
- `bool imagepool_is_internal { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObject_imagepool_is_internal.htm`）
- `IScriptImagePoolItems images { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObject_images.htm`）
- `string symboltextlist { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObject_symboltextlist.htm`）

### IScriptImagePoolObjectContainer

`public interface IScriptImagePoolObjectContainer`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObjectContainer.htm`）

- `IExtendedObject<IScriptObject> create_imagepool( [OptionalAttribute] string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObjectContainer_create_imagepool.htm`）
- `IExtendedObject<IScriptObject> get_global_imagepool()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObjectContainer_get_global_imagepool.htm`）
- `bool has_global_imagepool { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImagePoolObjectContainer_has_global_imagepool.htm`）

### IScriptImplementationLanguages

`public interface IScriptImplementationLanguages`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages.htm`）

- `Guid cfc { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_cfc.htm`）
- `Guid fbd { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_fbd.htm`）
- `Guid instruction_list { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_instruction_list.htm`）
- `Guid ladder { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_ladder.htm`）
- `Guid page_oriented_cfc { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_page_oriented_cfc.htm`）
- `Guid sfc { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_sfc.htm`）
- `Guid st { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_st.htm`）
- `Guid uml_statechart { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptImplementationLanguages_uml_statechart.htm`）

### IScriptIoMapping

`public interface IScriptIoMapping : IScriptIoVariableMapping`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoMapping.htm`）

- `bool automatic_iec_address { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoMapping_automatic_iec_address.htm`）
- `string manual_iec_address { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoMapping_manual_iec_address.htm`）

### IScriptIoVariableMapping

`public interface IScriptIoVariableMapping`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping.htm`）

- `string default_variable { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping_default_variable.htm`）
- `long Id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping_Id.htm`）
- `bool mapping_creates_variable { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping_mapping_creates_variable.htm`）
- `bool maps_to_existing_variable { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping_maps_to_existing_variable.htm`）
- `string variable { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptIoVariableMapping_variable.htm`）

### IScriptLibManObject

`public interface IScriptLibManObject : IScriptLibManObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject.htm`）

- `void add_library( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject_add_library.htm`）
- `void add_placeholder( string name, string default_resolution )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject_add_placeholder.htm`）
- `IList<string> get_libraries( [OptionalAttribute] bool recursive )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject_get_libraries.htm`）
- `void remove_library( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject_remove_library.htm`）

### IScriptLibManObject2

`public interface IScriptLibManObject2 : IScriptLibManObject, IScriptLibManObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject2.htm`）

- `void add_library( IManagedLib library )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject2_add_library.htm`）
- `void add_placeholder( string name, IManagedLib default_resolution )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject2_add_placeholder.htm`）
- `IScriptLibraryReferences references { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObject2_references.htm`）

### IScriptLibManObjectContainer

`public interface IScriptLibManObjectContainer`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObjectContainer.htm`）

- `IExtendedObject<IScriptObject> get_library_manager()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObjectContainer_get_library_manager.htm`）
- `bool has_library_manager { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObjectContainer_has_library_manager.htm`）

### IScriptLibManObjectMarker

`public interface IScriptLibManObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObjectMarker.htm`）

- `bool is_libman { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibManObjectMarker_is_libman.htm`）

### IScriptLibraryParameters

`public interface IScriptLibraryParameters : IEnumerable<string>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryParameters.htm`）

- `int __len__()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryParameters___len__.htm`）
- `string this[ string name ] { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryParameters_Item.htm`）

### IScriptLibraryReference

`public interface IScriptLibraryReference`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference.htm`）

- `IList<IScriptLibraryReference> get_dependencies()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_get_dependencies.htm`）
- `bool hide_when_referenced_as_depencency { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_hide_when_referenced_as_depencency.htm`）
- `long id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_id.htm`）
- `bool is_managed { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_is_managed.htm`）
- `bool is_placeholder { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_is_placeholder.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_name.htm`）
- `string namespace { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_namespace.htm`）
- `bool optional { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_optional.htm`）
- `IScriptLibraryParameters parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_parameters.htm`）
- `bool publish_symbols_in_container { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_publish_symbols_in_container.htm`）
- `bool qualified_only { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_qualified_only.htm`）
- `bool system_library { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReference_system_library.htm`）

### IScriptLibraryReferences

`public interface IScriptLibraryReferences : IEnumerable<IScriptLibraryReference>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReferences.htm`）

- `int __len__()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReferences___len__.htm`）
- `IScriptLibraryReference this[ long id ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReferences_Item.htm`）
- `IScriptLibraryReference this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptLibraryReferences_Item_1.htm`）

### IScriptManagedLibraryReference

`public interface IScriptManagedLibraryReference : IScriptLibraryReference`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptManagedLibraryReference.htm`）

- `IManagedLib managed_library { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptManagedLibraryReference_managed_library.htm`）

### IScriptMappableDeviceParameterSet

`public interface IScriptMappableDeviceParameterSet : IScriptDeviceParameterSet, IList<IScriptDeviceParameter>, ICollection<IScriptDeviceParameter>, IEnumerable<IScriptDeviceParameter>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMappableDeviceParameterSet.htm`）

- `bool io_always_mapping { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMappableDeviceParameterSet_io_always_mapping.htm`）

### IScriptMessage

`public interface IScriptMessage`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage.htm`）

- `void call_details_handler()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_call_details_handler.htm`）
- `Color FontColor { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_FontColor.htm`）
- `bool has_details_handler { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_has_details_handler.htm`）
- `Icon icon { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_icon.htm`）
- `short length { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_length.htm`）
- `Nullable<uint> number { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_number.htm`）
- `IExtendedObject<IScriptObject> object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_object.htm`）
- `long position { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_position.htm`）
- `short position_offset { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_position_offset.htm`）
- `string position_text { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_position_text.htm`）
- `string prefix { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_prefix.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_project.htm`）
- `Severity severity { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_severity.htm`）
- `string text { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptMessage_text.htm`）

### IScriptModule

`public interface IScriptModule : IEquatable<IScriptModule>, IEquatable<IExtendedObject<IScriptModule>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule.htm`）

- `IScriptModuleIECDecl iec_declaration { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_iec_declaration.htm`）
- `IList<IScriptModuleInstRef> inst_refs { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_inst_refs.htm`）
- `IList<IScriptModuleIo> ios { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_ios.htm`）
- `bool is_param_page_disabled { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_is_param_page_disabled.htm`）
- `bool is_toplevel_page_disabled { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_is_toplevel_page_disabled.htm`）
- `IScriptModuleMetaData meta_data { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_meta_data.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_name.htm`）
- `IList<IScriptModuleParameter> parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_parameters.htm`）
- `IList<IScriptModuleProxy> proxies { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_proxies.htm`）
- `string qualified_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_qualified_name.htm`）
- `IList<IScriptModuleSlot> slots { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_slots.htm`）
- `IScriptModuleToplevelInfo toplevel_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_toplevel_info.htm`）
- `IList<IScriptModuleVarArray> var_arrays { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule_var_arrays.htm`）

### IScriptModule2

`public interface IScriptModule2 : IScriptModule, IEquatable<IScriptModule>, IEquatable<IExtendedObject<IScriptModule>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule2.htm`）

- `IScriptModuleAlarmGeneratorData alarm_generator_data { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule2_alarm_generator_data.htm`）
- `IScriptModuleDeviceGeneratorData device_generator_data { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModule2_device_generator_data.htm`）

### IScriptModuleAlarmGeneratorData

`public interface IScriptModuleAlarmGeneratorData : IEquatable<IScriptModuleAlarmGeneratorData>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleAlarmGeneratorData.htm`）

- `IList<IScriptModuleSetAlarm> set_alarms { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleAlarmGeneratorData_set_alarms.htm`）

### IScriptModuleCustomTaskInfo

`public interface IScriptModuleCustomTaskInfo : IEquatable<IScriptModuleCustomTaskInfo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo.htm`）

- `int interval { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo_interval.htm`）
- `bool is_shared { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo_is_shared.htm`）
- `bool is_update_ios { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo_is_update_ios.htm`）
- `string method_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo_method_name.htm`）
- `int priority { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleCustomTaskInfo_priority.htm`）

### IScriptModuleDeclaration

`public interface IScriptModuleDeclaration : IScriptApplicationComposerObjectMarker2, IScriptApplicationComposerObjectMarker, IEquatable<IScriptModuleDeclaration>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeclaration.htm`）

- `string decltext { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeclaration_decltext.htm`）

### IScriptModuleDeviceGeneratorData

`public interface IScriptModuleDeviceGeneratorData : IEquatable<IScriptModuleDeviceGeneratorData>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeviceGeneratorData.htm`）

- `IList<IScriptModuleGeneratedDeviceParameter> generated_device_parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeviceGeneratorData_generated_device_parameters.htm`）
- `IList<IScriptModuleGeneratedDevice> generated_devices { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeviceGeneratorData_generated_devices.htm`）
- `IList<IScriptModuleGeneratedInstRef> generated_inst_refs { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeviceGeneratorData_generated_inst_refs.htm`）
- `IList<IScriptModuleGeneratedIO> generated_ios { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleDeviceGeneratorData_generated_ios.htm`）

### IScriptModuleGeneratedDevice

`public interface IScriptModuleGeneratedDevice : IEquatable<IScriptModuleGeneratedDevice>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice.htm`）

- `string device_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_device_id.htm`）
- `string device_identification_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_device_identification_id.htm`）
- `string device_module_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_device_module_id.htm`）
- `string device_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_device_type.htm`）
- `string device_version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_device_version.htm`）
- `int flexible_wildcard_maximum { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_flexible_wildcard_maximum.htm`）
- `string parent_device_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_parent_device_id.htm`）
- `string wildcard_description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_wildcard_description.htm`）
- `string wildcard_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDevice_wildcard_type.htm`）

### IScriptModuleGeneratedDeviceParameter

`public interface IScriptModuleGeneratedDeviceParameter : IEquatable<IScriptModuleGeneratedDeviceParameter>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter.htm`）

- `string add_parameter_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_add_parameter_name.htm`）
- `string add_parameter_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_add_parameter_type.htm`）
- `string connected_connector_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_connected_connector_id.htm`）
- `string connected_element_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_connected_element_path.htm`）
- `string connected_parameter_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_connected_parameter_id.htm`）
- `string internal_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_internal_id.htm`）
- `string set_parameter_value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_set_parameter_value.htm`）
- `string target_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedDeviceParameter_target_id.htm`）

### IScriptModuleGeneratedInstRef

`public interface IScriptModuleGeneratedInstRef : IEquatable<IScriptModuleGeneratedInstRef>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedInstRef.htm`）

- `string demanded_description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedInstRef_demanded_description.htm`）
- `IList<string> demanded_properties { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedInstRef_demanded_properties.htm`）
- `string inst_ref_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedInstRef_inst_ref_id.htm`）
- `string parent_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedInstRef_parent_id.htm`）

### IScriptModuleGeneratedIO

`public interface IScriptModuleGeneratedIO : IEquatable<IScriptModuleGeneratedIO>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO.htm`）

- `string connected_connector_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_connected_connector_id.htm`）
- `string connected_element_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_connected_element_path.htm`）
- `string connected_parameter_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_connected_parameter_id.htm`）
- `string demanded_description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_demanded_description.htm`）
- `IList<string> demanded_properties { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_demanded_properties.htm`）
- `string io_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_io_id.htm`）
- `string parent_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleGeneratedIO_parent_id.htm`）

### IScriptModuleIECDecl

`public interface IScriptModuleIECDecl : IEquatable<IScriptModuleIECDecl>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl.htm`）

- `bool is_fb { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_fb.htm`）
- `bool is_interface { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_interface.htm`）
- `bool is_method { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_method.htm`）
- `bool is_other { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_other.htm`）
- `bool is_struct { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_struct.htm`）
- `bool is_union { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_is_union.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIECDecl_name.htm`）

### IScriptModuleInstanceObject

`public interface IScriptModuleInstanceObject : IScriptApplicationComposerObjectMarker, IEquatable<IScriptModuleInstanceObject>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject.htm`）

- `IList<IScriptModuleInstRefInstance> inst_refs { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_inst_refs.htm`）
- `IList<IScriptModuleIoInstance> ios { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_ios.htm`）
- `bool is_submodule { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_is_submodule.htm`）
- `IExtendedObject<IScriptModule> module { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_module.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_name.htm`）
- `IList<IScriptModuleParameterInstance> parameters { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_parameters.htm`）
- `IExtendedObject<IScriptObject> parent_instance { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_parent_instance.htm`）
- `IScriptModuleSlotInstance parent_slot { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_parent_slot.htm`）
- `IList<IScriptModuleSlotInstance> slots { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_slots.htm`）
- `IScriptModuleToplevelInfoInstance toplevel_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject_toplevel_info.htm`）

### IScriptModuleInstanceObject2

`public interface IScriptModuleInstanceObject2 : IScriptModuleInstanceObject, IScriptApplicationComposerObjectMarker, IEquatable<IScriptModuleInstanceObject>, IScriptApplicationComposerObjectMarker2`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstanceObject2.htm`）

### IScriptModuleInstRef

`public interface IScriptModuleInstRef : IEquatable<IScriptModuleInstRef>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef.htm`）

- `string array_size_var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_array_size_var_path.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_description.htm`）
- `IList<string> get_connected_instances()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_get_connected_instances.htm`）
- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_id.htm`）
- `bool is_interface_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_is_interface_type.htm`）
- `bool is_multi { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_is_multi.htm`）
- `bool is_single { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_is_single.htm`）
- `int max_connections { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_max_connections.htm`）
- `int min_connections { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_min_connections.htm`）
- `string type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_type.htm`）
- `string var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRef_var_path.htm`）

### IScriptModuleInstRefInstance

`public interface IScriptModuleInstRefInstance : IScriptModuleInstRef, IEquatable<IScriptModuleInstRef>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRefInstance.htm`）

- `void set_connected_instances( IList<string> listInstances )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleInstRefInstance_set_connected_instances.htm`）

### IScriptModuleIo

`public interface IScriptModuleIo : IEquatable<IScriptModuleIo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_description.htm`）
- `string get_display_mapping()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_get_display_mapping.htm`）
- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_id.htm`）
- `bool is_input { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_is_input.htm`）
- `bool is_output { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_is_output.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_name.htm`）
- `string type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_type.htm`）
- `string var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIo_var_path.htm`）

### IScriptModuleIoInstance

`public interface IScriptModuleIoInstance : IScriptModuleIo, IEquatable<IScriptModuleIo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance.htm`）

- `void set_direct_mapping( IScriptModuleIoInstance other )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance_set_direct_mapping.htm`）
- `void set_expression_mapping( string expression )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance_set_expression_mapping.htm`）
- `void set_io_channel_mapping( string channel )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance_set_io_channel_mapping.htm`）
- `void set_missing_mapping()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance_set_missing_mapping.htm`）
- `void set_void_mapping()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleIoInstance_set_void_mapping.htm`）

### IScriptModuleMetaData

`public interface IScriptModuleMetaData : IEquatable<IScriptModuleMetaData>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleMetaData.htm`）

- `string category { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleMetaData_category.htm`）
- `string default_inst_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleMetaData_default_inst_name.htm`）
- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleMetaData_description.htm`）
- `string inst_prefix { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleMetaData_inst_prefix.htm`）

### IScriptModuleParameter

`public interface IScriptModuleParameter : IEquatable<IScriptModuleParameter>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_description.htm`）
- `string get_value()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_get_value.htm`）
- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_id.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_name.htm`）
- `string type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_type.htm`）
- `string var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter_var_path.htm`）

### IScriptModuleParameter2

`public interface IScriptModuleParameter2 : IScriptModuleParameter, IEquatable<IScriptModuleParameter>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter2.htm`）

- `string maximum { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter2_maximum.htm`）
- `string minimum { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameter2_minimum.htm`）

### IScriptModuleParameterInstance

`public interface IScriptModuleParameterInstance : IScriptModuleParameter, IEquatable<IScriptModuleParameter>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameterInstance.htm`）

- `void set_value( string value )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleParameterInstance_set_value.htm`）

### IScriptModuleProxy

`public interface IScriptModuleProxy : IEquatable<IScriptModuleProxy>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleProxy.htm`）

- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleProxy_id.htm`）
- `IScriptModuleIECDecl iec_declaration { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleProxy_iec_declaration.htm`）

### IScriptModuleReferenceObject

`public interface IScriptModuleReferenceObject : IScriptApplicationComposerObjectMarker, IEquatable<IScriptModuleReferenceObject>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleReferenceObject.htm`）

- `IExtendedObject<IScriptObject> target { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleReferenceObject_target.htm`）
- `string target_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleReferenceObject_target_path.htm`）

### IScriptModuleReferenceObject2

`public interface IScriptModuleReferenceObject2 : IScriptModuleReferenceObject, IScriptApplicationComposerObjectMarker, IEquatable<IScriptModuleReferenceObject>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleReferenceObject2.htm`）

### IScriptModuleRepository

`public interface IScriptModuleRepository`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository.htm`）

- `IExtendedObject<IScriptObject> add_reference_instance( IExtendedObject<IScriptObject> scriptObj, IScriptModuleSlotInstance scriptSlot, int index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_add_reference_instance.htm`）
- `IExtendedObject<IScriptObject> add_submodule_instance( string stInstanceName, IExtendedObject<IScriptModule> scriptMd, IScriptModuleSlotInstance scriptSlot, int index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_add_submodule_instance.htm`）
- `IExtendedObject<IScriptObject> add_toplevel_instance( string stInstanceName, IExtendedObject<IScriptModule> scriptMd )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_add_toplevel_instance.htm`）
- `IExtendedObject<IScriptModule> find_module( string stQualifiedName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_find_module.htm`）
- `IList<IExtendedObject<IScriptObject>> get_all_instances()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_get_all_instances.htm`）
- `IList<IExtendedObject<IScriptModule>> get_all_modules()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_get_all_modules.htm`）
- `IList<IExtendedObject<IScriptModule>> get_compatible_modules( IScriptModuleSlot slot )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_get_compatible_modules.htm`）
- `IList<IExtendedObject<IScriptObject>> get_toplevel_instances()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_get_toplevel_instances.htm`）
- `IList<IExtendedObject<IScriptModule>> get_toplevel_modules()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository_get_toplevel_modules.htm`）

### IScriptModuleRepository2

`public interface IScriptModuleRepository2 : IScriptModuleRepository`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository2.htm`）

- `bool load_wildcard_setting( string stFileName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository2_load_wildcard_setting.htm`）
- `bool set_generator( string stGenGuid, bool bEnable )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository2_set_generator.htm`）

### IScriptModuleRepository3

`public interface IScriptModuleRepository3 : IScriptModuleRepository2, IScriptModuleRepository`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository3.htm`）

- `IExtendedObject<IScriptObject> create_module_declaration_object( string stDeclObjectName, string stDeclObjectText )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleRepository3_create_module_declaration_object.htm`）

### IScriptModuleSetAlarm

`public interface IScriptModuleSetAlarm : IEquatable<IScriptModuleSetAlarm>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm.htm`）

- `string alarm_class { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_alarm_class.htm`）
- `string alarm_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_alarm_id.htm`）
- `string comparer { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_comparer.htm`）
- `string deactivation { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_deactivation.htm`）
- `string expression { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_expression.htm`）
- `string higher_prio_alarm_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_higher_prio_alarm_id.htm`）
- `double hysteresis { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_hysteresis.htm`）
- `bool include_limit_1 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_include_limit_1.htm`）
- `bool include_limit_2 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_include_limit_2.htm`）
- `bool inside_range { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_inside_range.htm`）
- `string latch_var_1 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_latch_var_1.htm`）
- `string latch_var_2 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_latch_var_2.htm`）
- `string limit_expression_1 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_limit_expression_1.htm`）
- `string limit_expression_2 { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_limit_expression_2.htm`）
- `string message { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_message.htm`）
- `string module_call_flags { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_module_call_flags.htm`）
- `string pending_time { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSetAlarm_pending_time.htm`）

### IScriptModuleSlot

`public interface IScriptModuleSlot : IEquatable<IScriptModuleSlot>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot.htm`）

- `string default_inst_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_default_inst_name.htm`）
- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_id.htm`）
- `string inst_prefix { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_inst_prefix.htm`）
- `bool is_multi { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_is_multi.htm`）
- `bool is_reference_slot { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_is_reference_slot.htm`）
- `bool is_single { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_is_single.htm`）
- `bool is_submodule_slot { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_is_submodule_slot.htm`）
- `int max_connections { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_max_connections.htm`）
- `int min_connections { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_min_connections.htm`）
- `IList<string> pragmas { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_pragmas.htm`）
- `string role { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_role.htm`）
- `string type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_type.htm`）
- `string var_array_size_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_var_array_size_path.htm`）
- `string var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlot_var_path.htm`）

### IScriptModuleSlotInstance

`public interface IScriptModuleSlotInstance : IScriptModuleSlot, IEquatable<IScriptModuleSlot>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlotInstance.htm`）

- `IList<IExtendedObject<IScriptObject>> connected_ref_modules { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlotInstance_connected_ref_modules.htm`）
- `IList<IExtendedObject<IScriptObject>> connected_sub_modules { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleSlotInstance_connected_sub_modules.htm`）

### IScriptModuleStdTaskInfo

`public interface IScriptModuleStdTaskInfo : IEquatable<IScriptModuleStdTaskInfo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo_description.htm`）
- `bool is_create_if_missing { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo_is_create_if_missing.htm`）
- `bool is_readonly { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo_is_readonly.htm`）
- `bool is_update_ios { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo_is_update_ios.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleStdTaskInfo_name.htm`）

### IScriptModuleToplevelInfo

`public interface IScriptModuleToplevelInfo : IEquatable<IScriptModuleToplevelInfo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo.htm`）

- `IList<IScriptModuleCustomTaskInfo> custom_tasks { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_custom_tasks.htm`）
- `string get_home()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_get_home.htm`）
- `IScriptModuleStdTaskInfo get_standard_task_high()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_get_standard_task_high.htm`）
- `IScriptModuleStdTaskInfo get_standard_task_low()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_get_standard_task_low.htm`）
- `IScriptModuleStdTaskInfo get_standard_task_medium()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_get_standard_task_medium.htm`）
- `string gvl_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_gvl_name.htm`）
- `IList<string> pragmas { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfo_pragmas.htm`）

### IScriptModuleToplevelInfoInstance

`public interface IScriptModuleToplevelInfoInstance : IScriptModuleToplevelInfo, IEquatable<IScriptModuleToplevelInfo>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfoInstance.htm`）

- `void set_home( string stHome )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfoInstance_set_home.htm`）
- `void set_standard_task_high( string stTaskName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfoInstance_set_standard_task_high.htm`）
- `void set_standard_task_low( string stTaskName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfoInstance_set_standard_task_low.htm`）
- `void set_standard_task_medium( string stTaskName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleToplevelInfoInstance_set_standard_task_medium.htm`）

### IScriptModuleVarArray

`public interface IScriptModuleVarArray : IEquatable<IScriptModuleVarArray>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray.htm`）

- `string array_size_var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_array_size_var_path.htm`）
- `string id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_id.htm`）
- `string instance_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_instance_name.htm`）
- `IList<string> pragmas { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_pragmas.htm`）
- `string type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_type.htm`）
- `string var_path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptModuleVarArray_var_path.htm`）

### IScriptObject

`public interface IScriptObject : IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject.htm`）

- `IList<Guid> embedded_object_types { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_embedded_object_types.htm`）
- `string export_xml( IExportReporter reporter, [OptionalAttribute] string path, [OptionalAttribute] bool recursive )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_export_xml.htm`）
- `string get_name( [OptionalAttribute] bool resolve_localized_display_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_get_name.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_guid.htm`）
- `void import_xml( IImportReporter reporter, string dataOrPath )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_import_xml.htm`）
- `int index { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_index.htm`）
- `bool is_folder { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_is_folder.htm`）
- `void move( IExtendedObject<IScriptObject> new_parent, int new_index = -1 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_move.htm`）
- `void move( IExtendedObject<IScriptProject> new_parent, int new_index = -1 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_move_1.htm`）
- `Object parent { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_parent.htm`）
- `void remove()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_remove.htm`）
- `void rename( string stNewName )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_rename.htm`）
- `Guid type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject_type.htm`）

### IScriptObject2

`public interface IScriptObject2 : IScriptObject, IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2.htm`）

- `void export_native( string destination, bool recursive, string profile_name, INativeExportReporter reporter )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2_export_native.htm`）
- `string export_xml( IExportReporter reporter, string path, bool recursive, bool export_folder_structure )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2_export_xml.htm`）
- `NativeImportResult import_native( IEnumerable<string> filenames, NativeImportFilter filter, INativeImportHandler handler )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2_import_native.htm`）
- `NativeImportResult import_native( string filename, NativeImportFilter filter, INativeImportHandler handler )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2_import_native_1.htm`）
- `void import_xml( IImportReporter reporter, string dataOrPath, bool import_folder_structure )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject2_import_xml.htm`）

### IScriptObject3

`public interface IScriptObject3 : IScriptObject2, IScriptObject, IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject3.htm`）

- `void create_folder( string foldername )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject3_create_folder.htm`）

### IScriptObject4

`public interface IScriptObject4 : IScriptObject3, IScriptObject2, IScriptObject, IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject4.htm`）

- `string export_xml( IExportReporter reporter, string path, bool recursive, bool export_folder_structure, bool declarations_as_plaintext )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject4_export_xml.htm`）

### IScriptObject5

`public interface IScriptObject5 : IScriptObject4, IScriptObject3, IScriptObject2, IScriptObject, IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5.htm`）

- `string export_xml( IExportReporter reporter, string path = null, bool recursive = false, bool export_folder_structure = false, bool declarations_as_plaintext = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5_export_xml.htm`）
- `string export_xml( string path = null, bool recursive = false, bool export_folder_structure = false, bool declarations_as_plaintext = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5_export_xml_1.htm`）
- `string get_signature_crc( Object application = null, string default_value = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5_get_signature_crc.htm`）
- `void import_xml( ConflictResolve conflictResolve, string dataOrPath, bool import_folder_structure = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5_import_xml.htm`）
- `void import_xml( string dataOrPath, bool import_folder_structure = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject5_import_xml_1.htm`）

### IScriptObject6

`public interface IScriptObject6 : IScriptObject5, IScriptObject4, IScriptObject3, IScriptObject2, IScriptObject, IScriptTreeObject, IEquatable<IScriptObject>, IEquatable<IExtendedObject<IScriptObject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject6.htm`）

- `IScriptBuildProperties build_properties { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject6_build_properties.htm`）
- `bool effectively_excluded_from_build { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject6_effectively_excluded_from_build.htm`）
- `bool exclusion_from_build_is_inherited { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObject6_exclusion_from_build_is_inherited.htm`）

### IScriptObjectFactories

`public interface IScriptObjectFactories : IEnumerable<IScriptObjectFactory>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactories.htm`）

- `IScriptObjectFactory this[ Guid factory_guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactories_Item.htm`）
- `IEnumerable<IScriptObjectFactory> search_factories_for( Guid typeguid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactories_search_factories_for.htm`）

### IScriptObjectFactory

`public interface IScriptObjectFactory`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory_description.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory_guid.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory_name.htm`）
- `Guid object_namespace { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory_object_namespace.htm`）
- `Guid object_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectFactory_object_type.htm`）

### IScriptObjectPermission

`public interface IScriptObjectPermission : IScriptPermission`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectPermission.htm`）

- `ObjectPermissionKind access_kind { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectPermission_access_kind.htm`）
- `Exception check_permission_extended()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectPermission_check_permission_extended.htm`）
- `IExtendedObject<IScriptObject> target_object { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectPermission_target_object.htm`）

### IScriptObjectWithTextualDeclaration

`public interface IScriptObjectWithTextualDeclaration : IScriptTextualObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectWithTextualDeclaration.htm`）

- `IScriptTextDocument textual_declaration { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectWithTextualDeclaration_textual_declaration.htm`）

### IScriptObjectWithTextualImplementation

`public interface IScriptObjectWithTextualImplementation : IScriptTextualObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectWithTextualImplementation.htm`）

- `IScriptTextDocument textual_implementation { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptObjectWithTextualImplementation_textual_implementation.htm`）

### IScriptOnline

`public interface IScriptOnline`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline.htm`）

- `IScriptOnlineApplication create_online_application( [OptionalAttribute] IExtendedObject<IScriptObject> application )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline_create_online_application.htm`）
- `string UNFORCE { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline_UNFORCE.htm`）
- `string UNFORCE_RESTORE { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline_UNFORCE_RESTORE.htm`）

### IScriptOnline2

`public interface IScriptOnline2 : IScriptOnline`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline2.htm`）

- `IScriptOnlineDevice create_online_device( [OptionalAttribute] IExtendedObject<IScriptObject> device )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline2_create_online_device.htm`）

### IScriptOnline3

`public interface IScriptOnline3 : IScriptOnline2, IScriptOnline`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline3.htm`）

- `CredentialSourceKind auth_fallback_modes { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline3_auth_fallback_modes.htm`）
- `void clear_all_credentials()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline3_clear_all_credentials.htm`）
- `void set_default_credentials( string username, [OptionalAttribute] string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline3_set_default_credentials.htm`）
- `void set_specific_credentials( Object target, string username, [OptionalAttribute] string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline3_set_specific_credentials.htm`）

### IScriptOnline4

`public interface IScriptOnline4 : IScriptOnline3, IScriptOnline2, IScriptOnline`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline4.htm`）

- `IScriptGatewayDrivers gateway_drivers { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline4_gateway_drivers.htm`）
- `IScriptGateways gateways { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnline4_gateways.htm`）

### IScriptOnlineApplication

`public interface IScriptOnlineApplication : IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication.htm`）

- `ApplicationState application_state { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_application_state.htm`）
- `void create_boot_application()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_create_boot_application.htm`）
- `void force_prepared_values()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_force_prepared_values.htm`）
- `IList<string> get_forced_expressions()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_get_forced_expressions.htm`）
- `IList<string> get_prepared_expressions()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_get_prepared_expressions.htm`）
- `string get_prepared_value( string expression )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_get_prepared_value.htm`）
- `bool is_logged_in { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_is_logged_in.htm`）
- `void login( OnlineChangeOption change_option, bool delete_foreign_apps )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_login.htm`）
- `void logout()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_logout.htm`）
- `OperatingState operation_state { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_operation_state.htm`）
- `string read_value( string expression )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_read_value.htm`）
- `IList<string> read_values( IEnumerable<string> expressions )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_read_values.htm`）
- `IList<string> read_values( params string[] expressions )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_read_values_1.htm`）
- `void set_prepared_value( string expression, string value )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_set_prepared_value.htm`）
- `void set_unforce_value( string expression, [OptionalAttribute] bool restore )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_set_unforce_value.htm`）
- `void source_download()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_source_download.htm`）
- `void start()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_start.htm`）
- `void stop()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_stop.htm`）
- `int timeout { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_timeout.htm`）
- `void unforce_all_values()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_unforce_all_values.htm`）
- `void write_prepared_values()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication_write_prepared_values.htm`）

### IScriptOnlineApplication2

`public interface IScriptOnlineApplication2 : IScriptOnlineApplication, IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication2.htm`）

- `IExtendedObject<IScriptObject> application { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication2_application.htm`）
- `IScriptOnlineDevice get_online_device()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication2_get_online_device.htm`）
- `void reset( ResetOption reset_option = ResetOption.Warm, bool force_kill = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineApplication2_reset.htm`）

### IScriptOnlineDevice

`public interface IScriptOnlineDevice : IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice.htm`）

- `IExtendedObject<IScriptObject> device { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice_device.htm`）
- `void reset_origin()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice_reset_origin.htm`）

### IScriptOnlineDevice2

`public interface IScriptOnlineDevice2 : IScriptOnlineDevice, IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2.htm`）

- `void connect()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_connect.htm`）
- `bool connected { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_connected.htm`）
- `IScriptDeviceUserManagement create_user_management( bool load_from_project = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_create_user_management.htm`）
- `string current_logged_on_username { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_current_logged_on_username.htm`）
- `void disconnect()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_disconnect.htm`）
- `void forced_disconnect()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_forced_disconnect.htm`）
- `bool shared_connected { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice2_shared_connected.htm`）

### IScriptOnlineDevice3

`public interface IScriptOnlineDevice3 : IScriptOnlineDevice2, IScriptOnlineDevice, IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3.htm`）

- `void download_source( bool bCompact, IEnumerable<IScriptProjectArchiveCategory> additional_items )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3_download_source_2.htm`）
- `void download_source( bool bCompact, params IScriptProjectArchiveCategory[] additional_items )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3_download_source_1.htm`）
- `void download_source( IEnumerable<IScriptProjectArchiveCategory> additional_items )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3_download_source_3.htm`）
- `void download_source( params IScriptProjectArchiveCategory[] additional_items )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3_download_source.htm`）
- `void upload_source( string archive_path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice3_upload_source.htm`）

### IScriptOnlineDevice4

`public interface IScriptOnlineDevice4 : IScriptOnlineDevice3, IScriptOnlineDevice2, IScriptOnlineDevice, IDisposable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4.htm`）

- `void create_directory( string remote_directory )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_create_directory.htm`）
- `void delete_directory( string remote_directory, bool recursive = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_delete_directory.htm`）
- `void delete_file( string remote_file )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_delete_file.htm`）
- `void download_file( string local_file, string remote_file, bool force_overwrite )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_download_file.htm`）
- `IScriptDirectoryInfo[] get_file_list_of_directory( string remote_directory )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_get_file_list_of_directory.htm`）
- `void rename_directory( string old_name, string new_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_rename_directory.htm`）
- `void rename_file( string old_name, string new_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_rename_file.htm`）
- `void upload_file( string remote_file, string local_file, bool force_overwrite )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptOnlineDevice4_upload_file.htm`）

### IScriptPermission

`public interface IScriptPermission`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission.htm`）

- `bool check_permission( bool silent )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_check_permission_1.htm`）
- `bool check_permission( IScriptGroup group )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_check_permission.htm`）
- `bool check_set_permission_state( IScriptGroup group, PermissionState state, bool silent = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_check_set_permission_state.htm`）
- `PermissionState get_permission_state( IScriptGroup group, bool resolve_effective = true, bool resolve_inherited = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_get_permission_state.htm`）
- `void set_permission_state( IScriptGroup group, PermissionState state )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_set_permission_state.htm`）
- `Guid type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermission_type.htm`）

### IScriptPermissionTypes

`public interface IScriptPermissionTypes : IEquatable<IScriptPermissionTypes>, IEquatable<IExtendedObject<IScriptPermissionTypes>>, IEnumerable<Guid>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermissionTypes.htm`）

- `Guid commandexecution { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermissionTypes_commandexecution.htm`）
- `Guid objectaccess { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermissionTypes_objectaccess.htm`）
- `Guid objectfactory { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermissionTypes_objectfactory.htm`）
- `Guid usermanagement { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPermissionTypes_usermanagement.htm`）

### IScriptPlaceholderReference

`public interface IScriptPlaceholderReference : IScriptLibraryReference`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference.htm`）

- `string default_resolution { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_default_resolution.htm`）
- `string effective_resolution { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_effective_resolution.htm`）
- `string get_redirection()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_get_redirection.htm`）
- `bool is_redirected { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_is_redirected.htm`）
- `string placeholder_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_placeholder_name.htm`）
- `string resolution_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_resolution_info.htm`）
- `Guid resolver_guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_resolver_guid.htm`）
- `void set_redirection( string fixed_resolution = "" )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptPlaceholderReference_set_redirection.htm`）

### IScriptProject

`public interface IScriptProject : IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject.htm`）

- `IExtendedObject<IScriptObject> active_application { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_active_application.htm`）
- `void close()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_close.htm`）
- `bool dirty { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_dirty.htm`）
- `void document( IEnumerable<IExtendedObject<IScriptObject>> objects )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_document_1.htm`）
- `void document( params IExtendedObject<IScriptObject>[] objects )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_document.htm`）
- `string export_xml( IExportReporter reporter, IEnumerable<IExtendedObject<IScriptObject>> objects, [OptionalAttribute] string path, [OptionalAttribute] bool recursive )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_export_xml.htm`）
- `void import_xml( IImportReporter reporter, string dataOrPath )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_import_xml.htm`）
- `bool library { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_library.htm`）
- `string path { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_path.htm`）
- `bool primary { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_primary.htm`）
- `void save()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_save.htm`）
- `void save_archive( string path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_save_archive.htm`）
- `void save_as( string path, [OptionalAttribute] string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject_save_as.htm`）

### IScriptProject2

`public interface IScriptProject2 : IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2.htm`）

- `void export_native( IEnumerable<IExtendedObject<IScriptObject>> objects, string destination, bool recursive, bool one_file_per_subtree, string profile_name, INativeExportReporter reporter )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2_export_native.htm`）
- `string export_xml( IExportReporter reporter, IEnumerable<IExtendedObject<IScriptObject>> objects, string path, bool recursive, bool export_folder_structure )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2_export_xml.htm`）
- `NativeImportResult import_native( IEnumerable<string> filenames, NativeImportFilter filter, INativeImportHandler handler )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2_import_native.htm`）
- `NativeImportResult import_native( string filename, NativeImportFilter filter, INativeImportHandler handler )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2_import_native_1.htm`）
- `void import_xml( IImportReporter reporter, string dataOrPath, bool import_folder_structure )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject2_import_xml.htm`）

### IScriptProject3

`public interface IScriptProject3 : IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject3.htm`）

- `void login( string username, string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject3_login.htm`）
- `void logout()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject3_logout.htm`）

### IScriptProject4

`public interface IScriptProject4 : IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject4.htm`）

- `IScriptUserManagement user_management { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject4_user_management.htm`）

### IScriptProject5

`public interface IScriptProject5 : IScriptProject4, IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5.htm`）

- `void check_all_pool_objects()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_check_all_pool_objects.htm`）
- `void clean_all()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_clean_all.htm`）
- `void generate_runtime_system_files( string destination_directory, bool generate_m4 = true, bool generate_c = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_generate_runtime_system_files.htm`）
- `IExtendedObject<IScriptObject> get_project_info()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_get_project_info.htm`）
- `bool has_project_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_has_project_info.htm`）
- `void save_as_compiled_library( [OptionalAttribute] string destination_name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject5_save_as_compiled_library.htm`）

### IScriptProject6

`public interface IScriptProject6 : IScriptProject5, IScriptProject4, IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject6.htm`）

- `void create_folder( string foldername )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject6_create_folder.htm`）
- `void create_folder( string foldername, Guid structured_view )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject6_create_folder_1.htm`）

### IScriptProject7

`public interface IScriptProject7 : IScriptProject6, IScriptProject5, IScriptProject4, IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject7.htm`）

- `string export_xml( IExportReporter reporter, IEnumerable<IExtendedObject<IScriptObject>> objects, string path, bool recursive, bool export_folder_structure, bool declarations_as_plaintext )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject7_export_xml.htm`）

### IScriptProject8

`public interface IScriptProject8 : IScriptProject7, IScriptProject6, IScriptProject5, IScriptProject4, IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8.htm`）

- `void save_archive( string path, IEnumerable<IScriptProjectArchiveCategory> additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_1.htm`）
- `void save_archive( string path, IEnumerable<string> additional_files, params IScriptProjectArchiveCategory[] additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_2.htm`）
- `void save_archive( string path, params IScriptProjectArchiveCategory[] additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive.htm`）
- `void save_archive( string path, string comment, IEnumerable<string> additional_files, params IScriptProjectArchiveCategory[] additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_4.htm`）
- `void save_archive( string path, string comment, params IScriptProjectArchiveCategory[] additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_3.htm`）
- `void save_archive( string path, string comment, string[] additional_files, IEnumerable<IScriptProjectArchiveCategory> additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_5.htm`）
- `void save_archive( string path, string[] additional_files, IEnumerable<IScriptProjectArchiveCategory> additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject8_save_archive_6.htm`）

### IScriptProject9

`public interface IScriptProject9 : IScriptProject8, IScriptProject7, IScriptProject6, IScriptProject5, IScriptProject4, IScriptProject3, IScriptProject2, IScriptProject, IScriptTreeObject, IEquatable<IScriptProject>, IEquatable<IExtendedObject<IScriptProject>>`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9.htm`）

- `string export_doc( [OptionalAttribute] string path, [OptionalAttribute] string ext_path, Formatting formatting = Formatting.Indented )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_export_doc.htm`）
- `string export_xml( IEnumerable<IExtendedObject<IScriptObject>> objects, string path = null, bool recursive = false, bool export_folder_structure = false, bool declarations_as_plaintext = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_export_xml_1.htm`）
- `string export_xml( IExportReporter reporter, IEnumerable<IExtendedObject<IScriptObject>> objects, string path = null, bool recursive = false, bool export_folder_structure = false, bool declarations_as_plaintext = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_export_xml.htm`）
- `void import_xml( ConflictResolve conflictResolve, string dataOrPath, bool import_folder_structure = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_import_xml.htm`）
- `void import_xml( string dataOrPath, bool import_folder_structure )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_import_xml_1.htm`）
- `void save_archive( string path, string comment, IEnumerable<string> additional_files, IEnumerable<IScriptProjectArchiveCategory> additional_categories )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProject9_save_archive.htm`）

### IScriptProjectArchiveCategories

`public interface IScriptProjectArchiveCategories : IList<IScriptProjectArchiveCategory>, ICollection<IScriptProjectArchiveCategory>, IEnumerable<IScriptProjectArchiveCategory>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories.htm`）

- `IList<IScriptProjectArchiveCategory> all { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_all.htm`）
- `IScriptProjectArchiveCategory bootproject { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_bootproject.htm`）
- `IScriptProjectArchiveCategory compileinfo { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_compileinfo.htm`）
- `IList<IScriptProjectArchiveCategory> default { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_default.htm`）
- `IScriptProjectArchiveCategory devices { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_devices.htm`）
- `IScriptProjectArchiveCategory fdt { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_fdt.htm`）
- `IScriptProjectArchiveCategory images { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_images.htm`）
- `IScriptProjectArchiveCategory this[ Guid guid ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_Item.htm`）
- `IScriptProjectArchiveCategory this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_Item_1.htm`）
- `IScriptProjectArchiveCategory libraries { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_libraries.htm`）
- `IScriptProjectArchiveCategory libraryprofile { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_libraryprofile.htm`）
- `IList<IScriptProjectArchiveCategory> none { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_none.htm`）
- `IScriptProjectArchiveCategory options { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_options.htm`）
- `IScriptProjectArchiveCategory visualprofile { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_visualprofile.htm`）
- `IScriptProjectArchiveCategory visualstyles { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_visualstyles.htm`）
- `IScriptProjectArchiveCategory visuextensions { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategories_visuextensions.htm`）

### IScriptProjectArchiveCategory

`public interface IScriptProjectArchiveCategory`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategory.htm`）

- `string description { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategory_description.htm`）
- `Guid guid { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategory_guid.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategory_name.htm`）
- `bool selected_by_default { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectArchiveCategory_selected_by_default.htm`）

### IScriptProjectDeviceExtension

`public interface IScriptProjectDeviceExtension`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectDeviceExtension.htm`）

- `void add( string name, IDeviceId device, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectDeviceExtension_add.htm`）
- `void add( string name, int type, string id, string version, [OptionalAttribute] string module )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectDeviceExtension_add_1.htm`）

### IScriptProjectInfoMarker

`public interface IScriptProjectInfoMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoMarker.htm`）

- `bool is_project_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoMarker_is_project_info.htm`）

### IScriptProjectInfoObject

`public interface IScriptProjectInfoObject : IScriptProjectInfoMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject.htm`）

- `string author { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_author.htm`）
- `IList<ILibCategory> categories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_categories.htm`）
- `void change_accessor_generation( bool generate_accessors )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_change_accessor_generation.htm`）
- `string company { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_company.htm`）
- `string default_namespace { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_default_namespace.htm`）
- `string description { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_description.htm`）
- `bool dongle_licencing_active { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_dongle_licencing_active.htm`）
- `string dongle_licensing_activation_mail { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_dongle_licensing_activation_mail.htm`）
- `string dongle_licensing_activation_url { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_dongle_licensing_activation_url.htm`）
- `Nullable<int> dongle_licensing_firm_code { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_dongle_licensing_firm_code.htm`）
- `Nullable<int> dongle_licensing_product_code { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_dongle_licensing_product_code.htm`）
- `bool generate_accessors { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_generate_accessors.htm`）
- `bool released { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_released.htm`）
- `string title { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_title.htm`）
- `IDictionary<string, Object> values { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_values.htm`）
- `Object version { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjectInfoObject_version.htm`）

### IScriptProjects

`public interface IScriptProjects`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects.htm`）

- `IList<IExtendedObject<IScriptProject>> all { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_all.htm`）
- `IExtendedObject<IScriptProject> create( string path, bool primary = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_create.htm`）
- `IExtendedObject<IScriptProject> get_by_path( string path )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_get_by_path.htm`）
- `IExtendedObject<IScriptProject> open( string path, string password = null, bool primary = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_open.htm`）
- `IExtendedObject<IScriptProject> open_archive( string archivefile, string projectpath, bool overwrite = false, [OptionalAttribute] string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_open_archive.htm`）
- `IExtendedObject<IScriptProject> primary { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects_primary.htm`）

### IScriptProjects2

`public interface IScriptProjects2 : IScriptProjects`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects2.htm`）

- `IExtendedObject<IScriptProject> convert( string path, string output_path = null, Guid converter, bool primary = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects2_convert.htm`）
- `IExtendedObject<IScriptProject> convert( string path, string output_path = null, string converter = null, bool primary = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects2_convert_1.htm`）

### IScriptProjects3

`public interface IScriptProjects3 : IScriptProjects2, IScriptProjects`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects3.htm`）

- `IExtendedObject<IScriptProject> open( string path, string encryption_password = null, string session_user = null, string session_password = null, bool primary = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects3_open.htm`）
- `IExtendedObject<IScriptProject> open_archive( string archivefile, string projectpath, bool overwrite = false, string encryption_password = null, string session_user = null, string session_password = null )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects3_open_archive.htm`）

### IScriptProjects4

`public interface IScriptProjects4 : IScriptProjects3, IScriptProjects2, IScriptProjects`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects4.htm`）

- `IExtendedObject<IScriptProject> open( string path, string encryption_password = null, string session_user = null, string session_password = null, bool primary = true, VersionUpdateFlags update_flags = VersionUpdateFlags.NoUpdates, bool allow_readonly = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects4_open.htm`）
- `IExtendedObject<IScriptProject> open_archive( string archivefile, string projectpath, bool overwrite = false, string encryption_password = null, string session_user = null, string session_password = null, VersionUpdateFlags update_flags = VersionUpdateFlags.NoUpdates )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptProjects4_open_archive.htm`）

### IScriptRangeDataElement

`public interface IScriptRangeDataElement : IScriptValueDataElement, IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRangeDataElement.htm`）

- `string max_value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRangeDataElement_max_value.htm`）
- `string min_value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRangeDataElement_min_value.htm`）

### IScriptRepositorySource

`public interface IScriptRepositorySource`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySource.htm`）

- `bool is_internal { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySource_is_internal.htm`）
- `string location_url { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySource_location_url.htm`）
- `string name { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySource_name.htm`）

### IScriptRepositorySourceList

`public interface IScriptRepositorySourceList : IEnumerable<IScriptRepositorySource>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList.htm`）

- `int __len__()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList___len__.htm`）
- `IScriptRepositorySource add( string name, string location_url )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList_add.htm`）
- `IScriptRepositorySource this[ int index ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList_Item.htm`）
- `IScriptRepositorySource this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList_Item_1.htm`）
- `void move( IScriptRepositorySource source, int index )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList_move.htm`）
- `void remove( IScriptRepositorySource source )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptRepositorySourceList_remove.htm`）

### IScriptScanTargetDescription

`public interface IScriptScanTargetDescription`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription.htm`）

- `string address { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_address.htm`）
- `BlockDriverType block_driver { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_block_driver.htm`）
- `string block_driver_address { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_block_driver_address.htm`）
- `IDeviceId device_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_device_id.htm`）
- `string device_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_device_name.htm`）
- `bool locked_in_cache { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_locked_in_cache.htm`）
- `string parent_address { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_parent_address.htm`）
- `string type_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_type_name.htm`）
- `string vendor_name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptScanTargetDescription_vendor_name.htm`）

### IScriptTextDocument

`public interface IScriptTextDocument`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument.htm`）

- `void append( string text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_append.htm`）
- `string get_line( int lineno )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_get_line.htm`）
- `string get_text( int offset, int length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_get_text.htm`）
- `string get_text( int lineno, int lineoffset, int length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_get_text_1.htm`）
- `void insert( int lineno, int lineoffset, string text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_insert.htm`）
- `void insert( int offset, string text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_insert_1.htm`）
- `int length { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_length.htm`）
- `int linecount { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_linecount.htm`）
- `void remove( int offset, int length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_remove.htm`）
- `void remove( int lineno, int lineoffset, int length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_remove_1.htm`）
- `void replace( int lineno, int lineoffset, int length, string newtext )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_replace.htm`）
- `void replace( int offset, int length, string newtext )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_replace_1.htm`）
- `void replace( string new_text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_replace_2.htm`）
- `void replace_line( int lineno, string line )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_replace_line.htm`）
- `string text { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextDocument_text.htm`）

### IScriptTextualObjectMarker

`public interface IScriptTextualObjectMarker`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextualObjectMarker.htm`）

- `bool has_textual_declaration { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextualObjectMarker_has_textual_declaration.htm`）
- `bool has_textual_implementation { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTextualObjectMarker_has_textual_implementation.htm`）

### IScriptTreeObject

`public interface IScriptTreeObject`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject.htm`）

- `IList<IExtendedObject<IScriptObject>> find( string name, bool recursive = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_find.htm`）
- `IList<IExtendedObject<IScriptObject>> find( params string[] names )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_find_1.htm`）
- `IList<IExtendedObject<IScriptObject>> get_children( bool recursive = false )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_get_children.htm`）
- `int handle { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_handle.htm`）
- `bool is_root { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_is_root.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptTreeObject_project.htm`）

### IScriptUI

`public interface IScriptUI`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI.htm`）

- `string browse_directory_dialog( string message, string path = "", EnvironmentAddLanguageSpecificTextSet("LST106F1B78_1?cs=.|vb=.|cpp=::|nu=.|fs=.");SpecialFolder root_folder = EnvironmentAddLanguageSpecificTextSet("LST106F1B78_2?cs=.|vb=.|cpp=::|nu=.|fs=.");SpecialFolder.MyComputer, bool new_folder_button = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_browse_directory_dialog.htm`）
- `IList<Object> choose( string message, IList<Object> options, int initial_selection = 0, bool cancellable = true, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_choose.htm`）
- `void error( string message, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_error.htm`）
- `void info( string message, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_info.htm`）
- `Object open_file_dialog( [OptionalAttribute] string title, [OptionalAttribute] string filename, [OptionalAttribute] string directory, [OptionalAttribute] string filter, [OptionalAttribute] Nullable<int> filter_index, [OptionalAttribute] string default_extension, [OptionalAttribute] Nullable<Guid> stateguid, [OptionalAttribute] bool multiselect, bool check_file_exists = true, bool check_path_exists = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_open_file_dialog.htm`）
- `PromptResult prompt( string message, PromptChoice choice, PromptResult default_result, [OptionalAttribute] string store_description, [OptionalAttribute] string store_key, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_prompt.htm`）
- `IList<Object> query_credentials( string message = "", string username = "", string password = "", [OptionalAttribute] bool cancellable )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_query_credentials.htm`）
- `string query_password( string message = "", string password = "", [OptionalAttribute] bool cancellable )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_query_password.htm`）
- `string query_string( string message = "", string text = "", [OptionalAttribute] bool multi_line, [OptionalAttribute] bool cancellable )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_query_string.htm`）
- `void reset_stored_result( string store_key )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_reset_stored_result.htm`）
- `string save_file_dialog( [OptionalAttribute] string title, [OptionalAttribute] string filename, [OptionalAttribute] string directory, [OptionalAttribute] string filter, [OptionalAttribute] Nullable<int> filter_index, [OptionalAttribute] string default_extension, [OptionalAttribute] Nullable<Guid> stateguid, bool check_file_exists = true, [OptionalAttribute] bool check_path_exists, bool check_overwrite = true, [OptionalAttribute] bool check_create )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_save_file_dialog.htm`）
- `IList<Object> select_many( string message, PromptChoice choice, PromptResult result, IList<Object> items, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_select_many.htm`）
- `void warning( string message, string message_key = "ScriptMessage", params Object[] arguments )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUI_warning.htm`）

### IScriptUser

`public interface IScriptUser : IScriptUserOrGroup`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser.htm`）

- `bool active { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_active.htm`）
- `void change_password( string old_password, string new_password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_change_password.htm`）
- `bool check_password( string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_check_password.htm`）
- `string fullname { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_fullname.htm`）
- `IList<Object> groups { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_groups.htm`）
- `void remove()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_remove.htm`）
- `void rename( string newname )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_rename.htm`）
- `IScriptUserList userlist { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUser_userlist.htm`）

### IScriptUserList

`public interface IScriptUserList : IEnumerable<IScriptUser>, IEnumerable`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList.htm`）

- `IScriptUser create( string name )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList_create.htm`）
- `IScriptUser this[ Guid id ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList_Item.htm`）
- `IScriptUser this[ string name ] { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList_Item_1.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList_project.htm`）
- `IScriptUserManagement user_management { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserList_user_management.htm`）

### IScriptUserManagement

`public interface IScriptUserManagement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement.htm`）

- `bool check_available( Guid type )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_check_available.htm`）
- `IScriptCommandPermission get_command_permission( Guid commandguid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_command_permission_1.htm`）
- `IScriptCommandPermission get_command_permission( IScriptCommand command )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_command_permission.htm`）
- `IScriptFactoryPermission get_factory_permission( Guid factoryguid )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_factory_permission_1.htm`）
- `IScriptFactoryPermission get_factory_permission( IScriptObjectFactory factory )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_factory_permission.htm`）
- `IScriptObjectPermission get_object_permission( IExtendedObject<IScriptObject> obj, ObjectPermissionKind kind )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_object_permission.htm`）
- `IScriptPermission get_user_management_permission()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_get_user_management_permission.htm`）
- `IScriptGroupList groups { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_groups.htm`）
- `IScriptUser logged_on_user { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_logged_on_user.htm`）
- `void login( string username, string password )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_login.htm`）
- `DateTime login_time { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_login_time.htm`）
- `void logout()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_logout.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_project.htm`）
- `IExtendedObject<IScriptPermissionTypes> types { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_types.htm`）
- `IScriptUserList users { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserManagement_users.htm`）

### IScriptUserOrGroup

`public interface IScriptUserOrGroup`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup.htm`）

- `void add_to( IScriptGroup parent )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_add_to.htm`）
- `string description { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_description.htm`）
- `Guid id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_id.htm`）
- `bool is_group { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_is_group.htm`）
- `bool is_user { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_is_user.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_name.htm`）
- `IExtendedObject<IScriptProject> project { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_project.htm`）
- `void remove_from( IScriptGroup parent )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_remove_from.htm`）
- `IScriptUserManagement user_management { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptUserOrGroup_user_management.htm`）

### IScriptValueDataElement

`public interface IScriptValueDataElement : IScriptDataElement`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement.htm`）

- `string base_type { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement_base_type.htm`）
- `string default_value { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement_default_value.htm`）
- `string read_online_value( int nTimeOut = 1000 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement_read_online_value.htm`）
- `string value { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement_value.htm`）
- `void write_online_value( string value )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptValueDataElement_write_online_value.htm`）

### IScriptVendorDescription

`public interface IScriptVendorDescription`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription.htm`）

- `IList<Object> families { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription_families.htm`）
- `IScriptDeviceFamily get_family( int family_id )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription_get_family.htm`）
- `int vendor_id { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription_vendor_id.htm`）
- `IScriptVendorInfo vendor_info { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription_vendor_info.htm`）
- `string version { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorDescription_version.htm`）

### IScriptVendorInfo

`public interface IScriptVendorInfo`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo.htm`）

- `IList<Object> addresses { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_addresses.htm`）
- `IList<Object> faxes { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_faxes.htm`）
- `IList<Object> mail_addresses { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_mail_addresses.htm`）
- `string name { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_name.htm`）
- `IList<Object> phones { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_phones.htm`）
- `IList<Object> web_addresses { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_IScriptVendorInfo_web_addresses.htm`）

### ISystem

`public interface ISystem`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem.htm`）

- `void delay( int milliseconds )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_delay.htm`）
- `string executable_filename { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_executable_filename.htm`）
- `void exit( [OptionalAttribute] int exitcode )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_exit.htm`）
- `IList<string> get_messages( Guid category )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_get_messages.htm`）
- `IList<string> get_messages( string category = "{194B48A9-AB51-43ae-B9A9-51D3EDAADDF3}" )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_get_messages_1.htm`）
- `void process_messageloop()`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_process_messageloop.htm`）
- `IDictionary<Object, Object> prompt_answers { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_prompt_answers.htm`）
- `bool trace { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_trace.htm`）
- `bool ui_present { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_ui_present.htm`）
- `void write_message( Severity severity, string stMessage, [OptionalAttribute] IScriptTreeObject obj, long position = -1, [OptionalAttribute] short length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem_write_message.htm`）

### ISystem2

`public interface ISystem2 : ISystem`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2.htm`）

- `IScriptCommands commands { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2_commands.htm`）
- `void execute_on_primary_thread( PieceOfCode code, [OptionalAttribute] bool async )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2_execute_on_primary_thread.htm`）
- `IScriptObjectFactories factories { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2_factories.htm`）
- `PromptHandling prompt_handling { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2_prompt_handling.htm`）
- `IScriptUI ui { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem2_ui.htm`）

### ISystem3

`public interface ISystem3 : ISystem2, ISystem`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3.htm`）

- `void clear_messages( Guid category )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_clear_messages.htm`）
- `IList<Guid> get_message_categories( bool bActive = true )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_get_message_categories.htm`）
- `string get_message_category_description( Guid category )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_get_message_category_description.htm`）
- `IList<IScriptMessage> get_message_objects( Guid category, Severity severities = Severity.FatalError|Severity.Error|Severity.Warning|Severity.Information|Severity.Text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_get_message_objects.htm`）
- `IList<IScriptMessage> get_message_objects( string category = null, Severity severities = Severity.FatalError|Severity.Error|Severity.Warning|Severity.Information|Severity.Text )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_get_message_objects_1.htm`）
- `void write_message( Severity severity, string stMessage, IExtendedObject<IScriptObject> obj, long position = -1, [OptionalAttribute] short length )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_write_message.htm`）
- `void write_message( Severity severity, string stMessage, IExtendedObject<IScriptProject> obj )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem3_write_message_1.htm`）

### ISystem4

`public interface ISystem4 : ISystem3, ISystem2, ISystem`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4.htm`）

- `bool abort_autocheck { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_abort_autocheck.htm`）
- `bool abortable { get; set; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_abortable.htm`）
- `bool aborting { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_aborting.htm`）
- `void progress_absolute( string item, int absolute_progress )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_progress_absolute.htm`）
- `void progress_start( string description, int items = -1, string unit = "" )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_progress_start.htm`）
- `void progress_step( string item, int completed = 1 )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ISystem4_progress_step.htm`）

### MultipleChoiceSelector

`public delegate int MultipleChoiceSelector( IList<string> choices )`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_MultipleChoiceSelector.htm`）

### NativeImportFilter

`public delegate bool NativeImportFilter( string name, Guid guid, string type, IList<Object> path )`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_NativeImportFilter.htm`）

### NativeImportResolve

`public enum NativeImportResolve`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_NativeImportResolve.htm`）

- 枚举值 `replace = 1`、`skip = 2`、`cancel = 3`

### NativeImportResult

`public enum NativeImportResult`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_NativeImportResult.htm`）

- 枚举值 `no_changes = 1`、`ok = 2`、`skipped = 3`、`errors = 4`

### PieceOfCode

`public delegate void PieceOfCode()`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_PieceOfCode.htm`）

### PouType

`public enum PouType`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_PouType.htm`）

- 枚举值 `Program = 1`、`FunctionBlock = 2`、`Function = 3`

### PromptChoiceFilter

`1def MyFilter(choice): 2 return choice in ("erste", "zweite", "dritte") 3 4system.prompt_answers["my message key"] = PromptChoiceFilter(MyFilter)`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_PromptChoiceFilter.htm`）

### PromptHandling

`[FlagsAttribute] public enum PromptHandling`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_PromptHandling.htm`）

- 枚举值 `None = 0`、`ForwardSimplePrompts = 1`、`LogSimplePrompts = 2`、`EnableTextPrompts = 4`、`ProcessScriptPrompts = 8`、`LogMessageKeys = 16`

### ValuesFailedException

`public class ValuesFailedException : ApplicationException`（`T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ValuesFailedException.htm`）

- `public ValuesFailedException( IList<string> failed_expressions )`（`M__3S_CoDeSys_ScriptEngine_BasicFunctionality_ValuesFailedException__ctor.htm`）
- `public IList<string> failed_expressions { get; }`（`P__3S_CoDeSys_ScriptEngine_BasicFunctionality_ValuesFailedException_failed_expressions.htm`）
- 继承事件 `SerializeObjectState`（`Events_T__3S_CoDeSys_ScriptEngine_BasicFunctionality_ValuesFailedException.htm`）

## _3S.CoDeSys.UserManagement

命名空间主题 `N__3S_CoDeSys_UserManagement.htm`

### PermissionState

`public enum PermissionState`（`T__3S_CoDeSys_UserManagement_PermissionState.htm`）

- 枚举值 `Granted = 0`、`Denied = 1`、`Default = 2`

## _3S.CoDeSys.VersionCompatibilityManager

命名空间主题 `N__3S_CoDeSys_VersionCompatibilityManager.htm`

### VersionUpdateFlags

`[FlagsAttribute] public enum VersionUpdateFlags`（`T__3S_CoDeSys_VersionCompatibilityManager_VersionUpdateFlags.htm`）

- 枚举值 `Regular = 0`、`NoUpdates = 1`、`SilentMode = 2`、`UpdateAll = 65532`、`UpdateAllCustomProviders = 4`、`UpdateLibraries = 8`、`UpdateCompiler = 16`、`UpdateVisualisation = 32`、`UpdateDevices = 64`、`UpdateVisualisationStyles = 128`

## 本机程序集补充索引

以下从本机安装二进制读取公开类型、方法参数名与属性名称。它可补查随附帮助遗漏的任务、库、可视化和厂商驱动条目。属性以属性名称列出，访问器不重复计入。公开类型成员包括驱动与 .NET 基础设施，需用目标对象和证据核对脚本入口。表内「已观察到」表示相同程序集和版本在离线探测进程中加载，不表示调用测试通过。

覆盖 11 个安装程序集、383 个公开类型，索引 1040 个公开方法条目和 1149 个公开属性条目。同名程序集的两个版本和同一方法的重载各自保留。

| 安装程序集 | 文件版本 | 公开类型数 | 探测进程 |
| --- | --- | ---: | --- |
| ScriptEngine | 3.5.11.1 | 277 | 已观察到 |
| ScriptDriverSoftMotion.plugin | 4.2.0.0 | 2 | 已观察到 |
| ScriptDriverOnline.plugin | 3.5.11.0 | 7 | 安装目录 |
| ScriptDriverOnline.plugin | 1.9.1.6 | 9 | 已观察到 |
| ScriptDriverDeviceObject.plugin | 3.5.11.0 | 19 | 已观察到 |
| ScriptDriverSymbolConfigObject.plugin | 3.5.11.0 | 2 | 已观察到 |
| ScriptDriverLibManObject.plugin | 3.5.11.0 | 2 | 已观察到 |
| ScriptDriverProjects.plugin | 3.5.11.0 | 18 | 已观察到 |
| ScriptDriverVisuRelated.plugin | 3.5.11.0 | 3 | 已观察到 |
| ScriptDriverApplicationComposer.plugin | 3.5.11.0 | 35 | 安装目录 |
| ScriptDriverSystem.plugin | 3.5.11.0 | 9 | 已观察到 |

## 离线进程观测到的脚本入口

使用 InoProShop V1.9.1.6、ScriptEngine 插件 3.5.11.10、IronPython 2.7.7，在独立进程打开一个工程副本。以下为注入名称和针对少量已知成员的解析结果。解析没有执行这些方法。

注入名称（58 个）
`AccessRight`, `AdditionalDirInfo`, `AlwaysUpdateVariablesMode`, `ApplicationState`, `ArchiveCategories`, `AutoUpdateMode`, `ChannelType`, `ConflictResolve`, `ConnectorRole`, `CredentialSourceKind`, `DateTime`, `DeviceID`, `DeviceUserManagementFlags`, `DiagType`, `DirectIoAccessObstacles`, `DutType`, `ExportReporter`, `Guid`, `ImageLinkType`, `ImplementationLanguages`, `ImportReporter`, `KindOfTask`, `MultipleChoiceSelector`, `NativeExportReporter`, `NativeImportFilter`, `NativeImportHandler`, `NativeImportResolve`, `NativeImportResult`, `ObjectPermissionKind`, `OnlineChangeOption`, `OperatingState`, `PermissionState`, `PouType`, `PromptChoice`, `PromptChoiceFilter`, `PromptHandling`, `PromptResult`, `ReferenceMode`, `ResetOption`, `SV_DEV`, `SV_POU`, `ScriptSymbolConfigInvalidObjectException`, `Severity`, `StopResetBehaviour`, `SymbolAccess`, `SymbolAttributeFilterTypes`, `SymbolCommentFilterType`, `SymbolConfigContentFeatureFlags`, `TimeoutException`, `ValuesFailedException`, `Version`, `VersionUpdateFlags`, `device_repository`, `librarymanager`, `online`, `projects`, `sm_profiles`, `system`。

- `ACT1000_成型凸轮表生成` 可解析 `create_folder`, `export_native`, `export_xml`, `find`, `get_children`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`, `textual_implementation`。
- `Axis_弹簧成型` 可解析 `create_folder`, `device_parameters`, `export_io_mappings_as_csv`, `export_native`, `export_xml`, `find`, `get_children`, `get_device_identification`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`。
- `Device` 可解析 `create_folder`, `device_parameters`, `export_io_mappings_as_csv`, `export_native`, `export_xml`, `find`, `get_children`, `get_device_identification`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`。
- `EM02_出簧` 可解析 `create_dut`, `create_folder`, `create_gvl`, `create_pou`, `export_native`, `export_xml`, `find`, `get_children`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`。
- `Library Manager` 可解析 `add_library`, `add_placeholder`, `create_folder`, `export_native`, `export_xml`, `find`, `get_children`, `get_libraries`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`, `references`。
- `Task Configuration` 可解析 `create_folder`, `create_task`, `export_native`, `export_xml`, `find`, `get_children`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`。
- `application` 可解析 `build`, `create_dut`, `create_folder`, `create_gvl`, `create_imagepool`, `create_pou`, `create_task_configuration`, `create_textlist`, `export_native`, `export_xml`, `find`, `generate_code`, `get_children`, `get_library_manager`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`, `rebuild`。
- `online` 可解析 `create_online_application`。
- `prg_EM02_Logic` 可解析 `create_action`, `create_folder`, `create_method`, `export_native`, `export_xml`, `find`, `get_children`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`, `textual_declaration`。
- `project` 可解析 `active_application`, `close`, `create_dut`, `create_folder`, `create_gvl`, `create_imagepool`, `create_pou`, `create_textlist`, `export_native`, `export_xml`, `find`, `get_children`, `get_library_manager`, `import_native`, `import_xml`, `save`, `save_archive`, `save_as`。
- `projects` 可解析 `create`, `open`, `open_archive`。
- `sm_profiles` 可解析 `available_versions`。
- `stSpringData` 可解析 `create_folder`, `export_native`, `export_xml`, `find`, `get_children`, `get_name`, `has_textual_declaration`, `has_textual_implementation`, `import_native`, `import_xml`, `is_application`, `is_device`, `is_task`, `is_task_configuration`, `textual_declaration`。
- `system` 可解析 `get_message_objects`。

## 公开类型与成员

### ScriptEngine 3.5.11.1

安装相对路径 `Common\ScriptEngine.dll`。SHA-256 `E246800601521BF4382E9618F7EF6C9EE51817099A9C664D45A8227134251475`。

- `_3S.CoDeSys.ScriptEngine.AbstractExternalInjectionAttribute`。属性 `InjectedType`。
- `_3S.CoDeSys.ScriptEngine.AbstractInjectionAttribute`。属性 `AdditionalExtensionName`, `ExposedInterfaces`, `ExternalDocumentationUri`, `Name`。
- `_3S.CoDeSys.ScriptEngine.CustomDocString`。方法 `.ctor(type, stDocString)`。属性 `DocString`, `Type`。
- `_3S.CoDeSys.ScriptEngine.DriverFilter`。方法 `.ctor(object, method)`, `BeginInvoke(driver, callback, object)`, `EndInvoke(result)`, `Invoke(driver)`。
- `_3S.CoDeSys.ScriptEngine.ExtendsAttribute`。方法 `.ctor(stExplanation, since, baseTypes)`。属性 `BaseTypes`, `Explanation`。
- `_3S.CoDeSys.ScriptEngine.ExtensionName`。方法 `.ctor(stModuleName, stExplanation)`。属性 `Explanation`, `ModuleName`。
- `_3S.CoDeSys.ScriptEngine.ExternalDocumentationLink`。方法 `.ctor(type, url)`。属性 `Type`, `Url`。
- `_3S.CoDeSys.ScriptEngine.HideFromScriptDocuAttribute`。方法 `.ctor()`。
- `_3S.CoDeSys.ScriptEngine.IBaseObject`1`。属性 `Extender`。
- `_3S.CoDeSys.ScriptEngine.IExtendedObject`1`。属性 `BaseObject`, `Extensions`。
- `_3S.CoDeSys.ScriptEngine.IObjectExtender`。方法 `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriver`。方法 `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriverDeviceObject`。方法 `CreateDeviceId(iType, stId, stVersion)`, `CreateDeviceId(original)`, `CreateDeviceId(original)`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriverLibManObject`。方法 `Unwrap(scriptCategory)`, `Unwrap(scriptLibrary)`, `Unwrap(scriptManager)`, `Wrap(category)`, `Wrap(library)`, `Wrap(repository)`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriverProjects`。方法 `CreateScriptObject(project, guid)`, `CreateScriptProject(iProject)`, `CreateScriptProject(project)`。属性 `PrimaryScriptProject`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriverProjects2`。属性 `ArchiveCategories`。
- `_3S.CoDeSys.ScriptEngine.IScriptDriverProjects3`。方法 `CreateScriptTextDocument(baseObject, getter, bReadOnly)`, `CreateScriptTextDocument(source)`, `CreateTextDocumentSource(baseObject, getter, bReadOnly)`。
- `_3S.CoDeSys.ScriptEngine.IScriptEngine`。方法 `CreateExtendedObject(baseObject)`, `CreatePythonDictionary()`, `CreatePythonList()`, `CreatePythonTuple(contents)`, `CreatePythonTuple(contents)`, `CreateScriptExecutor()`, `Execute(stScript)`, `PrepareType(classOrEnum)`。属性 `TracingEnabledByDefault`。
- `_3S.CoDeSys.ScriptEngine.IScriptEngine2`。方法 `CreateScriptExecutor(options)`, `CreateSlice(start, stop, step)`, `ParseEncodingMarkers(stSource, defaultEncoding)`, `ParseEncodingMarkers(stream, defaultEncoding)`, `ParseSlice(candidate, start, stop, step)`。
- `_3S.CoDeSys.ScriptEngine.IScriptEngine3`。方法 `CreateScriptExecutor(executorFlags, options)`, `GuessEncodingMarkers(stSource)`。属性 `DebuggingMode`, `DefaultExecutorFlags`。
- `_3S.CoDeSys.ScriptEngine.IScriptEngine4`。方法 `DumpScriptingApi(outputWriter, logCallback, allowedDrivers, allowedObjects, additionalEntryPoints, additionalAssemblies, speciallyPreparedExecutor)`。
- `_3S.CoDeSys.ScriptEngine.IScriptEngine5`。方法 `CreateAttributeErrorException(stMessage, innerException)`。属性 `DefaultSearchPath`。
- `_3S.CoDeSys.ScriptEngine.IScriptExecutor`。方法 `AddAssemblyReference(assembly)`, `AddScriptMessage(sev, stText)`, `AddScriptMessage(sev, stText, iProject, obj, lPosition, sLength)`, `AddScriptMessage(sev, stText, messageColor)`, `Execute(stScript)`, `ExecuteFile(stFilePath)`, `ExecuteSource(stScriptSource)`, `ExecuteSource(stScriptSource, stModulePath)`, `Exit()`, `Exit(exitArg)`, `LoadDrivers()`, `LoadDrivers(filter)`, `ProvideObjectForScript(stName, value)`, `add_Executed(value)`, `add_Executing(value)`, `remove_Executed(value)`, `remove_Executing(value)`。属性 `AddScriptDirectoryToPath`, `Engine`, `ImportFilterActive`, `ScriptMessageCategory`, `SearchPath`, `TraceActive`。
- `_3S.CoDeSys.ScriptEngine.IScriptExecutor2`。方法 `CompileFile(stFilePath, handler)`, `CompileSource(stSource, stModulePath, handler)`, `Execute(source, handler)`, `add_Compiled(value)`, `add_Compiling(value)`, `remove_Compiled(value)`, `remove_Compiling(value)`。属性 `ImplicitImport`, `PythonOptions`, `RespectPathEnvironmentVariable`, `ScriptScope`。
- `_3S.CoDeSys.ScriptEngine.IScriptExecutor3`。属性 `ScriptArguments`。
- `_3S.CoDeSys.ScriptEngine.IScriptExecutor4`。方法 `AttachToDebugger()`, `DetachFromDebugger()`。属性 `AbortAutocheck`, `ActiveExecutorFlags`, `CurrentProgressCallback`, `DebuggingMode`, `DefaultMessageHandler`, `DefaultProgressCallbackFactory`, `MessageHandler`, `ProgressCallbackFactory`。
- `_3S.CoDeSys.ScriptEngine.IScriptObjectTextDocumentProvider`。方法 `GetTextDocuments(mos, baseObject, declaration, implementation)`, `Recognizes(objectType, embeddedObjectTypes)`。
- `_3S.CoDeSys.ScriptEngine.IScriptScope`。方法 `ContainsVariable(name)`, `GetItems()`, `GetVariable(name)`, `GetVariable(name)`, `GetVariableNames()`, `RemoveVariable(name)`, `SetVariable(name, value)`, `TryGetVariable(name, value)`, `TryGetVariable(name, value)`。
- `_3S.CoDeSys.ScriptEngine.IScriptSource`。方法 `GetCode()`, `GetCodeLine(line)`, `GetCodeLines(start, count)`。属性 `Executor`, `Path`。
- `_3S.CoDeSys.ScriptEngine.IScriptTextDocumentSource`。方法 `FetchReadable()`, `FetchWriteable()`, `ReleaseWriteable(bCommit)`。
- `_3S.CoDeSys.ScriptEngine.IncludeIntoScriptDocuAttribute`。方法 `.ctor()`。
- `_3S.CoDeSys.ScriptEngine.InjectedExternalInstanceAttribute`。方法 `.ctor(injectedType, stSince, stName, exposedInterfaces)`。属性 `Instance`。
- `_3S.CoDeSys.ScriptEngine.InjectedExternalTypeAttribute`。方法 `.ctor(injectedType, stSince, stName, exposedInterfaces)`。
- `_3S.CoDeSys.ScriptEngine.InjectedInstanceAttribute`。方法 `.ctor(stSince, stName, exposedInterfaces)`。属性 `Instance`。
- `_3S.CoDeSys.ScriptEngine.InjectedTypeAttribute`。方法 `.ctor(stSince, stName, exposedInterfaces)`。
- `_3S.CoDeSys.ScriptEngine.LogCallback`。方法 `.ctor(object, method)`, `BeginInvoke(severity, message, callback, object)`, `EndInvoke(result)`, `Invoke(severity, message)`。
- `_3S.CoDeSys.ScriptEngine.ProgressCallbackFactory`。方法 `.ctor(object, method)`, `BeginInvoke(callback, object)`, `EndInvoke(result)`, `Invoke()`。
- `_3S.CoDeSys.ScriptEngine.ScriptCompilationEventArgs`。方法 `add_Notifications(value)`, `remove_Notifications(value)`。属性 `Exception`, `Executor`, `Origin`, `Path`, `Source`。
- `_3S.CoDeSys.ScriptEngine.ScriptExecutionEventArgs`。属性 `Exception`, `ExitArg`, `ExitCode`, `Path`。
- `_3S.CoDeSys.ScriptEngine.ScriptExecutionEventArgs2`。方法 `add_Notifications(value)`, `remove_Notifications(value)`。属性 `Executor`, `Source`。
- `_3S.CoDeSys.ScriptEngine.ScriptExecutionEventArgs3`。属性 `ReturnValue`。
- `_3S.CoDeSys.ScriptEngine.ScriptExecutorFlags`。
- `_3S.CoDeSys.ScriptEngine.ScriptNotificationEventArgs`。属性 `EndColumn`, `EndIndex`, `EndLine`, `ErrorCode`, `Executor`, `Length`, `Message`, `Path`, `Severity`, `StartColumn`, `StartIndex`, `StartLine`。
- `_3S.CoDeSys.ScriptEngine.SinceableAttribute`。属性 `Since`。
- `_3S.CoDeSys.ScriptEngine.SyntaxErrorException`。方法 `.ctor()`, `.ctor(message)`, `.ctor(message, inner)`, `.ctor(message, inner, iLine, iColumn)`, `.ctor(message, inner, iLine, iColumn, stFile)`。属性 `Column`, `File`, `Line`。
- `_3S.CoDeSys.ScriptEngine.TextDocumentGetter`。方法 `.ctor(object, method)`, `BeginInvoke(instance, callback, object)`, `EndInvoke(result)`, `Invoke(instance)`。
- `_3S.CoDeSys.ScriptEngine.TypeHintAttribute`。方法 `.ctor(dotNetTypes)`, `.ctor(pythonTypeExpression)`, `.ctor(pythonTypes)`。属性 `DotNetTypes`, `PythonTypes`, `TypingImports`。
- `_3S.CoDeSys.ScriptEngine.VersionHintAttribute`。方法 `.ctor(stSince)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.AlwaysUpdateVariablesMode`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.DutType`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IDeviceId`。属性 `id`, `type`, `version`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IExportReporter`。方法 `error(obj, message)`, `nonexportable(obj)`, `warning(obj, message)`。属性 `aborting`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IImportReporter`。方法 `added(obj)`, `error(message)`, `replaced(obj)`, `resolve_conflict(obj)`, `skipped(objectname)`, `warning(message)`。属性 `aborting`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ILibCategory`。属性 `default_name`, `guid`, `localized_name`, `name`, `parent`, `version`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ILibManager`。方法 `find_library(display_name)`, `get_all_libraries(exclude_shadowed_libs)`, `get_all_libraries(repository)`, `get_category(guid)`, `get_file_path(library)`, `get_library(name, repository)`, `insert_repository(rootfolder, name, index)`, `install_library(filepath, repository, overwrite)`, `move_repository(repository, new_index)`, `remove_repository(repository, delete_on_disk)`, `uninstall_library(repository, library)`, `update_repository(repository, new_name, new_location, copy_libraries)`。属性 `categories`, `repositories`, `top_level_categories`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ILibRepository`。属性 `editable`, `name`, `root_folder`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IManagedLib`。属性 `categories`, `company`, `default_namespace`, `dependencies`, `displayname`, `title`, `version`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IModuleId`。属性 `module_id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.INativeExportReporter`。方法 `cancel(message)`, `skipped(type_name, serializable_value_name)`, `warn(message)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.INativeImportHandler`。方法 `conflict(name, existingObject, newguid)`, `progress(name, pastedObject, exception)`, `skipped(name)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplication`。方法 `build()`, `clean()`, `create_boot_application(output_filename)`, `generate_code()`, `rebuild()`。属性 `is_active_application`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplication2`。方法 `create_boot_application(output_filename, update_compile_info, write_visu_files)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplication3`。方法 `create_task_configuration()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplication4`。属性 `is_online_change_possible`, `is_uptodate`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplicationComposerObjectMarker`。属性 `is_module_instance_object`, `is_module_reference_object`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplicationComposerObjectMarker2`。属性 `is_module_declaration_object`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplicationMarker`。属性 `is_application`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptApplicationSymbolConfigExtension`。方法 `create_symbol_config(export_comments_to_xml, support_opc_ua, client_side_layout_calculator)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptBuildProperties`。属性 `compiler_defines`, `compiler_defines_is_valid`, `enable_system_call`, `enable_system_call_is_valid`, `exclude_from_build`, `exclude_from_build_is_valid`, `external`, `external_is_valid`, `link_always`, `link_always_is_valid`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptClientSideLayoutCalculatorDescription`。属性 `description`, `name`, `type_guid`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptClientSideLayoutCalculatorDescriptionCollection`。方法 `__len__()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptCommand`。属性 `description`, `guid`, `name`, `tokens`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptCommandPermission`。属性 `command_guid`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptCommands`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptCommunicationSettings`。属性 `TrackingMode`, `device_address`, `device_name`, `gateway_guid`, `monitoring_interval`, `monitoring_interval_msec`, `prompt_at_login`, `scanned_device_name`, `scanned_ip_address_and_port`, `scanned_target_id`, `scanned_target_name`, `scanned_target_type`, `scanned_target_vendor`, `scanned_target_version`, `secure_online_mode`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptCompoundDataElement`。方法 `contains(stIdentifier)`, `contains(sub_element)`。属性 `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptConnector`。方法 `get_device_object()`。属性 `connector_id`, `connector_role`, `host_parameters`, `host_path`, `interface`, `interface_name`, `is_explicit`, `module_type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptConnector2`。属性 `additional_interfaces`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDataElement`。属性 `bit_size`, `can_access_online`, `description`, `has_sub_elements`, `identifier`, `is_enumeration`, `is_range_type`, `is_union`, `parameter`, `parent`, `unit`, `user_comment`, `visible_name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDataElement2`。属性 `io_mapping`, `is_mappable_io`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceCategory`。属性 `category_id`, `description`, `name`, `parent_category`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceCollection`。方法 `__len__()`, `get_devices_of_vendor(vendor)`。属性 `vendors`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceConnector`。属性 `parent`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceConnector2`。属性 `io_always_mapping`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceConnectorSet`。方法 `by_id(id)`, `contains(element)`, `contains(id)`, `contains(visible_name)`, `get_device_object()`。属性 `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceDescription`。属性 `device_id`, `device_info`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceDescription2`。属性 `connectors`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceFamily`。属性 `description`, `family_id`, `name`, `parent_family`, `sub_families`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceGroup`。方法 `check_cyclic_membership(new_group_member)`。属性 `flags`, `group_members`, `name`, `user_members`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceGroupList`。方法 `add(name)`, `clear()`, `remove(name)`。属性 `Item`, `Item`, `__len__`, `flags`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceInfo`。属性 `categories`, `custom`, `description`, `families`, `name`, `order_number`, `vendor`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceInfo2`。属性 `default_instance_name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject`。方法 `add(name, device, module)`, `add(name, type, id, version, module)`, `disable()`, `enable()`, `get_address()`, `get_device_identification()`, `get_gateway()`, `get_simulation_mode()`, `insert(name, index, device, module)`, `insert(name, index, type, id, version, module)`, `is_enabled()`, `plug(name, device, module)`, `plug(name, type, id, version, module)`, `set_gateway_and_address(gateway, address)`, `set_gateway_and_address(stGateway, address)`, `set_simulation_mode(simulation)`, `unplug()`, `update(device, module)`, `update(type, id, version, module)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject2`。方法 `get_module_identification()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject3`。方法 `allowed_interfaces_at(index)`。属性 `connectors`, `device_parameters`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject4`。方法 `export_io_mappings_as_csv(file_path)`, `get_device_communication_settings()`, `import_io_mappings_from_csv(file_path)`, `set_gateway_and_address(gateway, address)`, `set_gateway_and_device_name(gateway, device_name)`, `set_gateway_and_device_name(gateway, device_name)`, `set_gateway_and_device_name(gateway_guid, device_name)`, `set_gateway_and_ip_address(gateway, ip_address)`, `set_gateway_and_ip_address(gateway, ip_address)`, `set_gateway_and_ip_address(gateway, ip_address, port)`, `set_gateway_and_ip_address(gateway, ip_address, port)`, `set_gateway_and_ip_address(gateway, ip_address, port)`, `set_gateway_and_ip_address(gateway, ip_address, port)`, `set_gateway_and_ip_address(gateway_guid, ip_address)`, `set_gateway_and_ip_address(gateway_guid, ip_address, port)`, `set_gateway_and_ip_address(gateway_guid, ip_address, port)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject5`。属性 `driver_info`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObject6`。属性 `allow_symbolic_var_access_in_sync_with_iec_cycle`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceObjectMarker`。属性 `is_device`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceParameter`。方法 `get_device_object()`。属性 `channel_type`, `diagnostic_type`, `downloaded_with_ioconfig`, `id`, `iec_type`, `name`, `offline_access_rights`, `online_access_rights`, `param_type`, `section`, `type_string`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceParameterSet`。方法 `by_id(id)`, `contains(id)`, `contains(name)`, `contains(parameter)`, `get_device_object()`。属性 `Item`, `parent`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceRepository`。方法 `create_device_identification(type, id, version)`, `create_module_identification(type, id, version, module_id)`, `get_all_devices()`, `get_all_devices(device_id)`, `get_all_devices(device_id, source)`, `get_all_devices(name, source)`, `get_all_devices(source)`, `get_all_vendor_descriptions()`, `get_all_vendor_descriptions(source)`, `get_device(device_id)`, `get_device_category(category)`, `get_device_category(category_id)`, `get_device_family(family)`, `get_vendor_description(vendor_id)`, `import_device(path, source, save_device_cache)`, `import_device(stream, source, source_path, save_device_cache)`, `import_vendor_description(path, source)`, `import_vendor_description(stream, source, source_path)`, `rebuild_device_cache()`, `remove_device(device_id, source, save_device_cache)`, `remove_vendor_description(vendor_id, source)`, `save_device_cache()`。属性 `sources`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceRepository2`。方法 `import_device(path, source, converter_factory_guid, save_device_cache)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceUser`。方法 `set_password(password)`。属性 `flags`, `name`, `password_hash`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceUserList`。方法 `add(name)`, `clear()`, `remove(name)`。属性 `Item`, `Item`, `__len__`, `flags`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDeviceUserManagement`。方法 `download()`, `load(element)`, `load(xml_or_file_name)`, `reload_from_project()`, `save()`, `save(file_name)`, `save(writer)`, `store_to_project()`, `upload()`。属性 `groups`, `online_device`, `users`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDirectoryInfo`。属性 `additional_dir_info`, `creation_time`, `is_directory`, `is_file`, `last_access_time`, `last_modification_time`, `name`, `size`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptDriverInfo`。方法 `set_bus_cycle_task(name)`, `set_bus_cycle_task(object_guid)`, `set_bus_cycle_task(task)`。属性 `always_update_variables`, `behaviour_for_outputs_on_stop`, `bus_cycle_task_by_guid`, `bus_cycle_task_by_name`, `can_set_io_application`, `enable_diagnosis`, `generate_force_variables`, `io_application`, `show_io_warnings_as_errors`, `update_ios_while_in_stop`, `user_program_for_stop_reset_behaviour`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptEnumerationDataElement`。方法 `read_online_enum_value(nTimeout)`, `write_online_value(value)`。属性 `allowed_values`, `enum_value`, `value_index`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptEnumerationValue`。属性 `description`, `identifier`, `index`, `parent`, `value`, `visible_name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExplicitConnectorObject`。方法 `add(name, device, module)`, `add(name, type, id, version, module)`, `allowed_interfaces_at(index)`, `insert(name, index, device, module)`, `insert(name, index, type, id, version, module)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExplicitConnectorObject2`。方法 `export_io_mappings_as_csv(file_path)`, `import_io_mappings_from_csv(file_path)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExplicitConnectorObjectMarker`。属性 `is_explicit_connector`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExternalFileObject`。方法 `calculate_checksum()`, `change_modes(reference_mode, auto_update_mode)`, `create_edit_path()`, `get_data()`, `get_data(filename)`, `get_data(stream)`, `update()`。属性 `auto_update_mode`, `file_path`, `last_modification`, `length`, `reference_mode`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExternalFileObjectContainer`。方法 `create_external_file_object(file_path, name, reference_mode, auto_update_mode)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptExternalFileObjectMarker`。属性 `is_external_file_object`, `may_contain_external_file_objects`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptFactoryPermission`。属性 `factory_guid`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGateway`。方法 `find_address_by_ip(address, port)`, `find_address_by_ip(ip_or_name, port)`, `get_cached_network_scan_result()`, `perform_network_scan()`。属性 `config_params`, `gateway_driver`, `guid`, `name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGatewayDriver`。属性 `gateway_parameters`, `guid`, `name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGatewayDrivers`。方法 `find_with_name(name)`。属性 `Item`, `Item`, `default_driver`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGatewayParameterDescription`。方法 `validate(value)`。属性 `default_value`, `description`, `id`, `name`, `parameter_type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGatewayParameterDescriptions`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGateways`。方法 `add_new_gateway(name, parameters, driver, gateway_guid)`, `convert_gateway_parameter(parameter, paramType)`, `find_with_name(name)`, `remove_gateway(gateway)`, `remove_gateway(guid)`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGroup`。方法 `add_member(member)`, `get_group_members()`, `get_user_members(recursive)`, `has_member(member)`, `remove()`, `remove_member(member)`, `rename(newname)`。属性 `grouplist`, `is_everyone_group`, `is_owner_group`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptGroupList`。方法 `create(name)`。属性 `Item`, `Item`, `everyone_group`, `owner_group`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptIecLanguageMemberContainer`。方法 `create_action(name, language)`, `create_method(name, return_type, language)`, `create_property(name, return_type, language)`, `create_transition(name, language)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptIecLanguageObjectContainer`。方法 `create_dut(name, type, baseType)`, `create_gvl(name)`, `create_interface(name, baseInterfaces)`, `create_pou(name, type, language, return_type, base_type, interfaces)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImagePoolItem`。属性 `filepath`, `id`, `linktype`, `updatemode`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImagePoolItems`。方法 `__len__()`, `add(id, path, linktype, updateMode)`, `move(indexSrc, indexDst)`, `remove(id)`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImagePoolMarker`。属性 `is_imagepool`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImagePoolObject`。属性 `download_only_used_images`, `imagepool_is_internal`, `images`, `symboltextlist`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImagePoolObjectContainer`。方法 `create_imagepool(name)`, `get_global_imagepool()`。属性 `has_global_imagepool`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptImplementationLanguages`。属性 `cfc`, `fbd`, `instruction_list`, `ladder`, `page_oriented_cfc`, `sfc`, `st`, `uml_statechart`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptIoMapping`。属性 `automatic_iec_address`, `manual_iec_address`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptIoVariableMapping`。属性 `Id`, `default_variable`, `mapping_creates_variable`, `maps_to_existing_variable`, `variable`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibManObject`。方法 `add_library(name)`, `add_placeholder(name, default_resolution)`, `get_libraries(recursive)`, `remove_library(name)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibManObject2`。方法 `add_library(library)`, `add_placeholder(name, default_resolution)`。属性 `references`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibManObjectContainer`。方法 `get_library_manager()`。属性 `has_library_manager`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibManObjectMarker`。属性 `is_libman`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibraryParameters`。方法 `__len__()`。属性 `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibraryReference`。方法 `get_dependencies()`。属性 `hide_when_referenced_as_depencency`, `id`, `is_managed`, `is_placeholder`, `name`, `namespace`, `optional`, `parameters`, `publish_symbols_in_container`, `qualified_only`, `system_library`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptLibraryReferences`。方法 `__len__()`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptManagedLibraryReference`。属性 `managed_library`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptMappableDeviceParameterSet`。属性 `io_always_mapping`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptMessage`。方法 `call_details_handler()`。属性 `FontColor`, `has_details_handler`, `icon`, `length`, `number`, `object`, `position`, `position_offset`, `position_text`, `prefix`, `project`, `severity`, `text`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModule`。属性 `iec_declaration`, `inst_refs`, `ios`, `is_param_page_disabled`, `is_toplevel_page_disabled`, `meta_data`, `name`, `parameters`, `proxies`, `qualified_name`, `slots`, `toplevel_info`, `var_arrays`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModule2`。属性 `alarm_generator_data`, `device_generator_data`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleAlarmGeneratorData`。属性 `set_alarms`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleCustomTaskInfo`。属性 `interval`, `is_shared`, `is_update_ios`, `method_name`, `priority`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleDeclaration`。属性 `decltext`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleDeviceGeneratorData`。属性 `generated_device_parameters`, `generated_devices`, `generated_inst_refs`, `generated_ios`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleGeneratedDevice`。属性 `device_id`, `device_identification_id`, `device_module_id`, `device_type`, `device_version`, `flexible_wildcard_maximum`, `parent_device_id`, `wildcard_description`, `wildcard_type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleGeneratedDeviceParameter`。属性 `add_parameter_name`, `add_parameter_type`, `connected_connector_id`, `connected_element_path`, `connected_parameter_id`, `internal_id`, `set_parameter_value`, `target_id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleGeneratedIO`。属性 `connected_connector_id`, `connected_element_path`, `connected_parameter_id`, `demanded_description`, `demanded_properties`, `io_id`, `parent_id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleGeneratedInstRef`。属性 `demanded_description`, `demanded_properties`, `inst_ref_id`, `parent_id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleIECDecl`。属性 `is_fb`, `is_interface`, `is_method`, `is_other`, `is_struct`, `is_union`, `name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleInstRef`。方法 `get_connected_instances()`。属性 `array_size_var_path`, `description`, `id`, `is_interface_type`, `is_multi`, `is_single`, `max_connections`, `min_connections`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleInstRefInstance`。方法 `set_connected_instances(listInstances)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleInstanceObject`。属性 `inst_refs`, `ios`, `is_submodule`, `module`, `name`, `parameters`, `parent_instance`, `parent_slot`, `slots`, `toplevel_info`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleInstanceObject2`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleIo`。方法 `get_display_mapping()`。属性 `description`, `id`, `is_input`, `is_output`, `name`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleIoInstance`。方法 `set_direct_mapping(other)`, `set_expression_mapping(expression)`, `set_io_channel_mapping(channel)`, `set_missing_mapping()`, `set_void_mapping()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleMetaData`。属性 `category`, `default_inst_name`, `description`, `inst_prefix`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleParameter`。方法 `get_value()`。属性 `description`, `id`, `name`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleParameter2`。属性 `maximum`, `minimum`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleParameterInstance`。方法 `set_value(value)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleProxy`。属性 `id`, `iec_declaration`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleReferenceObject`。属性 `target`, `target_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleReferenceObject2`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleRepository`。方法 `add_reference_instance(scriptObj, scriptSlot, index)`, `add_submodule_instance(stInstanceName, scriptMd, scriptSlot, index)`, `add_toplevel_instance(stInstanceName, scriptMd)`, `find_module(stQualifiedName)`, `get_all_instances()`, `get_all_modules()`, `get_compatible_modules(slot)`, `get_toplevel_instances()`, `get_toplevel_modules()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleRepository2`。方法 `load_wildcard_setting(stFileName)`, `set_generator(stGenGuid, bEnable)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleRepository3`。方法 `create_module_declaration_object(stDeclObjectName, stDeclObjectText)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleRepository4`。方法 `generate()`, `generate_and_login()`, `scan_all_modules()`, `update_all_module_instances()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleSetAlarm`。属性 `alarm_class`, `alarm_id`, `comparer`, `deactivation`, `expression`, `higher_prio_alarm_id`, `hysteresis`, `include_limit_1`, `include_limit_2`, `inside_range`, `latch_var_1`, `latch_var_2`, `limit_expression_1`, `limit_expression_2`, `message`, `module_call_flags`, `pending_time`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleSetAlarm2`。属性 `latch_vars`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleSlot`。属性 `default_inst_name`, `id`, `inst_prefix`, `is_multi`, `is_reference_slot`, `is_single`, `is_submodule_slot`, `max_connections`, `min_connections`, `pragmas`, `role`, `type`, `var_array_size_path`, `var_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleSlotInstance`。属性 `connected_ref_modules`, `connected_sub_modules`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleStdTaskInfo`。属性 `description`, `is_create_if_missing`, `is_readonly`, `is_update_ios`, `name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleToplevelInfo`。方法 `get_home()`, `get_standard_task_high()`, `get_standard_task_low()`, `get_standard_task_medium()`。属性 `custom_tasks`, `gvl_name`, `pragmas`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleToplevelInfoInstance`。方法 `set_home(stHome)`, `set_standard_task_high(stTaskName)`, `set_standard_task_low(stTaskName)`, `set_standard_task_medium(stTaskName)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptModuleVarArray`。属性 `array_size_var_path`, `id`, `instance_name`, `pragmas`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject`。方法 `export_xml(reporter, path, recursive)`, `get_name(resolve_localized_display_name)`, `import_xml(reporter, dataOrPath)`, `move(new_parent, new_index)`, `move(new_parent, new_index)`, `remove()`, `rename(stNewName)`。属性 `embedded_object_types`, `guid`, `index`, `is_folder`, `parent`, `type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject2`。方法 `export_native(destination, recursive, profile_name, reporter)`, `export_xml(reporter, path, recursive, export_folder_structure)`, `import_native(filename, filter, handler)`, `import_native(filenames, filter, handler)`, `import_xml(reporter, dataOrPath, import_folder_structure)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject3`。方法 `create_folder(foldername)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject4`。方法 `export_xml(reporter, path, recursive, export_folder_structure, declarations_as_plaintext)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject5`。方法 `export_xml(path, recursive, export_folder_structure, declarations_as_plaintext)`, `export_xml(reporter, path, recursive, export_folder_structure, declarations_as_plaintext)`, `get_signature_crc(application, default_value)`, `import_xml(conflictResolve, dataOrPath, import_folder_structure)`, `import_xml(dataOrPath, import_folder_structure)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObject6`。属性 `build_properties`, `effectively_excluded_from_build`, `exclusion_from_build_is_inherited`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObjectFactories`。方法 `search_factories_for(typeguid)`。属性 `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObjectFactory`。属性 `description`, `guid`, `name`, `object_namespace`, `object_type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObjectPermission`。方法 `check_permission_extended()`。属性 `access_kind`, `target_object`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObjectWithTextualDeclaration`。属性 `textual_declaration`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptObjectWithTextualImplementation`。属性 `textual_implementation`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnline`。方法 `create_online_application(application)`。属性 `UNFORCE`, `UNFORCE_RESTORE`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnline2`。方法 `create_online_device(device)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnline3`。方法 `clear_all_credentials()`, `set_default_credentials(username, password)`, `set_specific_credentials(target, username, password)`。属性 `auth_fallback_modes`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnline4`。属性 `gateway_drivers`, `gateways`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineApplication`。方法 `create_boot_application()`, `force_prepared_values()`, `get_forced_expressions()`, `get_prepared_expressions()`, `get_prepared_value(expression)`, `login(change_option, delete_foreign_apps)`, `logout()`, `read_value(expression)`, `read_values(expressions)`, `read_values(expressions)`, `set_prepared_value(expression, value)`, `set_unforce_value(expression, restore)`, `source_download()`, `start()`, `stop()`, `unforce_all_values()`, `write_prepared_values()`。属性 `application_state`, `is_logged_in`, `operation_state`, `timeout`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineApplication2`。方法 `get_online_device()`, `reset(reset_option, force_kill)`。属性 `application`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineDevice`。方法 `reset_origin()`。属性 `device`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineDevice2`。方法 `connect()`, `create_user_management(load_from_project)`, `disconnect()`, `forced_disconnect()`。属性 `connected`, `current_logged_on_username`, `shared_connected`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineDevice3`。方法 `download_source(additional_items)`, `download_source(additional_items)`, `download_source(bCompact, additional_items)`, `download_source(bCompact, additional_items)`, `upload_source(archive_path)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineDevice4`。方法 `create_directory(remote_directory)`, `delete_directory(remote_directory, recursive)`, `delete_file(remote_file)`, `download_file(local_file, remote_file, force_overwrite)`, `get_file_list_of_directory(remote_directory)`, `rename_directory(old_name, new_name)`, `rename_file(old_name, new_name)`, `upload_file(remote_file, local_file, force_overwrite)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptOnlineDevice5`。方法 `activate_license(ticket, url, license_names)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptPermission`。方法 `check_permission(group)`, `check_permission(silent)`, `check_set_permission_state(group, state, silent)`, `get_permission_state(group, resolve_effective, resolve_inherited)`, `set_permission_state(group, state)`。属性 `type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptPermissionTypes`。属性 `commandexecution`, `objectaccess`, `objectfactory`, `usermanagement`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptPlaceholderReference`。方法 `get_redirection()`, `set_redirection(fixed_resolution)`。属性 `default_resolution`, `effective_resolution`, `is_redirected`, `placeholder_name`, `resolution_info`, `resolver_guid`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptPouObjectCollection`。方法 `__len__()`, `add(pou_name, comment)`, `insert(index, pou_name, comment)`, `remove(index)`, `remove(pou_name)`, `replace(index, pou_name, comment)`。属性 `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject`。方法 `close()`, `document(objects)`, `document(objects)`, `export_xml(reporter, objects, path, recursive)`, `import_xml(reporter, dataOrPath)`, `save()`, `save_archive(path)`, `save_as(path, password)`。属性 `active_application`, `dirty`, `library`, `path`, `primary`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject2`。方法 `export_native(objects, destination, recursive, one_file_per_subtree, profile_name, reporter)`, `export_xml(reporter, objects, path, recursive, export_folder_structure)`, `import_native(filename, filter, handler)`, `import_native(filenames, filter, handler)`, `import_xml(reporter, dataOrPath, import_folder_structure)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject3`。方法 `login(username, password)`, `logout()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject4`。属性 `user_management`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject5`。方法 `check_all_pool_objects()`, `clean_all()`, `generate_runtime_system_files(destination_directory, generate_m4, generate_c)`, `get_project_info()`, `save_as_compiled_library(destination_name)`。属性 `has_project_info`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject6`。方法 `create_folder(foldername)`, `create_folder(foldername, structured_view)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject7`。方法 `export_xml(reporter, objects, path, recursive, export_folder_structure, declarations_as_plaintext)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject8`。方法 `save_archive(path, additional_categories)`, `save_archive(path, additional_categories)`, `save_archive(path, additional_files, additional_categories)`, `save_archive(path, additional_files, additional_categories)`, `save_archive(path, comment, additional_categories)`, `save_archive(path, comment, additional_files, additional_categories)`, `save_archive(path, comment, additional_files, additional_categories)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProject9`。方法 `export_doc(path, ext_path, formatting)`, `export_xml(objects, path, recursive, export_folder_structure, declarations_as_plaintext)`, `export_xml(reporter, objects, path, recursive, export_folder_structure, declarations_as_plaintext)`, `import_xml(conflictResolve, dataOrPath, import_folder_structure)`, `import_xml(dataOrPath, import_folder_structure)`, `save_archive(path, comment, additional_files, additional_categories)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjectArchiveCategories`。属性 `Item`, `Item`, `all`, `bootproject`, `compileinfo`, `default`, `devices`, `fdt`, `images`, `libraries`, `libraryprofile`, `none`, `options`, `visualprofile`, `visualstyles`, `visuextensions`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjectArchiveCategory`。属性 `description`, `guid`, `name`, `selected_by_default`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjectDeviceExtension`。方法 `add(name, device, module)`, `add(name, type, id, version, module)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjectInfoMarker`。属性 `is_project_info`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjectInfoObject`。方法 `change_accessor_generation(generate_accessors)`。属性 `author`, `categories`, `company`, `default_namespace`, `description`, `dongle_licencing_active`, `dongle_licensing_activation_mail`, `dongle_licensing_activation_url`, `dongle_licensing_firm_code`, `dongle_licensing_product_code`, `generate_accessors`, `released`, `title`, `values`, `version`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjects`。方法 `create(path, primary)`, `get_by_path(path)`, `open(path, password, primary)`, `open_archive(archivefile, projectpath, overwrite, password)`。属性 `all`, `primary`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjects2`。方法 `convert(path, output_path, converter, primary)`, `convert(path, output_path, converter, primary)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjects3`。方法 `open(path, encryption_password, session_user, session_password, primary)`, `open_archive(archivefile, projectpath, overwrite, encryption_password, session_user, session_password)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptProjects4`。方法 `open(path, encryption_password, session_user, session_password, primary, update_flags, allow_readonly)`, `open_archive(archivefile, projectpath, overwrite, encryption_password, session_user, session_password, update_flags)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptRangeDataElement`。属性 `max_value`, `min_value`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptRepositorySource`。属性 `is_internal`, `location_url`, `name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptRepositorySourceList`。方法 `__len__()`, `add(name, location_url)`, `move(source, index)`, `remove(source)`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptScanTargetDescription`。属性 `address`, `block_driver`, `block_driver_address`, `device_id`, `device_name`, `locked_in_cache`, `parent_address`, `type_name`, `vendor_name`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigObject`。方法 `check_effective_direct_io_access()`, `get_all_datatypes(compile)`, `get_all_signatures(compile)`, `get_direct_io_obstacle_explanations(obstacles)`, `get_only_configured_datatypes()`, `get_only_configured_signatures()`, `get_symbol_configuration_xsd()`。属性 `available_client_side_layout_calculators`, `client_side_layout_calculator`, `client_side_layout_calculator_guid`, `content_feature_flags`, `effective_content_feature_flags`, `effective_symbol_attribute_filter_type`, `effective_symbol_comment_filter_type`, `enable_direct_io_access`, `symbol_attribute_filter_data`, `symbol_attribute_filter_type`, `symbol_comment_filter_type`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigObjectMarker`。属性 `is_symbol_config`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigSignature`。属性 `full_qualified_name`, `library_id`, `name`, `namespace_path`, `variables`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigSignatureCollection`。方法 `__len__()`, `find(name, library_id)`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigVariable`。属性 `alias_type`, `attribute_access`, `comment`, `configured_access`, `effective_access`, `exported_via_attribute`, `full_qualified_base_type`, `maximal_access`, `name`, `type`, `type_library_id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptSymbolConfigVariableCollection`。方法 `__len__()`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTaskConfigObject`。方法 `create_task(name)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTaskConfigObjectMarker`。属性 `is_task_configuration`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTaskObject`。属性 `core_binding`, `event`, `event_pou_guid`, `external_event`, `interval`, `interval_unit`, `kind_of_task`, `name`, `parent_synchron_task`, `pous`, `priority`, `watchdog`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTaskObjectMarker`。属性 `is_task`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextDocument`。方法 `append(text)`, `get_line(lineno)`, `insert(lineno, lineoffset, text)`, `insert(offset, text)`, `remove(lineno, lineoffset, length)`, `remove(offset, length)`, `replace(lineno, lineoffset, length, newtext)`, `replace(new_text)`, `replace(offset, length, newtext)`, `replace_line(lineno, line)`。属性 `length`, `linecount`, `text`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextListItemsCollection`。方法 `__len__()`, `add(id, defaulttext)`, `remove(id)`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextListMarker`。属性 `is_textlist`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextListObject`。方法 `addlanguage(language)`, `checkids()`, `export(exportfile)`, `exportonlydifference(importfile, exportfile)`, `getlanguage(index)`, `importfile(importfile)`, `importreplacementfile(importfile)`, `languagecount()`, `removelanguage(language)`, `removeunusedids()`, `updatetextids()`。属性 `rows`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextListObjectContainer`。方法 `create_textlist(name)`, `get_global_textlist()`。属性 `has_global_textlist`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextListRow`。方法 `languagetext(index)`, `languagetextcount()`, `setdefaulttext(defaulttext)`, `setlanguagetext(language, text)`。属性 `defaulttext`, `id`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTextualObjectMarker`。属性 `has_textual_declaration`, `has_textual_implementation`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptTreeObject`。方法 `find(name, recursive)`, `find(names)`, `get_children(recursive)`。属性 `handle`, `is_root`, `project`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptUI`。方法 `browse_directory_dialog(message, path, root_folder, new_folder_button)`, `choose(message, options, initial_selection, cancellable, message_key, arguments)`, `error(message, message_key, arguments)`, `info(message, message_key, arguments)`, `open_file_dialog(title, filename, directory, filter, filter_index, default_extension, stateguid, multiselect, check_file_exists, check_path_exists)`, `prompt(message, choice, default_result, store_description, store_key, message_key, arguments)`, `query_credentials(message, username, password, cancellable)`, `query_password(message, password, cancellable)`, `query_string(message, text, multi_line, cancellable)`, `reset_stored_result(store_key)`, `save_file_dialog(title, filename, directory, filter, filter_index, default_extension, stateguid, check_file_exists, check_path_exists, check_overwrite, check_create)`, `select_many(message, choice, result, items, message_key, arguments)`, `warning(message, message_key, arguments)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptUser`。方法 `change_password(old_password, new_password)`, `check_password(password)`, `remove()`, `rename(newname)`。属性 `active`, `fullname`, `groups`, `userlist`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptUserList`。方法 `create(name)`。属性 `Item`, `Item`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptUserManagement`。方法 `check_available(type)`, `get_command_permission(command)`, `get_command_permission(commandguid)`, `get_factory_permission(factory)`, `get_factory_permission(factoryguid)`, `get_object_permission(obj, kind)`, `get_user_management_permission()`, `login(username, password)`, `logout()`。属性 `groups`, `logged_on_user`, `login_time`, `project`, `types`, `users`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptUserOrGroup`。方法 `add_to(parent)`, `remove_from(parent)`。属性 `description`, `id`, `is_group`, `is_user`, `name`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptValueDataElement`。方法 `read_online_value(nTimeOut)`, `write_online_value(value)`。属性 `base_type`, `default_value`, `value`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptVendorDescription`。方法 `get_family(family_id)`。属性 `families`, `vendor_id`, `vendor_info`, `version`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptVendorInfo`。属性 `addresses`, `faxes`, `mail_addresses`, `name`, `phones`, `web_addresses`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.IScriptWatchdog`。属性 `enabled`, `sensitivity`, `time`, `time_unit`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ISystem`。方法 `delay(milliseconds)`, `exit(exitcode)`, `get_messages(category)`, `get_messages(category)`, `process_messageloop()`, `write_message(severity, stMessage, obj, position, length)`。属性 `executable_filename`, `prompt_answers`, `trace`, `ui_present`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ISystem2`。方法 `execute_on_primary_thread(code, async)`。属性 `commands`, `factories`, `prompt_handling`, `ui`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ISystem3`。方法 `clear_messages(category)`, `get_message_categories(bActive)`, `get_message_category_description(category)`, `get_message_objects(category, severities)`, `get_message_objects(category, severities)`, `write_message(severity, stMessage, obj)`, `write_message(severity, stMessage, obj, position, length)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ISystem4`。方法 `progress_absolute(item, absolute_progress)`, `progress_start(description, items, unit)`, `progress_step(item, completed)`。属性 `abort_autocheck`, `abortable`, `aborting`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ImageLinkType`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.MultipleChoiceSelector`。方法 `.ctor(object, method)`, `BeginInvoke(choices, callback, object)`, `EndInvoke(result)`, `Invoke(choices)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.NativeImportFilter`。方法 `.ctor(object, method)`, `BeginInvoke(name, guid, type, path, callback, object)`, `EndInvoke(result)`, `Invoke(name, guid, type, path)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.NativeImportResolve`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.NativeImportResult`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.PieceOfCode`。方法 `.ctor(object, method)`, `BeginInvoke(callback, object)`, `EndInvoke(result)`, `Invoke()`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.PouType`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.PromptChoiceFilter`。方法 `.ctor(object, method)`, `BeginInvoke(choice, callback, object)`, `EndInvoke(result)`, `Invoke(choice)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.PromptHandling`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ScriptSymbolConfigInvalidObjectException`。方法 `.ctor(stMessage)`。
- `_3S.CoDeSys.ScriptEngine.BasicFunctionality.ValuesFailedException`。方法 `.ctor(failed_expressions)`。属性 `failed_expressions`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.CreateImportError`。方法 `.ctor(object, method)`, `BeginInvoke(formatMessage, args, callback, object)`, `EndInvoke(result)`, `Invoke(formatMessage, args)`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.ExtendedObjectCreator`1`。方法 `.ctor(object, method)`, `BeginInvoke(baseObject, callback, object)`, `EndInvoke(result)`, `Invoke(baseObject)`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.GetPythonTypeFromType`。方法 `.ctor(object, method)`, `BeginInvoke(classOrEnum, callback, object)`, `EndInvoke(result)`, `Invoke(classOrEnum)`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.IScriptEngineOEMCustomization`。方法 `CustomizeCheckAssemblyAccess(executor, assembly, originalChecker, errorThrower, defaultMessage)`, `CustomizeCreateExtendedObject(engine, baseObject, defaultCreator)`, `CustomizeLoadDrivers(executor, originalDrivers, filter)`, `CustomizePrepareType(engine, classOrEnum, defaultFactory)`, `CustomizeProvideObjectForScript(executor, name, value, suppress)`, `CustomizeScriptExecutorCreation(engine, parameters)`, `OnAfterCompiled(executor, args)`, `OnAfterCompiling(executor, args)`, `OnAfterExecuted(executor, args)`, `OnAfterExecuting(executor, args)`, `OnBeforeCompiled(executor, args)`, `OnBeforeCompiling(executor, args)`, `OnBeforeExecuted(executor, args)`, `OnBeforeExecuting(executor, args)`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.IScriptExecutorCreationArguments`1`。属性 `ExecName`, `ExecutorFlags`, `Factory`, `Prefix`, `PythonInterpreterOptions`, `SearchPath`, `Version`。
- `_3S.CoDeSys.ScriptEngine.OEMCustomization.ScriptExecutorFactory`1`。方法 `.ctor(object, method)`, `BeginInvoke(parameters, callback, object)`, `EndInvoke(result)`, `Invoke(parameters)`。

### ScriptDriverSoftMotion.plugin 4.2.0.0

安装相对路径 `PlugIns\16c29ebf-40a2-4a16-91b5-b15f8c6247ab\4.2.0.0\ScriptDriverSoftMotion.plugin.dll`。SHA-256 `02E5114DCAD9347C81B43BB1D7088708C2D331C9BC1291B59A60B65E579050FB`。

- `_3S.CoDeSys.ScriptDriverSoftMotion.IScriptSoftMotionProfileMgr`。方法 `set_newest_version()`。属性 `available_versions`, `current_version`。
- `_3S.CoDeSys.ScriptDriverSoftMotion.ScriptDriverSoftMotion`。方法 `.ctor()`, `OnDriverLoad(executor)`。

### ScriptDriverOnline.plugin 3.5.11.0

安装相对路径 `PlugIns\30979db2-a205-4067-80b1-c99b1c3dfbf3\3.5.11.0\ScriptDriverOnline.plugin.dll`。SHA-256 `DCB63D8E16C56D672A8363A44AA9755A35C804405813816DCAA41E34C01BE9FF`。

- `_3S.CoDeSys.ScriptDriverOnline.ScriptDeviceGroupList`。方法 `GetEnumerator()`, `__len__()`, `add(stName)`, `clear()`, `remove(stName)`。属性 `Item`, `Item`, `flags`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptDeviceUserList`。方法 `GetEnumerator()`, `__len__()`, `add(name)`, `clear()`, `remove(name)`。属性 `Item`, `Item`, `flags`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptDriverOnline`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptGatewayDrivers`。方法 `.ctor()`, `GetEnumerator()`, `__contains__(item)`, `__len__()`, `find_with_name(name)`。属性 `Item`, `Item`, `default_driver`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptGatewayParameterDescription`。方法 `.ctor(description)`, `validate(value)`。属性 `default_value`, `description`, `id`, `name`, `parameter_type`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptGatewayParameterDescriptions`。方法 `.ctor(driver)`, `GetEnumerator()`, `__contains__(item)`, `__len__()`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptDriverOnline.ScriptScanTargetDescription`。方法 `ToString()`, `Wrap(desc)`。属性 `address`, `block_driver`, `block_driver_address`, `device_id`, `device_name`, `locked_in_cache`, `parent_address`, `type_name`, `vendor_name`。

### ScriptDriverOnline.plugin 1.9.1.6

安装相对路径 `PlugIns\5f1b495e-ddb5-4118-96f9-987784f0f277\1.9.1.6\ScriptDriverOnline.plugin.dll`。SHA-256 `85D9845CF404DD938824588C055371CD500A8DA4CDA4538D6B224191CD7ECD57`。

- `Inovance.InoPro.InoScriptDrivers.Online.ScriptDeviceGroupList`。方法 `GetEnumerator()`, `__len__()`, `add(stName)`, `clear()`, `remove(stName)`。属性 `Item`, `Item`, `flags`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptDeviceUserList`。方法 `GetEnumerator()`, `__len__()`, `add(name)`, `clear()`, `remove(name)`。属性 `Item`, `Item`, `flags`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptDriverOnline`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptGatewayDrivers`。方法 `.ctor()`, `GetEnumerator()`, `__contains__(item)`, `__len__()`, `find_with_name(name)`。属性 `Item`, `Item`, `default_driver`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptGatewayParameterDescription`。方法 `.ctor(description)`, `validate(value)`。属性 `default_value`, `description`, `id`, `name`, `parameter_type`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptGatewayParameterDescriptions`。方法 `.ctor(driver)`, `GetEnumerator()`, `__contains__(item)`, `__len__()`。属性 `Item`, `Item`。
- `Inovance.InoPro.InoScriptDrivers.Online.ScriptScanTargetDescription`。方法 `ToString()`, `Wrap(desc)`。属性 `address`, `block_driver`, `block_driver_address`, `device_id`, `device_name`, `locked_in_cache`, `parent_address`, `type_name`, `vendor_name`。
- `Inovance.InoPro.InoScriptDrivers.PythonTestService.SearchTreeTableView`。方法 `.ctor()`, `FindTreeListView(items)`, `FindTreeTableView(items, bTreeTableViewVM)`, `GetCellValueInTreeTableView(name, row, col)`, `GetListViewCellValue(row, col)`, `GetTreeTableViewCellValue(row, col, bTreeTableViewVM)`。
- `Inovance.InoPro.InoScriptDrivers.PythonTestService.SocketService`。方法 `.ctor()`, `GetMessageParam(message, name, row, col)`, `IsOpenGetTableValueConfig(sfileName)`, `ServerResourceRelease()`, `StartService()`。属性 `Server`。

### ScriptDriverDeviceObject.plugin 3.5.11.0

安装相对路径 `PlugIns\7a807e44-1a24-49f1-9799-154dd253ac8e\3.5.11.0\ScriptDriverDeviceObject.plugin.dll`。SHA-256 `2B6B8793942823698CD4EC35766BCCAA7D6DBDE1630713E821E268356D14EA27`。

- `_3S.CoDeSys.ScriptDriverDeviceObject.DeviceObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptBaseDataElement`。方法 `Add(item)`, `Clear()`, `Contains(item)`, `CopyTo(array, arrayIndex)`, `Equals(obj)`, `Equals(other)`, `Equals(other)`, `GetEnumerator()`, `GetHashCode()`, `IndexOf(item)`, `Insert(index, item)`, `Remove(item)`, `RemoveAt(index)`, `__contains__(stIdentifier)`, `__contains__(sub_element)`, `contains(stIdentifier)`, `contains(sub_element)`, `read_online_enum_value(nTimeout)`, `read_online_value(nTimeOut)`, `write_online_value(valueToWrite)`, `write_online_value(valueToWrite)`。属性 `Count`, `IsReadOnly`, `Item`, `Item`, `allowed_values`, `base_type`, `bit_size`, `can_access_online`, `default_value`, `description`, `enum_value`, `has_sub_elements`, `identifier`, `io_mapping`, `is_enumeration`, `is_mappable_io`, `is_range_type`, `is_union`, `max_value`, `min_value`, `parameter`, `parent`, `unit`, `user_comment`, `value`, `value_index`, `visible_name`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptCompoundDataElement`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptCompoundDeviceParameter`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptConnectorSet`。方法 `Add(item)`, `Clear()`, `Contains(item)`, `CopyTo(array, arrayIndex)`, `Equals(other)`, `Equals(other)`, `Equals(other)`, `GetEnumerator()`, `GetHashCode()`, `IndexOf(item)`, `Insert(index, item)`, `Remove(item)`, `RemoveAt(index)`, `__contains__(id)`, `__contains__(item)`, `__contains__(visible_name)`, `by_id(id)`, `contains(id)`, `contains(item)`, `contains(visible_name)`, `get_device_object()`。属性 `Count`, `IsReadOnly`, `Item`, `Item`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptDataElement`。属性 `parameter`, `parent`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptDeviceParameter`。方法 `get_device_object()`。属性 `channel_type`, `diagnostic_type`, `downloaded_with_ioconfig`, `id`, `iec_type`, `name`, `offline_access_rights`, `online_access_rights`, `param_type`, `parameter`, `parent`, `section`, `type_string`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptDeviceParameterSet`。方法 `Add(item)`, `Clear()`, `Contains(item)`, `CopyTo(array, arrayIndex)`, `Equals(obj)`, `Equals(other)`, `Equals(other)`, `GetEnumerator()`, `GetHashCode()`, `IndexOf(item)`, `Insert(index, item)`, `Remove(item)`, `RemoveAt(index)`, `__contains__(id)`, `__contains__(name)`, `__contains__(parameter)`, `by_id(id)`, `contains(id)`, `contains(name)`, `contains(parameter)`, `get_device_object()`。属性 `Count`, `IsReadOnly`, `Item`, `Item`, `parent`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptDriverDeviceObject`。方法 `.ctor()`, `CreateDeviceId(iType, stId, stVersion)`, `CreateDeviceId(original)`, `CreateDeviceId(original)`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptDriverInfo`。方法 `set_bus_cycle_task(name)`, `set_bus_cycle_task(object_guid)`, `set_bus_cycle_task(task)`。属性 `always_update_variables`, `behaviour_for_outputs_on_stop`, `bus_cycle_task_by_guid`, `bus_cycle_task_by_name`, `can_set_io_application`, `enable_diagnosis`, `generate_force_variables`, `io_application`, `show_io_warnings_as_errors`, `update_ios_while_in_stop`, `user_program_for_stop_reset_behaviour`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptEnumDataElement`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptEnumDeviceParameter`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptEnumerationValue`。方法 `.ctor(parent, index, enumValue, value)`, `.ctor(parent, value)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `description`, `identifier`, `index`, `parent`, `value`, `visible_name`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptRangeDataElement`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptRangeDeviceParameter`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptRangeEnumDataElement`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptRangeEnumDeviceParameter`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptValueDataElement`。
- `_3S.CoDeSys.ScriptDriverDeviceObject.ScriptValueDeviceParameter`。

### ScriptDriverSymbolConfigObject.plugin 3.5.11.0

安装相对路径 `PlugIns\80717d89-16cc-4c0e-b0a2-8960d14e6de7\3.5.11.0\ScriptDriverSymbolConfigObject.plugin.dll`。SHA-256 `DF2A603DA3624940A906CEB67E62E0F0EA7561771D1DF65D9FCB0D3309FD74E3`。

- `_3S.CoDeSys.ScriptDriverSymbolConfigObject.ScriptDriverSymbolConfigObject`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverSymbolConfigObject.SymbolConfigObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。

### ScriptDriverLibManObject.plugin 3.5.11.0

安装相对路径 `PlugIns\88b8f003-7842-43cf-9635-79db56e614df\3.5.11.0\ScriptDriverLibManObject.plugin.dll`。SHA-256 `B624849581C8C40CFE9DBD2D7387FC058EDD7870A1F42827C12CF723FE8F526C`。

- `_3S.CoDeSys.ScriptDriverLibManObject.LibManObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverLibManObject.ScriptDriverLibManObject`。方法 `.ctor()`, `OnDriverLoad(executor)`, `Unwrap(scriptCategory)`, `Unwrap(scriptLibrary)`, `Unwrap(scriptManager)`, `Wrap(category)`, `Wrap(library)`, `Wrap(repository)`。

### ScriptDriverProjects.plugin 3.5.11.0

安装相对路径 `PlugIns\9fcfbd1c-b152-4bd8-8bc2-9773bb566084\3.5.11.0\ScriptDriverProjects.plugin.dll`。SHA-256 `3F2472C176F082477ECD8C940D0DAFFE2436A62EBFAFC84D8812661EF605A143`。

- `_3S.CoDeSys.ScriptDriverProjects.DefaultScriptTextDocumentProvider`。方法 `.ctor()`, `GetTextDocuments(mos, baseObject, declaration, implementation)`, `Recognizes(objectType, embeddedObjectTypes)`。
- `_3S.CoDeSys.ScriptDriverProjects.IgnoreReporter`。方法 `.ctor()`, `cancel(message)`, `skipped(typeName, serializableValueName)`, `warn(message)`。
- `_3S.CoDeSys.ScriptDriverProjects.NoScriptApplicationObject`。方法 `.ctor()`。属性 `is_application`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptApplication`。方法 `build()`, `clean()`, `create_boot_application(stFileName)`, `create_boot_application(stFileName, update_compile_info, write_visu_files)`, `create_task_configuration()`, `generate_code()`, `rebuild()`。属性 `is_active_application`, `is_application`, `is_online_change_possible`, `is_uptodate`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptDriverProjects`。方法 `.ctor()`, `CreateScriptObject(project, guid)`, `CreateScriptProject(project)`, `CreateScriptProject(project)`, `CreateScriptTextDocument(baseObject, getter, bReadOnly)`, `CreateScriptTextDocument(source)`, `CreateTextDocumentSource(baseObject, getter, bReadOnly)`, `OnDriverLoad(executor)`。属性 `ArchiveCategories`, `PrimaryScriptProject`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptExternalFileObject`。方法 `calculate_checksum()`, `change_modes(reference_mode, auto_update_mode)`, `create_edit_path()`, `get_data()`, `get_data(file_path)`, `get_data(stream)`, `update()`。属性 `auto_update_mode`, `file_path`, `last_modification`, `length`, `reference_mode`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptExternalFileObjectContainer`。方法 `create_external_file_object(file_path, name, reference_mode, auto_update_mode)`。属性 `may_contain_external_file_objects`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptExternalFileObjectMarker`1`。属性 `is_external_file_object`, `may_contain_external_file_objects`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptGroup`。方法 `CompareTo(other)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `ToString()`, `add_member(member)`, `add_to(parent)`, `get_group_members()`, `get_user_members(recursive)`, `has_member(member)`, `remove()`, `remove_from(parent)`, `remove_member(member)`, `rename(newname)`。属性 `description`, `grouplist`, `id`, `is_everyone_group`, `is_group`, `is_owner_group`, `is_user`, `name`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptGroupList`。方法 `CompareTo(other)`, `Equals(obj)`, `Equals(other)`, `GetEnumerator()`, `GetHashCode()`, `ToString()`, `create(name)`。属性 `Item`, `Item`, `everyone_group`, `owner_group`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptImplementationLanguages`。方法 `.ctor()`。属性 `cfc`, `fbd`, `instruction_list`, `ladder`, `page_oriented_cfc`, `sfc`, `st`, `uml_statechart`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptProjectArchiveCategories`。方法 `.ctor()`, `Add(item)`, `Clear()`, `Contains(item)`, `CopyTo(array, arrayIndex)`, `GetEnumerator()`, `IndexOf(item)`, `Insert(index, item)`, `Remove(item)`, `RemoveAt(index)`。属性 `Count`, `IsReadOnly`, `Item`, `Item`, `Item`, `all`, `bootproject`, `compileinfo`, `default`, `devices`, `fdt`, `images`, `libraries`, `libraryprofile`, `none`, `options`, `visualprofile`, `visualstyles`, `visuextensions`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptProjectArchiveCategory`。方法 `.ctor(rawCategory, typeGuid)`。属性 `description`, `guid`, `name`, `selected_by_default`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptProjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptTextDocument`。方法 `append(text)`, `get_line(lineno)`, `insert(lineno, lineoffset, text)`, `insert(offset, text)`, `remove(lineno, lineoffset, length)`, `remove(offset, length)`, `replace(lineno, lineoffset, length, newtext)`, `replace(new_text)`, `replace(offset, length, newtext)`, `replace_line(lineno, line)`。属性 `length`, `linecount`, `text`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptUser`。方法 `CompareTo(other)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `ToString()`, `add_to(parent)`, `change_password(old_password, new_password)`, `check_password(password)`, `remove()`, `remove_from(parent)`, `rename(newname)`。属性 `active`, `description`, `fullname`, `groups`, `id`, `is_group`, `is_user`, `name`, `project`, `user_management`, `userlist`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptUserList`。方法 `CompareTo(other)`, `Equals(obj)`, `Equals(other)`, `GetEnumerator()`, `GetHashCode()`, `ToString()`, `create(name)`。属性 `Item`, `Item`, `project`, `user_management`。
- `_3S.CoDeSys.ScriptDriverProjects.ScriptUserManagement`。方法 `CompareTo(other)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `ToString()`, `check_available(type)`, `get_command_permission(command)`, `get_command_permission(commandguid)`, `get_factory_permission(factory)`, `get_factory_permission(factoryguid)`, `get_object_permission(obj, kind)`, `get_user_management_permission()`, `login(username, password)`, `logout()`。属性 `groups`, `logged_on_user`, `login_time`, `project`, `types`, `users`。

### ScriptDriverVisuRelated.plugin 3.5.11.0

安装相对路径 `PlugIns\a9ac277e-1e42-4d3a-975a-34ef7a0779ef\3.5.11.0\ScriptDriverVisuRelated.plugin.dll`。SHA-256 `F61DAC01425A5355131EEB57A20A732D1DFCDD10B13DB3C4A3047D9A1DDDEAA8`。

- `_3S.CoDeSys.ScriptDriverVisuRelated.ImagePoolObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverVisuRelated.ScriptDriver`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverVisuRelated.TextListObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。

### ScriptDriverApplicationComposer.plugin 3.5.11.0

安装相对路径 `PlugIns\b78ea415-7479-4a4b-bd0f-0d4f7d10cfad\3.5.11.0\ScriptDriverApplicationComposer.plugin.dll`。SHA-256 `65441AA8CA674269C03A9722CA325DD011ED60D46566DC96066DF95C5E826E49`。

- `SDH.LanguageCode`。方法 `.ctor(stCode)`, `ToString()`。属性 `CountryOrRegion`, `FullName`, `Language`。
- `SDH.Predicate`1`。方法 `.ctor(object, method)`, `BeginInvoke(obj, callback, object)`, `EndInvoke(result)`, `Invoke(obj)`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ModuleDeclarationObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ModuleInstanceObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ModuleObjectExtender`。方法 `.ctor()`, `GetExtensions(extendedObject)`。属性 `ExtendableTypes`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.NoScriptApplicationComposerObject`。方法 `.ctor()`。属性 `is_module_declaration_object`, `is_module_instance_object`, `is_module_reference_object`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptDriverModuleRepositoryObject`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModule`。方法 `CreateScriptModule(md)`, `Equals(obj)`, `Equals(other)`, `Equals(other)`, `GetHashCode()`。属性 `Extender`, `Module`, `alarm_generator_data`, `device_generator_data`, `iec_declaration`, `inst_refs`, `ios`, `is_param_page_disabled`, `is_toplevel_page_disabled`, `meta_data`, `name`, `parameters`, `proxies`, `qualified_name`, `slots`, `toplevel_info`, `var_arrays`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleAlarmGeneratorData`。方法 `.ctor(decl, nProj)`, `Equals(other)`。属性 `set_alarms`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleCustomTaskInfo`。方法 `.ctor(customtask)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `interval`, `is_shared`, `is_update_ios`, `method_name`, `priority`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleDeclaration`。方法 `.ctor(nProj, gdMDO)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `decltext`, `is_module_declaration_object`, `is_module_instance_object`, `is_module_reference_object`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleDeviceGeneratorData`。方法 `.ctor(decl)`, `Equals(other)`。属性 `generated_device_parameters`, `generated_devices`, `generated_inst_refs`, `generated_ios`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleGeneratedDevice`。方法 `.ctor(decl)`, `Equals(other)`。属性 `device_id`, `device_identification_id`, `device_module_id`, `device_type`, `device_version`, `flexible_wildcard_maximum`, `parent_device_id`, `wildcard_description`, `wildcard_type`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleGeneratedDeviceParameter`。方法 `.ctor(decl, targetId)`, `Equals(other)`。属性 `add_parameter_name`, `add_parameter_type`, `connected_connector_id`, `connected_element_path`, `connected_parameter_id`, `internal_id`, `set_parameter_value`, `target_id`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleGeneratedIO`。方法 `.ctor(decl)`, `Equals(other)`。属性 `connected_connector_id`, `connected_element_path`, `connected_parameter_id`, `demanded_description`, `demanded_properties`, `io_id`, `parent_id`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleGeneratedInstRef`。方法 `.ctor(decl)`, `Equals(other)`。属性 `demanded_description`, `demanded_properties`, `inst_ref_id`, `parent_id`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleIECDecl`。方法 `.ctor(decl)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `is_fb`, `is_interface`, `is_method`, `is_other`, `is_struct`, `is_union`, `name`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleInstRef`。方法 `.ctor(decl)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `get_connected_instances()`。属性 `array_size_var_path`, `description`, `id`, `is_interface_type`, `is_multi`, `is_single`, `max_connections`, `min_connections`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleInstRefInstance`。方法 `.ctor(decl, parentMio)`, `get_connected_instances()`, `set_connected_instances(listInstances)`。属性 `ModuleInstanceObject`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleInstanceObject`。方法 `.ctor(scriptObject)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `ModuleInstanceObject`, `inst_refs`, `ios`, `is_module_declaration_object`, `is_module_instance_object`, `is_module_reference_object`, `is_submodule`, `module`, `name`, `parameters`, `parent_instance`, `parent_slot`, `slots`, `toplevel_info`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleIo`。方法 `.ctor(decl)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `get_display_mapping()`。属性 `description`, `id`, `is_input`, `is_output`, `name`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleIoInstance`。方法 `.ctor(decl, parentMio)`, `get_display_mapping()`, `set_direct_mapping(other)`, `set_expression_mapping(expression)`, `set_io_channel_mapping(channel)`, `set_missing_mapping()`, `set_void_mapping()`。属性 `ModuleInstanceObject`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleMetaData`。方法 `.ctor(metadata)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `category`, `default_inst_name`, `description`, `inst_prefix`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleParameter`。方法 `.ctor(decl)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `get_value()`。属性 `description`, `id`, `maximum`, `minimum`, `name`, `type`, `var_path`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleParameterInstance`。方法 `.ctor(decl, parentMio)`, `get_value()`, `set_value(value)`。属性 `ModuleInstanceObject`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleProxy`。方法 `.ctor(proxy)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `id`, `iec_declaration`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleReferenceObject`。方法 `.ctor(scriptObj)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `is_module_declaration_object`, `is_module_instance_object`, `is_module_reference_object`, `target`, `target_path`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleRepository`。方法 `.ctor()`, `DeclFromType(ci, t, bPointerType)`, `GetSlotType(slotDecl)`, `ScanIfNecessary()`, `add_reference_instance(scriptObj, scriptSlot, index)`, `add_submodule_instance(stInstanceName, scriptMd, scriptSlot, index)`, `add_toplevel_instance(stInstanceName, scriptMd)`, `create_module_declaration_object(stDeclObjectName, stDeclObjectText)`, `find_module(stQualifiedName)`, `generate()`, `generate_and_login()`, `get_all_instances()`, `get_all_modules()`, `get_compatible_modules(slot)`, `get_toplevel_instances()`, `get_toplevel_modules()`, `load_wildcard_setting(stFileName)`, `scan_all_modules()`, `set_generator(stGenGuid, bEnable)`, `update_all_module_instances()`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleSetAlarm`。方法 `.ctor(alarm, nProj)`, `Equals(other)`。属性 `alarm_class`, `alarm_id`, `comparer`, `deactivation`, `expression`, `higher_prio_alarm_id`, `hysteresis`, `include_limit_1`, `include_limit_2`, `inside_range`, `latch_var_1`, `latch_var_2`, `latch_vars`, `limit_expression_1`, `limit_expression_2`, `message`, `module_call_flags`, `pending_time`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleSlot`。方法 `.ctor(decl)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `ComposerSlotDecl`, `default_inst_name`, `id`, `inst_prefix`, `is_multi`, `is_reference_slot`, `is_single`, `is_submodule_slot`, `max_connections`, `min_connections`, `pragmas`, `role`, `type`, `var_array_size_path`, `var_path`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleSlotInstance`。方法 `.ctor(decl, parentMio)`。属性 `ModuleInstanceObject`, `connected_ref_modules`, `connected_sub_modules`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleStdTaskInfo`。方法 `.ctor(taskinfo)`, `.ctor(taskinfo, name)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `description`, `is_create_if_missing`, `is_readonly`, `is_update_ios`, `name`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleToplevelInfo`。方法 `.ctor(toplevel)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`, `get_home()`, `get_standard_task_high()`, `get_standard_task_low()`, `get_standard_task_medium()`。属性 `custom_tasks`, `gvl_name`, `pragmas`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleToplevelInfoInstance`。方法 `.ctor(toplevel, parentMio)`, `get_home()`, `get_standard_task_high()`, `get_standard_task_low()`, `get_standard_task_medium()`, `set_home(stHome)`, `set_standard_task_high(stTaskName)`, `set_standard_task_low(stTaskName)`, `set_standard_task_medium(stTaskName)`。属性 `ModuleInstanceObject`。
- `_3S.CoDeSys.ScriptDriverApplicationComposer.ScriptModuleVarArray`。方法 `.ctor(vararray)`, `Equals(obj)`, `Equals(other)`, `GetHashCode()`。属性 `array_size_var_path`, `id`, `instance_name`, `pragmas`, `type`, `var_path`。

### ScriptDriverSystem.plugin 3.5.11.0

安装相对路径 `PlugIns\d55b2d52-0f1c-4eda-a109-ec19a2544978\3.5.11.0\ScriptDriverSystem.plugin.dll`。SHA-256 `1F8F85D0C7493C7218CB16B8BAC6BFF3D58E03518198C7FA60DCFCFAEAA7597C`。

- `_3S.CoDeSys.ScriptDriverSystem.IUndocumentedSystemMembers`。方法 `dump_scripting_api(allowed_drivers, allowed_objects, additional_entry_points, additional_assemblies, specially_prepared_executor)`, `dump_scripting_api(output_file, allowed_drivers, allowed_objects, additional_entry_points, additional_assemblies, specially_prepared_executor)`。
- `_3S.CoDeSys.ScriptDriverSystem.ScriptCommand`。方法 `execute(stBatchArguments)`。属性 `description`, `guid`, `name`, `tokens`。
- `_3S.CoDeSys.ScriptDriverSystem.ScriptCommands`。方法 `.ctor()`, `GetEnumerator()`, `__len__()`。属性 `Item`, `Item`。
- `_3S.CoDeSys.ScriptDriverSystem.ScriptDriverSystem`。方法 `.ctor()`, `OnDriverLoad(executor)`。
- `_3S.CoDeSys.ScriptDriverSystem.ScriptMessage`。方法 `ToString()`, `call_details_handler()`。属性 `FontColor`, `has_details_handler`, `icon`, `length`, `number`, `object`, `position`, `position_offset`, `position_text`, `prefix`, `project`, `severity`, `text`。
- `_3S.CoDeSys.ScriptDriverSystem.UI.MultilineTextDialog`。方法 `.ctor()`。属性 `Cancellable`, `Message`, `UserString`。
- `_3S.CoDeSys.ScriptDriverSystem.UI.PasswordDialog`。方法 `.ctor()`。属性 `Cancellable`, `Message`。
- `_3S.CoDeSys.ScriptDriverSystem.UI.TextDialog`。方法 `.ctor()`。属性 `Cancellable`, `Message`, `UserString`。
- `_3S.CoDeSys.ScriptDriverSystem.UI.UsernamePasswordDialog`。方法 `.ctor()`。属性 `Cancellable`, `Message`。

