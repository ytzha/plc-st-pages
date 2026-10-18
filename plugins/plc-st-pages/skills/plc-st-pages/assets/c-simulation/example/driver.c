#include <stdlib.h>
#include <errno.h>
#include "model_types.h"
#include "scenario_inputs.h"

static void begin(PSimSession *s, const char *id)
{
    if (!psim_begin_case(s, id)) { fputs("Invalid case registration\n", stderr); exit(2); }
}

static void init_models(ModelState *n, ModelState *r, BaselineState *b)
{
    new_init(n); baseline_init(b);
#if PSIM_WITH_READBACK
    readback_init(r);
#else
    memset(r, 0, sizeof(*r));
#endif
}

static void scan(PSimSession *s, PSimClock *clock, ModelState *n,
                 ModelState *r, BaselineState *b, const Inputs *in)
{
    PSimCallLog new_calls, readback_calls;
    s->scan = clock->scan; s->now_us = clock->now_us;
    baseline_step(b, in->legacy_tick);
    psim_calls_begin(&new_calls, clock->now_us);
    new_step(n, in, clock->now_us);
    psim_calls_end();
    memset(&readback_calls, 0, sizeof(readback_calls));
    ++s->scans;
    PSIM_CHECK(s, !new_calls.overflow && new_calls.count == 2U, "source_FB_call_count", 2, new_calls.count);
    PSIM_REGRESSION(s, n->legacy_counter == b->legacy_counter, "legacy_counter",
                    b->legacy_counter, n->legacy_counter);
#if PSIM_WITH_READBACK
    psim_calls_begin(&readback_calls, clock->now_us);
    readback_step(r, in, clock->now_us);
    psim_calls_end();
    PSIM_COMPARE(s, !readback_calls.overflow && new_calls.count == readback_calls.count, "FB_call_count", new_calls.count, readback_calls.count);
    PSIM_COMPARE(s, strcmp(new_calls.sequence, readback_calls.sequence) == 0, "FB_call_sequence_parameters", 1, strcmp(new_calls.sequence, readback_calls.sequence) == 0);
    PSIM_COMPARE(s, n->step == r->step, "step", n->step, r->step);
    PSIM_COMPARE(s, n->execute == r->execute, "execute", n->execute, r->execute);
    PSIM_COMPARE(s, n->fault == r->fault, "fault", n->fault, r->fault);
    PSIM_COMPARE(s, n->completed_count == r->completed_count, "completed_count", n->completed_count, r->completed_count);
    PSIM_COMPARE(s, n->legacy_counter == r->legacy_counter, "readback_legacy", n->legacy_counter, r->legacy_counter);
    PSIM_COMPARE(s, n->start_edge.q == r->start_edge.q, "start_edge.Q", n->start_edge.q, r->start_edge.q);
    PSIM_COMPARE(s, n->start_edge.previous == r->start_edge.previous, "start_edge.previous", n->start_edge.previous, r->start_edge.previous);
    PSIM_COMPARE(s, n->wait_timer.q == r->wait_timer.q, "timer.Q", n->wait_timer.q, r->wait_timer.q);
    PSIM_COMPARE(s, n->wait_timer.elapsed_us == r->wait_timer.elapsed_us, "timer.ET", n->wait_timer.elapsed_us, r->wait_timer.elapsed_us);
    PSIM_COMPARE(s, n->wait_timer.active == r->wait_timer.active, "timer.active", n->wait_timer.active, r->wait_timer.active);
    PSIM_COMPARE(s, n->wait_timer.started_us == r->wait_timer.started_us, "timer.started", n->wait_timer.started_us, r->wait_timer.started_us);
#endif
    printf("PSIM_TRACE %s,%" PRIu64 ",%" PRIu64 ",%d,%d,%d,%d,%d,%d,%" PRId32 ",%d,%d,%" PRId32 ",%d,%" PRId32 ",%d,%d,%" PRId32 ",%d,%" PRId32,
           s->cases[s->current].id, clock->scan, clock->now_us,
           in->start, in->stop, in->reset, in->done, in->error, in->legacy_tick,
           b->legacy_counter, n->step, n->execute, n->completed_count, n->fault, n->legacy_counter,
           r->step, r->execute, r->completed_count, r->fault, r->legacy_counter);
    printf(",%d,%d,%d,%" PRIu64 ",%d,%" PRIu64 ",%d,%d,%d,%" PRIu64 ",%d,%" PRIu64 ",%" PRIu64 ",%s,%" PRIu64 ",%s\n",
           n->start_edge.q, n->start_edge.previous, n->wait_timer.q, n->wait_timer.elapsed_us,
           n->wait_timer.active, n->wait_timer.started_us,
           r->start_edge.q, r->start_edge.previous, r->wait_timer.q, r->wait_timer.elapsed_us,
           r->wait_timer.active, r->wait_timer.started_us,
           new_calls.count, new_calls.sequence, readback_calls.count,
           readback_calls.sequence[0] == '\0' ? "unavailable" : readback_calls.sequence);
    PSIM_CHECK(s, psim_clock_advance(clock), "clock_advance", 1, 1);
}

