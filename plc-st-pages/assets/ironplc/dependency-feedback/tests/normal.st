PROGRAM Test
VAR
	scan : DINT;
	uut : FB_Transfer;
	xDone : BOOL;
	xFailed : BOOL;
	xExecute : BOOL;
END_VAR
scan := scan + 1;
gTestFault := FALSE;
uut(xStart := scan <= 4, xStop := FALSE);
xDone := uut.xDone;
xFailed := uut.xFailed;
xExecute := uut.xCmdExecute;
END_PROGRAM
