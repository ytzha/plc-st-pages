tWait(IN := xRun, PT := T#20ms);
rEdge(CLK := xButton);
IF xReset THEN
	iCount := 0;
ELSIF rEdge.Q THEN
	iCount := iCount + 1;
END_IF;
xDone := tWait.Q;