static void helpers(PSimSession *s)
{
    PSimCallLog observed;
    PSimClock c;
    PSimRTrig edge = { false, false };
    PSimTON timer = { false, false, 0U, 0U };
    const bool levels[] = { false, true, true, false, true, false };
    const bool expected[] = { false, true, false, false, true, false };
    size_t i, offset = 99U;
    bool left, right;
    int calls = 0;
    begin(s, "helpers");
    PSIM_CHECK(s, !psim_clock_init(&c, 0U), "zero_cycle", 0, 0);
    PSIM_CHECK(s, psim_clock_init(&c, PSIM_CYCLE_US), "cycle", 1, 1);
    PSIM_CHECK(s, psim_clock_advance(&c) && c.now_us == PSIM_CYCLE_US, "clock", PSIM_CYCLE_US, c.now_us);
    c.now_us = UINT64_MAX - 1U;
    PSIM_CHECK(s, !psim_clock_advance(&c) && c.now_us == UINT64_MAX - 1U, "clock_overflow", 0, 0);
    for (i = 0U; i < sizeof(levels) / sizeof(levels[0]); ++i)
        PSIM_CHECK(s, psim_r_trig(&edge, levels[i]) == expected[i], "R_TRIG", expected[i], edge.q);
    PSIM_CHECK(s, psim_ton(&timer, true, 3000U, 100U) && !timer.q && timer.elapsed_us == 0U, "TON_start", 0, timer.elapsed_us);
    PSIM_CHECK(s, psim_ton(&timer, true, 3000U, 2000U) && !timer.q && timer.elapsed_us == 1900U, "TON_wait", 1900, timer.elapsed_us);
    /* No call at later virtual time: exposed state must still be the previous value. */
    PSIM_CHECK(s, !timer.q && timer.elapsed_us == 1900U, "TON_skipped_call", 1900, timer.elapsed_us);
    PSIM_CHECK(s, psim_ton(&timer, true, 3000U, 5000U) && timer.q && timer.elapsed_us == 3000U, "TON_done", 3000, timer.elapsed_us);
    PSIM_CHECK(s, psim_ton(&timer, false, 3000U, 6000U) && !timer.active && !timer.q && timer.elapsed_us == 0U, "TON_reset", 0, timer.elapsed_us);
    PSIM_CHECK(s, psim_ton(&timer, true, 0U, 7000U) && timer.q, "TON_zero_PT", 1, timer.q);
    PSIM_CHECK(s, !psim_ton(&timer, true, 0U, 6000U), "TON_backward_time", 0, 0);
    PSIM_CHECK(s, psim_index(1, 4, 1, &offset) && offset == 0U, "first_index", 0, offset);
    PSIM_CHECK(s, psim_index(1, 4, 4, &offset) && offset == 3U, "last_index", 3, offset);
    PSIM_CHECK(s, !psim_index(1, 4, 0, &offset) && offset == 3U, "out_of_bounds", 3, offset);
    left = false; ++calls;
    right = true; ++calls;
    PSIM_CHECK(s, !psim_and_values(left, right) && calls == 2, "eager_boolean_operands", 2, calls);
    psim_calls_begin(&observed, 100U);
    (void)psim_r_trig(&edge, true);
    (void)psim_ton(&timer, false, 2000U, 100U);
    psim_calls_end();
    PSIM_CHECK(s, observed.count == 2U && !observed.overflow, "call_log_count", 2, observed.count);
    PSIM_CHECK(s, strcmp(observed.sequence, "R_TRIG:1:0:0:100|TON:0:2000:100:100") == 0, "call_log_order_arguments_time", 1, 1);
    psim_calls_begin(&observed, 100U);
    for (i = 0U; i < 100U; ++i) (void)psim_r_trig(&edge, true);
    psim_calls_end();
    PSIM_CHECK(s, observed.count == 100U && observed.overflow, "call_log_overflow_detected", 100, observed.count);
}

