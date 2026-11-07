FUNCTION_BLOCK FB_DelayedCopy
VAR_INPUT
	xExecute : BOOL; // 上升沿启动，执行期间撤销不取消动作
	xReset : BOOL; // 本验收需求明确的复位，清状态和结果
	iValue : INT; // 启动扫描锁定的输入值
END_VAR
VAR_OUTPUT
	xDone : BOOL; // 完成保持/单扫描脉冲，按触发时序约定
	iResult : INT; // 本次完成结果
END_VAR
VAR
	iStep : INT; // 流程步
	iLatched : INT; // 本次输入快照
	xOldExecute : BOOL; // 上次触发值
	xHeldDone : BOOL; // 本次完成时触发仍有效
	tWait : TON; // 验收规定的20ms动作等待
END_VAR
IF xReset THEN
	iStep := 0;
	iResult := 0;
	xDone := FALSE;
	xHeldDone := FALSE;
	xOldExecute := FALSE;
	tWait(IN := FALSE, PT := T#20ms);
ELSE
	IF xHeldDone THEN
		xDone := xExecute;
		IF NOT xExecute THEN
			xHeldDone := FALSE;
		END_IF;
	ELSE
		xDone := FALSE;
	END_IF;

	CASE iStep OF
	0:
		tWait(IN := FALSE, PT := T#20ms);
		IF xExecute AND NOT xOldExecute THEN
			iLatched := iValue;
			iStep := 100;
		END_IF;
	100:
		tWait(IN := TRUE, PT := T#20ms);
		IF tWait.Q THEN
			iResult := iLatched;
			xDone := TRUE;
			xHeldDone := xExecute;
			iStep := 200;
		END_IF;
	200:
		tWait(IN := FALSE, PT := T#20ms);
		IF NOT xExecute THEN
			iStep := 0;
		END_IF;
	END_CASE;
	xOldExecute := xExecute;
END_IF;
END_FUNCTION_BLOCK
