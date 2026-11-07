IF xStop THEN
	xCmdExecute := FALSE;
	iStep := 0;
	xDone := FALSE;
	xFailed := FALSE;
ELSE
	CASE iStep OF
	0:
		IF xStart THEN
			xCmdExecute := TRUE;
			xDone := FALSE;
			xFailed := FALSE;
			iStep := 100;
		END_IF;
	100:
		IF fbDevice.xDone THEN
			xCmdExecute := FALSE;
			xDone := TRUE;
			iStep := 200;
		ELSIF fbDevice.xError THEN
			xCmdExecute := FALSE;
			xFailed := TRUE;
			iStep := 200;
		END_IF;
	200:
		IF NOT xStart THEN
			iStep := 0;
			xDone := FALSE;
			xFailed := FALSE;
		END_IF;
	END_CASE;
END_IF;
fbDevice(xExecute := xCmdExecute);
