#include "model_types.h"
void new_init(ModelState *state)
{
    memset(state, 0, sizeof(*state));
    state->legacy_counter = 5;
}
void new_step(ModelState *state, const Inputs *in, uint64_t now_us)
{
    bool rising;
    if (in->legacy_tick && state->legacy_counter < INT32_MAX) state->legacy_counter += 1;
    rising = psim_r_trig(&state->start_edge, in->start);
    if (!psim_ton(&state->wait_timer, state->step == 10, 2000U, now_us)) {
        state->step = 90; state->fault = true; state->execute = false; return;
    }
    if (in->reset) {
        state->step = 0; state->execute = false; state->completed_count = 0; state->fault = false;
    } else if (in->stop) {
        state->execute = false;
        if (state->step != 90) state->step = 30;
    } else {
        switch (state->step) {
        case 0:
            state->execute = false; state->fault = false;
            if (rising) state->step = 10;
            break;
        case 10:
            state->execute = true;
            if (in->error) {
                state->step = 90; state->execute = false; state->fault = true;
            } else if (in->done && state->wait_timer.q) {
                if (state->completed_count < INT32_MAX) state->completed_count += 1;
                state->step = 20; state->execute = false;
            }
            break;
        case 20: state->execute = false; state->step = 30; break;
        case 30: state->execute = false; state->step = 0; break;
        case 90: state->execute = false; state->fault = true; break;
        default: state->step = 90; state->execute = false; state->fault = true; break;
        }
    }
}
bool new_numeric(float value, float divisor, int32_t index, float *result)
{
    static const float weights[4] = { 2.0F, 4.0F, 6.0F, 8.0F };
    float squared, linear, numerator, quotient, weighted;
    size_t offset;
    *result = 0.0F;
    if (!isfinite(value) || !isfinite(divisor) || !psim_index(1, 4, index, &offset)) return false;
    squared = psim_f32_mul(value, value);
    linear = psim_f32_mul(3.0F, value);
    numerator = psim_f32_add(psim_f32_add(squared, linear), 2.0F);
    if (!psim_f32_div(numerator, divisor, &quotient)) return false;
    weighted = psim_f32_mul(quotient, weights[offset]);
    if (!isfinite(weighted)) return false;
    *result = weighted;
    return true;
}
