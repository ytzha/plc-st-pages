# 页面到测试的对应关系

final/sequence.st是被测FB的完整最终页，原文作为编译源输入，无C模型。
每个tests/*.st是独立PROGRAM，每次run从初值开始；一次调用FB对应一次扫描。
测试PROGRAM在调用前写Execute/Reset/iValue，调用后从uut读取xDone、iResult、iStep到标量观察变量。
iStep只是测试读取既有内部字段，没有为测试增加FB引脚。由调用者审查可达性和观测来源，文本哈希不能证明语义。
各扫描独立预期见contracts.md和simulation.json；不从实际运行输出生成。
