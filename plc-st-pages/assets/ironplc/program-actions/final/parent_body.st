CASE iStep OF
0:
	iValue := iValue + 1;
	iStep := 100;
100:
	iValue := iValue + 2;
	iStep := 200;
200:
	iValue := iValue + 3;
	iStep := 0;
END_CASE;
actRecord();
iValue := iValue + 10;