static void completion(PSimSession *s)
{
    static const int16_t steps[] = { 10,10,10,20,30,0,0,0,10,10,10,20 };
    static const int32_t counts[] = { 0,0,0,1,1,1,1,1,1,1,1,2 };
    static const bool executes[] = { false,true,true,false,false,false,false,false,false,true,true,false };
    static const int32_t legacy[] = { 6,6,7,7,8,8,9,9,10,10,11,11 };
    ModelState n, r;
    BaselineState b;
    PSimClock c;
    size_t i;
    begin(s, "start_done_rearm");
    init_models(&n, &r, &b); (void)psim_clock_init(&c, PSIM_CYCLE_US);
    for (i = 0U; i < sizeof(completion_tape) / sizeof(completion_tape[0]); ++i) {
        scan(s, &c, &n, &r, &b, &completion_tape[i]);
        PSIM_CHECK(s, n.step == steps[i], "expected_step", steps[i], n.step);
        PSIM_CHECK(s, n.completed_count == counts[i], "expected_count", counts[i], n.completed_count);
        PSIM_CHECK(s, n.execute == executes[i], "expected_execute", executes[i], n.execute);
        PSIM_CHECK(s, n.legacy_counter == legacy[i], "independent_legacy", legacy[i], n.legacy_counter);
    }
}

static void ready(ModelState *n, ModelState *r, BaselineState *b, PSimClock *c)
{
    init_models(n, r, b);
    (void)psim_clock_init(c, PSIM_CYCLE_US);
    n->step = 10; r->step = 10;
    n->wait_timer.active = true; r->wait_timer.active = true;
    c->now_us = 2000U;
}

static void stop_reset(PSimSession *s)
{
    ModelState n, r; BaselineState b; PSimClock c;
    Inputs in = { false,true,false,true,false,false };
    begin(s, "stop_and_reset");
    ready(&n, &r, &b, &c);
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 30 && !n.execute && n.completed_count == 0, "stop_over_done", 30, n.step);
    in.stop = false; in.done = false;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 0, "stop_recovery", 0, n.step);
    n.completed_count = 7; r.completed_count = 7;
    n.legacy_counter = 42; r.legacy_counter = 42; b.legacy_counter = 42;
    in.reset = true; in.stop = true; in.done = true; in.error = true;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 0 && !n.execute && !n.fault && n.completed_count == 0, "reset_priority", 0, n.step);
    PSIM_CHECK(s, n.legacy_counter == 42, "reset_keeps_original", 42, n.legacy_counter);
}

static void error_priority(PSimSession *s)
{
    ModelState n, r; BaselineState b; PSimClock c;
    Inputs in = { true,false,false,true,true,false };
    begin(s, "error_priority");
    ready(&n, &r, &b, &c);
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 90 && n.fault && !n.execute && n.completed_count == 0, "error_over_done", 90, n.step);
    in.error = false; in.done = false; in.stop = true;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 90 && n.fault, "fault_latched_on_stop", 90, n.step);
    in.stop = false; in.reset = true;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 0 && !n.fault, "fault_reset", 0, n.step);
    in.reset = false;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 0, "held_start_not_retriggered", 0, n.step);
}

