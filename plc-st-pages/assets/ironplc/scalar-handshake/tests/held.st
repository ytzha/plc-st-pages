PROGRAM Test
VAR
	scan : DINT;
	uut : FB_CountJob;
	xCmd : BOOL;
	xDone : BOOL;
	iResult : INT;
	iObservedStep : INT;
END_VAR
scan := scan + 1;
xCmd := (scan <= 6) OR ((scan >= 8) AND (scan <= 11));
IF scan = 1 THEN
	uut.iValue := 7;
ELSIF scan = 2 THEN
	uut.iValue := 99;
ELSIF scan = 8 THEN
	uut.iValue := 9;
END_IF;
uut(xExecute := xCmd, xReset := FALSE);
xDone := uut.xDone;
iResult := uut.iResult;
iObservedStep := uut.iStep;
END_PROGRAM
