#ifndef SCENARIO_INPUTS_H
#define SCENARIO_INPUTS_H
/* Input-only tape; independent expected values are assertions in the driver. */
static const Inputs completion_tape[] = {
    { true, false, false, false, false, true },
    { true, false, false, false, false, false },
    { true, false, false, true,  false, true },
    { true, false, false, true,  false, false },
    { true, false, false, false, false, true },
    { true, false, false, false, false, false },
    { true, false, false, false, false, true },
    { false,false, false, false, false, false },
    { true, false, false, false, false, true },
    { true, false, false, false, false, false },
    { true, false, false, true,  false, true },
    { true, false, false, true,  false, false }
};
#endif
