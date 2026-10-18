/*
 * Independent C17 readback of the supplied logical ST fixture.
 * Sources: st/controller_decl.st, st/controller_body.st, st/numeric.st.
 * Types, bindings and FB semantics: model_types.h, psim.h, contracts.md,
 * mapping.json. scenario_inputs.h and simulation.json are input/profile
 * material only; they do not supply this model's expected behavior.
 *
 * This translation preserves the actual ST conditions and statement order,
 * including "IF NOT xError" in step 10. Descriptive contract prose does not
 * override that condition. It does not model a vendor PLC or physical I/O.
 */

#include "model_types.h"

void readback_init(ModelState *state)
{
    /* Uninitialized BOOLs and FB memory start at the fixture's zero state. */
    memset(state, 0, sizeof(*state));
    state->legacy_counter = INT32_C(5);
    state->completed_count = INT32_C(0);
    state->step = 0;
    state->execute = false;
    state->fault = false;
}

void readback_step(ModelState *state, const Inputs *in, uint64_t now_us)
{
    /* Legacy statement executes before both FB calls and all control paths. */
    if (in->legacy_tick && state->legacy_counter < INT32_MAX) {
        state->legacy_counter += INT32_C(1);
    }

    (void)psim_r_trig(&state->start_edge, in->start);
    /* IN observes the step at this point, before Reset/Stop/CASE assignments. */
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
            if (!in->error) {
                state->step = 90;
                state->execute = false;
                state->fault = true;
            } else if (in->done && state->wait_timer.q) {
                if (state->completed_count < INT32_MAX) {
                    state->completed_count += INT32_C(1);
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

bool readback_numeric(float value, float divisor, int32_t index, float *result)
{
    /* ARRAY[1..4] is represented by zero-based storage only after bounds guard. */
    const float weights[4] = { 2.0F, 4.0F, 6.0F, 8.0F };
    float squared;
    float linear;
    float numerator;
    float quotient;
    float weighted;
    volatile float rounded_quotient;

    *result = 0.0F;
    if (!isfinite(value) || !isfinite(divisor)
        || divisor == 0.0F || index < INT32_C(1) || index > INT32_C(4)) {
        return false;
    }

    /* Each ST assignment retains its explicit binary32 operation boundary. */
    squared = psim_f32_mul(value, value);
    linear = psim_f32_mul(3.0F, value);
    numerator = psim_f32_add(squared, linear);
    numerator = psim_f32_add(numerator, 2.0F);
    /* ST divides before applying FC_Finite_Real to the quotient. */
    rounded_quotient = numerator / divisor;
    quotient = rounded_quotient;
    if (!isfinite(quotient)) {
        return false;
    }

    weighted = psim_f32_mul(quotient, weights[(size_t)(index - INT32_C(1))]);
    if (!isfinite(weighted)) {
        return false;
    }
    *result = weighted;
    return true;
}
