#include "model_types.h"

/* Independent transcription of st/controller_decl.st. */
void readback_init(ModelState *state)
{
    *state = (ModelState) {
        .legacy_counter = INT32_C(5),
        .completed_count = INT32_C(0),
        .step = 0,
        .execute = false,
        .fault = false,
        .start_edge = { .previous = false, .q = false },
        .wait_timer = {
            .active = false,
            .q = false,
            .started_us = UINT64_C(0),
            .elapsed_us = UINT64_C(0)
        }
    };
}

/* Calls occur in the source order, before Reset/Stop/CASE dispatch. */
void readback_step(ModelState *state, const Inputs *in, uint64_t now_us)
{
    if (in->legacy_tick && state->legacy_counter < INT32_MAX) {
        state->legacy_counter = state->legacy_counter + INT32_C(1);
    }

    (void)psim_r_trig(&state->start_edge, in->start);
    (void)psim_ton(&state->wait_timer, state->step == 10,
                   UINT64_C(2000), now_us);

    if (in->reset) {
        state->step = 0;
        state->execute = false;
        state->completed_count = INT32_C(0);
        state->fault = false;
    } else if (in->stop) {
        state->execute = false;
        if (state->step != 90) {
            state->step = 30;
        }
    } else {
        switch (state->step) {
        case 0:
            state->execute = false;
            state->fault = false;
            if (state->start_edge.q) {
                state->step = 10;
            }
            break;
        case 10:
            state->execute = true;
            if (in->error) {
                state->step = 90;
                state->execute = false;
                state->fault = true;
            } else if (in->done && state->wait_timer.q) {
                if (state->completed_count < INT32_MAX) {
                    state->completed_count =
                        state->completed_count + INT32_C(1);
                }
                state->step = 20;
                state->execute = false;
            }
            break;
        case 20:
            state->execute = false;
            state->step = 30;
            break;
        case 30:
            state->execute = false;
            state->step = 0;
            break;
        case 90:
            state->execute = false;
            state->fault = true;
            break;
        default:
            state->step = 90;
            state->execute = false;
            state->fault = true;
            break;
        }
    }
}

/* Each helper call preserves one explicit binary32 operation in numeric.st. */
bool readback_numeric(float value, float divisor, int32_t index, float *result)
{
    const float weights[4] = { 2.0F, 4.0F, 6.0F, 8.0F };
    float squared;
    float linear;
    float numerator;
    float quotient;
    float weighted;

    *result = 0.0F;
    if (!isfinite(value) || !isfinite(divisor) || divisor == 0.0F
        || index < INT32_C(1) || index > INT32_C(4)) {
        return false;
    }

    squared = psim_f32_mul(value, value);
    linear = psim_f32_mul(3.0F, value);
    numerator = psim_f32_add(squared, linear);
    numerator = psim_f32_add(numerator, 2.0F);

    /* The division helper rounds to binary32 and rejects a non-finite quotient.
       Its finite-numerator guard has the same invalid-result outcome for the
       already validated, finite, nonzero divisor in this ST function. */
    if (!psim_f32_div(numerator, divisor, &quotient)) {
        return false;
    }

    /* ST ARRAY[1..4] maps to C offsets [0..3] after the source bounds guard. */
    weighted = psim_f32_mul(quotient,
                           weights[(size_t)(index - INT32_C(1))]);
    if (!isfinite(weighted)) {
        return false;
    }

    *result = weighted;
    return true;
}
