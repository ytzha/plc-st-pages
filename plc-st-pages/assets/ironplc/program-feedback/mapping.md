# PROGRAM调用外部依赖替身

本组为独立PROGRAM，保持读取Device旧反馈→调用Device→观察的顺序。替身独立编译，仅按contracts.md规定反馈，故障注入只在测试全局。
它不能代替dependency-feedback组原FB内嵌套FB的验证；该组仍单独保留。预期表来自接口合约。
