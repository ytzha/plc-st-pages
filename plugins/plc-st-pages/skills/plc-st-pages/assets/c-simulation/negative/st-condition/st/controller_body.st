IF xLegacyTick AND diLegacyCounter < 2147483647 THEN
	diLegacyCounter := diLegacyCounter + 1;
END_IF

rtgStart(CLK := xStart);
tonWait(IN := iStep = 10, PT := T#2MS);

IF xReset THEN
	iStep := 0;
	xExecute := FALSE;
	diCompletedCount := 0;
	xFault := FALSE;
ELSIF xStop THEN
	xExecute := FALSE;
	IF iStep <> 90 THEN
		iStep := 30;
	END_IF
ELSE
	CASE iStep OF
		0:
			xExecute := FALSE;
			xFault := FALSE;
			IF rtgStart.Q THEN
				iStep := 10;
			END_IF
		10:
			xExecute := TRUE;
			IF NOT xError THEN
				iStep := 90;
				xExecute := FALSE;
				xFault := TRUE;
			ELSIF xDone AND tonWait.Q THEN
				IF diCompletedCount < 2147483647 THEN
					diCompletedCount := diCompletedCount + 1;
				END_IF
				iStep := 20;
				xExecute := FALSE;
			END_IF
		20:
			xExecute := FALSE;
			iStep := 30;
		30:
			xExecute := FALSE;
			iStep := 0;
		90:
			xExecute := FALSE;
			xFault := TRUE;
	ELSE
		iStep := 90;
		xExecute := FALSE;
		xFault := TRUE;
	END_CASE
END_IF
