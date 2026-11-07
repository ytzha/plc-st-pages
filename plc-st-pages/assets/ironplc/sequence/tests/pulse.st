PROGRAM Test
VAR
	scan : DINT;
	uut : FB_DelayedCopy;
	xDone : BOOL;
	iResult : INT;
	iObservedStep : INT;
END_VAR
scan := scan + 1;
uut(xExecute := scan = 1, xReset := FALSE, iValue := 17);
xDone := uut.xDone;
iResult := uut.iResult;
iObservedStep := uut.iStep;
END_PROGRAM
