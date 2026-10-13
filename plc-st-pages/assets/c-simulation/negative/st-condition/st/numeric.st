FUNCTION FC_Numeric : BOOL
VAR_INPUT
	fValue : REAL; // 无量纲输入
	fDivisor : REAL; // 非零除数
	iIndex : DINT; // 逻辑数组索引，1至4
END_VAR
VAR_IN_OUT
	fResult : REAL; // 数值结果，无效输入时为0
END_VAR
VAR
	arWeights : ARRAY[1..4] OF REAL := [2.0, 4.0, 6.0, 8.0]; // 权重
	fSquared : REAL; // 平方项
	fLinear : REAL; // 一次项
	fNumerator : REAL; // 分子
	fQuotient : REAL; // 商
	fWeighted : REAL; // 加权值
END_VAR

fResult := 0.0;
FC_Numeric := FALSE;
IF NOT FC_Finite_Real(fValue) OR NOT FC_Finite_Real(fDivisor)
	OR fDivisor = 0.0 OR iIndex < 1 OR iIndex > 4 THEN
	RETURN;
END_IF

fSquared := fValue * fValue;
fLinear := 3.0 * fValue;
fNumerator := fSquared + fLinear;
fNumerator := fNumerator + 2.0;
fQuotient := fNumerator / fDivisor;
IF NOT FC_Finite_Real(fQuotient) THEN
	RETURN;
END_IF
fWeighted := fQuotient * arWeights[iIndex];
IF NOT FC_Finite_Real(fWeighted) THEN
	RETURN;
END_IF
fResult := fWeighted;
FC_Numeric := TRUE;
