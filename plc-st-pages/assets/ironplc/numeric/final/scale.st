VAR_GLOBAL
	gGain : REAL := 2.0; // 验收规定的全局倍率
END_VAR

FUNCTION_BLOCK FB_ArrayScale
VAR_INPUT
	iIndex : INT; // 合约保证1..3
	rDivisor : REAL; // 本验收明确规定0时结果为0
END_VAR
VAR_OUTPUT
	rResult : REAL; // 缩放结果
END_VAR
VAR
	arData : ARRAY[1..3] OF REAL := [1.0, 2.0, 3.0];
END_VAR
IF rDivisor = REAL#0.0 THEN
	rResult := REAL#0.0;
ELSE
	rResult := (arData[iIndex] * gGain + REAL#0.5) / rDivisor;
END_IF;
END_FUNCTION_BLOCK

FUNCTION FC_Command : WORD
VAR_INPUT
	uiCommand : UINT; // 已确认的命令值
END_VAR
FC_Command := UINT_TO_WORD(uiCommand);
END_FUNCTION
