PROGRAM Test
VAR
	scan : DINT;
	uut : FB_ArrayScale;
	rValue : REAL;
	wCommand : WORD;
END_VAR
scan := scan + 1;
CASE scan OF
1: uut(iIndex := 1, rDivisor := 2.0);
2: uut(iIndex := 3, rDivisor := 0.5);
3: uut(iIndex := 2, rDivisor := 0.0);
4: uut(iIndex := 2, rDivisor := 2.0);
5: uut(iIndex := 1, rDivisor := 3.0);
6: uut(iIndex := 3, rDivisor := 1.0);
END_CASE;
rValue := uut.rResult;
IF scan = 1 THEN
	wCommand := FC_Command(uiCommand := UINT#0);
ELSE
	wCommand := FC_Command(uiCommand := UINT#65535);
END_IF;
END_PROGRAM
