PROGRAM Test
VAR
	scan : DINT;
	uut : FB_CountJob;
	xDone : BOOL;
	iResult : INT;
	iObservedStep : INT;
END_VAR
scan := scan + 1;
uut(xExecute := (scan <= 2) OR ((scan >= 4) AND (scan <= 8)), xReset := scan = 3, iValue := 23);
xDone := uut.xDone;
iResult := uut.iResult;
iObservedStep := uut.iStep;
END_PROGRAM
