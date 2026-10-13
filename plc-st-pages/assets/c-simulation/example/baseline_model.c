#include "model_types.h"
/* Original untouched behavior: starts at five, increments on every legacy_tick. */
void baseline_init(BaselineState *state) { state->legacy_counter = 5; }
void baseline_step(BaselineState *state, bool legacy_tick)
{
    if (legacy_tick && state->legacy_counter < INT32_MAX) state->legacy_counter += 1;
}
