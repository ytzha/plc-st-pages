# Generic fixture contract, not a vendor library

- A single cycle is 1000 microseconds. Input snapshot precedes calls; output observation
  follows execution. The virtual clock advances after observation.
- BOOL uses normalized logical values; step is int16, counters int32.
  REAL operations in the numerical example round at the explicit binary32 operation
  points shown in ST; LREAL in precision probes is binary64. Non-finite data is rejected.
  Signed overflow is not used. Boolean expressions in this fixture have no side effects;
  eager operands must be evaluated in separate C statements when needed.
- R_TRIG saves the last called CLK and computes Q only on a call. Initial last CLK is false.
- TON: call with IN false resets active/Q/ET; first true call sets start to now;
  PT 2 ms is reached at elapsed >=2000us. ET saturates at PT. Skipping a call preserves
  previous exposed state; a later call uses elapsed virtual time. Virtual time is monotonic.
- External feedback is abstract, not a motor. Done may occur after Execute and is held
  until Execute is withdrawn. Error can occur during waiting. Stop prevents completion;
  a latched application fault still requires Reset.
- Reset has priority over Stop; Stop has priority over the normal CASE path. Error has
  priority over Done in step 10. Reset clears only the new completion counter and
  application state, never the original legacy counter.
- State 0 waits for the start edge. State 10 holds Execute; only Done with TON.Q may
  increment the completion count. State 20/30 withdraws Execute and returns to 0.
  State 90 latches a fault until Reset. Invalid steps become 90.
- The untouched legacy counter starts at 5 and increments every scan with legacy_tick,
  saturating at INT32_MAX. It is the only original-behavior regression observable.
- Numerical weights are ARRAY[1..4] OF REAL = [2,4,6,8]. Compute:
  squared=value*value; linear=3*value; numerator=(squared+linear)+2;
  quotient=numerator/divisor; result=quotient*weights[index].
  Invalid index, zero/non-finite divisor, non-finite input/intermediate/result return
  xValid=false and result=0.
- FC_Finite_Real(REAL) : BOOL in the logical ST fixture is a pure predicate: TRUE
  for finite IEEE binary32 values, FALSE for NaN or either infinity. It is a named
  fixture contract, not a promise that any PLC vendor supplies such a function.
