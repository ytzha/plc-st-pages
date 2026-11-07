VAR_GLOBAL
 gGain:REAL:=2.0; // 本验收倍率
END_VAR
FUNCTION FC_Command:WORD
VAR_INPUT uiCommand:UINT; END_VAR
FC_Command:=UINT_TO_WORD(uiCommand);
END_FUNCTION
