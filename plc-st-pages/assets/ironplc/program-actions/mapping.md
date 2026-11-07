# PROGRAM分区与Action适配验收

最终声明/实现页分别来自final/parent_decl.st与parent_body.st；Action原文在actRecord.st。
仿真副本拼接次序：原父声明 → 测试VAR → before → 原父实现（仅将独立actRecord()展开为Action原文）→ after → END_PROGRAM。
Action读取并写入原父变量，无Action局部VAR。声明初值不变，每扫描状态保持。
任务10ms。每次CASE仅执行当前分支；Action读到本扫描CASE更新后的值、末尾+10之前的值。
独立预期：前值0/11/23/36，Action结果2/26/52/74，后值11/23/36/47，步号100/200/0/100。
测试变量不会写回交付的PLC页面。本适配不处理LD/FBD、带参Action调用或表达式内调用。