static void unfinished(PSimSession *s)
{
    ModelState n, r; BaselineState b; PSimClock c;
    Inputs in = { true,false,false,false,false,false };
    unsigned int i;
    begin(s, "unfinished_wait");
    init_models(&n, &r, &b); (void)psim_clock_init(&c, PSIM_CYCLE_US);
    for (i = 0U; i < 20U; ++i) scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 10 && n.execute && n.completed_count == 0, "no_done_no_advance", 0, n.completed_count);
}

static void invalid_step(PSimSession *s)
{
    ModelState n, r; BaselineState b; PSimClock c;
    Inputs in = { false,false,false,false,false,true };
    begin(s, "invalid_step");
    init_models(&n, &r, &b); (void)psim_clock_init(&c, PSIM_CYCLE_US);
    n.step = 42; r.step = 42;
    scan(s, &c, &n, &r, &b, &in);
    PSIM_CHECK(s, n.step == 90 && n.fault && !n.execute, "invalid_state_fault", 90, n.step);
}

static void numeric_probe(PSimSession *s, float value, float divisor, int32_t index,
                          bool expected_valid, float expected_value)
{
    float n = -99.0F, r = -99.0F;
    bool valid = new_numeric(value, divisor, index, &n);
    PSIM_CHECK(s, valid == expected_valid, "numeric_valid", expected_valid, valid);
    PSIM_CHECK(s, psim_close(expected_value, n, 0.0, 0.0), "numeric_expected", expected_value, n);
#if PSIM_WITH_READBACK
    bool rb_valid = readback_numeric(value, divisor, index, &r);
    PSIM_COMPARE(s, valid == rb_valid, "readback_numeric_valid", valid, rb_valid);
    PSIM_COMPARE(s, psim_close(n, r, 0.0, 0.0), "readback_numeric_value", n, r);
#else
    (void)r;
#endif
}

static void numeric_bounds(PSimSession *s)
{
    begin(s, "numeric_bounds");
    numeric_probe(s, 2.0F, 2.0F, 1, true, 12.0F);
    numeric_probe(s, 2.0F, 2.0F, 2, true, 24.0F);
    numeric_probe(s, 2.0F, 2.0F, 3, true, 36.0F);
    numeric_probe(s, 2.0F, 2.0F, 4, true, 48.0F);
    numeric_probe(s, -2.0F, 1.0F, 1, true, 0.0F);
    numeric_probe(s, 0.0F, 1.0F, 1, true, 4.0F);
    numeric_probe(s, 2.0F, 0.0F, 1, false, 0.0F);
    numeric_probe(s, 2.0F, 1.0F, 0, false, 0.0F);
    numeric_probe(s, 2.0F, 1.0F, 5, false, 0.0F);
    numeric_probe(s, NAN, 1.0F, 1, false, 0.0F);
    numeric_probe(s, 1.0F, INFINITY, 1, false, 0.0F);
    numeric_probe(s, FLT_MAX, 1.0F, 1, false, 0.0F);
}

static void integer_float(PSimSession *s)
{
    int32_t result = 77;
    volatile float f = 16777216.0F;
    volatile double d = 16777216.0;
    float rounded;
    double precise;
    begin(s, "integer_float");
    PSIM_CHECK(s, psim_i32_add(INT32_MAX - 1, 1, &result) && result == INT32_MAX, "int32_max", INT32_MAX, result);
    PSIM_CHECK(s, !psim_i32_add(INT32_MAX, 1, &result) && result == INT32_MAX, "int32_add_overflow", INT32_MAX, result);
    PSIM_CHECK(s, !psim_i32_add(INT32_MIN, -1, &result), "int32_underflow", 0, 0);
    PSIM_CHECK(s, !psim_i32_mul(INT32_MAX, 2, &result), "int32_mul_overflow", 0, 0);
    PSIM_CHECK(s, psim_i32_mul(-4, 5, &result) && result == -20, "int32_valid_mul", -20, result);
    rounded = psim_f32_add(f, 1.0F);
    precise = d + 1.0;
    PSIM_CHECK(s, rounded == 16777216.0F, "REAL_rounding", 16777216.0, rounded);
    PSIM_CHECK(s, precise == 16777217.0, "LREAL_precision", 16777217.0, precise);
}

