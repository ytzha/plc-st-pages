#ifndef MODEL_TYPES_H
#define MODEL_TYPES_H
#include "psim.h"
typedef struct {
    bool start, stop, reset, done, error, legacy_tick;
} Inputs;
typedef struct {
    int32_t legacy_counter;
    int32_t completed_count;
    int16_t step;
    bool execute;
    bool fault;
    PSimRTrig start_edge;
    PSimTON wait_timer;
} ModelState;
typedef struct { int32_t legacy_counter; } BaselineState;
void new_init(ModelState *state);
void new_step(ModelState *state, const Inputs *in, uint64_t now_us);
bool new_numeric(float value, float divisor, int32_t index, float *result);
void baseline_init(BaselineState *state);
void baseline_step(BaselineState *state, bool legacy_tick);
void readback_init(ModelState *state);
void readback_step(ModelState *state, const Inputs *in, uint64_t now_us);
bool readback_numeric(float value, float divisor, int32_t index, float *result);
#endif
