# 调用与观察对应关系

final/transfer.st为业务FB原文；contract角色的device_mock.st为已明确合约的替身。
tests/*.st各声明uut:FB_Transfer并每扫描调用一次；故障输入在调用前写入仅测试全局变量，结果从uut业务字段读取到PROGRAM标量。
实际执行顺序为输入驱动 → Transfer CASE → Device调用 → 观察；本例不是同扫描先执行Device再读反馈。
