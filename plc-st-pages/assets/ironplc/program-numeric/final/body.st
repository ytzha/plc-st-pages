IF rDivisor = REAL#0.0 THEN
 rResult := REAL#0.0;
ELSE
 rResult := (arData[iIndex] * gGain + REAL#0.5) / rDivisor;
END_IF;
wCommand:=FC_Command(uiCommand:=UINT#65535);