static void long_sequence(PSimSession *s, uint32_t seed, uint32_t cycles)
{
    ModelState n, r; BaselineState b; PSimClock c;
    Inputs in;
    uint32_t rng = seed, i;
    bool done_latched = false;
    begin(s, "long_sequence");
    init_models(&n, &r, &b); (void)psim_clock_init(&c, PSIM_CYCLE_US);
    for (i = 0U; i < cycles; ++i) {
        uint32_t random = psim_random(&rng);
        int16_t previous_step = n.step;
        int32_t previous_count = n.completed_count;
        in.start = (random & 3U) != 0U;
        in.stop = (random & 1023U) == 7U;
        in.reset = (random & 255U) == 3U;
        in.error = n.execute && (random & 127U) == 11U;
        if (!n.execute) done_latched = false;
        if (n.execute && (random & 7U) == 0U) done_latched = true;
        in.done = done_latched;
        in.legacy_tick = (random & 1U) != 0U;
        scan(s, &c, &n, &r, &b, &in);
        ++s->long_sequence_scans;
        PSIM_CHECK(s, n.completed_count >= 0, "count_nonnegative", 0, n.completed_count);
        PSIM_CHECK(s, !(in.stop || in.reset) || !n.execute, "stop_reset_withdraw", 0, n.execute);
        if (in.reset)
            PSIM_CHECK(s, n.completed_count == 0 && n.step == 0 && !n.fault, "random_reset", 0, n.completed_count);
        else if (previous_step == 90)
            PSIM_CHECK(s, n.step == 90 && n.fault, "random_latched_fault", 90, n.step);
        if (!in.reset && n.completed_count != previous_count)
            PSIM_CHECK(s, previous_step == 10 && in.done && !in.error && !in.stop
                          && n.wait_timer.q && n.completed_count == previous_count + 1,
                       "completion_requires_feedback", previous_count + 1, n.completed_count);
    }
}

static bool parse_u32(const char *text, uint32_t *out)
{
    char *end;
    unsigned long long value;
    errno = 0;
    value = strtoull(text, &end, 10);
    if (errno != 0 || *text == '\0' || *end != '\0' || value == 0ULL || value > UINT32_MAX) return false;
    *out = (uint32_t)value;
    return true;
}

int main(int argc, char **argv)
{
    PSimSession s;
    uint32_t seed = 1U, cycles = 10000U;
    if (argc != 5 || strcmp(argv[1], "--seed") != 0 || strcmp(argv[3], "--long-scans") != 0
        || !parse_u32(argv[2], &seed) || !parse_u32(argv[4], &cycles)) return 2;
    psim_session_init(&s, seed);
    puts("PSIM_TRACE case,scan,time_us,start,stop,reset,done,error,legacy_tick,baseline_legacy,new_step,new_execute,new_count,new_fault,new_legacy,readback_step,readback_execute,readback_count,readback_fault,readback_legacy,new_edge_q,new_edge_previous,new_timer_q,new_timer_et,new_timer_active,new_timer_started,readback_edge_q,readback_edge_previous,readback_timer_q,readback_timer_et,readback_timer_active,readback_timer_started,new_call_count,new_call_sequence,readback_call_count,readback_call_sequence");
    helpers(&s); completion(&s); stop_reset(&s); error_priority(&s);
    unfinished(&s); invalid_step(&s); numeric_bounds(&s); integer_float(&s);
    long_sequence(&s, seed, cycles);
    return psim_finish(&s);
}
