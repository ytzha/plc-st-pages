# 通用验收合约：延迟复制

这不是机器控制模板。验收需求明确包含Reset与20ms延迟，不构成给用户FB自动增加相同接口/逻辑的授权。

- 单任务10ms，首次扫描虚拟时间0ms；TON第一次IN=TRUE在启动的下一扫描。
- Execute上升沿锁定iValue。动作进行中Execute撤销不取消执行。
- TON到20ms时完成：完成扫描Execute=TRUE则DONE保持到Execute=FALSE；完成扫描Execute已FALSE则DONE仅一扫描。
- Execute持续TRUE不能重复启动。完成后撤销再发上升沿才开始下一次。
- Reset在被调用的那一扫描清步号、结果、DONE和TON；本验收明确要求可重新启动。
- held场景：第1扫启动，2扫输入改99不应改本次结果；第4扫完成7，4..6扫DONE=TRUE；第7扫释放；第8扫重启，11扫完成9。
- pulse场景：1扫触发后立即释放，4扫完成17且只一个DONE脉冲。
- reset场景：3扫取消本次动作并清状态；4扫重新启动，7扫完成23。
