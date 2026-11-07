PROGRAM Test
VAR
	scan : DINT;
	uut : FB_Transfer;
	xDone : BOOL;
	xFailed : BOOL;
	xExecute : BOOL;
END_VAR
scan := scan + 1;
gTestFault := scan = 2;
uut(xStart := scan = 1, xStop := FALSE);
xDone := uut.xDone;
xFailed := uut.xFailed;
xExecute := uut.xCmdExecute;
END_PROGRAM
