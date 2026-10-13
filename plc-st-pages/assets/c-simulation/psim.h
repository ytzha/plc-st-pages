#ifndef PLC_ST_PSIM_H
#define PLC_ST_PSIM_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <inttypes.h>
#include <limits.h>
#include <float.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

_Static_assert(sizeof(int16_t) == 2 && sizeof(int32_t) == 4, "fixed-width integers required");
_Static_assert(sizeof(size_t) >= 4, "host size_t must represent an int32 array offset");
_Static_assert(sizeof(float) == 4 && FLT_RADIX == 2 && FLT_MANT_DIG == 24, "binary32 required");
_Static_assert(sizeof(double) == 8 && DBL_MANT_DIG == 53, "binary64 required");

/* Task driver selects one log during each model step. No PLC state is changed. */
typedef struct {
    char sequence[1024];
    uint64_t count;
    uint64_t now_us;
    size_t used;
    bool overflow;
} PSimCallLog;
extern PSimCallLog *psim_current_call_log;

static inline void psim_calls_begin(PSimCallLog *log, uint64_t now_us)
{
    memset(log, 0, sizeof(*log));
    log->now_us = now_us;
    psim_current_call_log = log;
}

static inline void psim_calls_end(void) { psim_current_call_log = NULL; }

static inline void psim_note_call(const char *kind, uint64_t arg1, uint64_t arg2, uint64_t arg3)
{
    PSimCallLog *log = psim_current_call_log;
    int written;
    if (log == NULL) return;
    ++log->count;
    written = snprintf(log->sequence + log->used, sizeof(log->sequence) - log->used,
                       "%s%s:%" PRIu64 ":%" PRIu64 ":%" PRIu64 ":%" PRIu64,
                       log->used == 0U ? "" : "|", kind, arg1, arg2, arg3, log->now_us);
    if (written < 0 || (size_t)written >= sizeof(log->sequence) - log->used) {
        log->overflow = true;
        log->used = sizeof(log->sequence) - 1U;
    } else log->used += (size_t)written;
}

typedef struct {
    uint64_t now_us;
    uint64_t scan;
    uint32_t cycle_us;
} PSimClock;

static inline bool psim_clock_init(PSimClock *c, uint32_t cycle_us)
{
    if (cycle_us == 0U) return false;
    c->now_us = 0U;
    c->scan = 0U;
    c->cycle_us = cycle_us;
    return true;
}

static inline bool psim_clock_advance(PSimClock *c)
{
    if (c->cycle_us == 0U || c->now_us > UINT64_MAX - c->cycle_us || c->scan == UINT64_MAX)
        return false;
    c->now_us += c->cycle_us;
    c->scan += 1U;
    return true;
}

typedef struct { bool previous; bool q; } PSimRTrig;

static inline bool psim_r_trig(PSimRTrig *fb, bool clk)
{
    psim_note_call("R_TRIG", clk ? 1U : 0U, 0U, 0U);
    fb->q = clk && !fb->previous;
    fb->previous = clk;
    return fb->q;
}

/* Logical contract: update only when called; IN false resets; PT zero is immediate.
   now_us is monotonic virtual time, not the representation of vendor TIME memory. */
typedef struct {
    bool active;
    bool q;
    uint64_t started_us;
    uint64_t elapsed_us;
} PSimTON;

static inline bool psim_ton(PSimTON *fb, bool in, uint64_t pt_us, uint64_t now_us)
{
    psim_note_call("TON", in ? 1U : 0U, pt_us, now_us);
    if (!in) {
        memset(fb, 0, sizeof(*fb));
        return true;
    }
    if (!fb->active) {
        fb->active = true;
        fb->started_us = now_us;
    }
    if (now_us < fb->started_us) return false;
    fb->elapsed_us = now_us - fb->started_us;
    fb->q = fb->elapsed_us >= pt_us;
    if (fb->elapsed_us > pt_us) fb->elapsed_us = pt_us;
    return true;
}

static inline bool psim_i32_add(int32_t a, int32_t b, int32_t *out)
{
    int64_t wide = (int64_t)a + (int64_t)b;
    if (wide < INT32_MIN || wide > INT32_MAX) return false;
    *out = (int32_t)wide;
    return true;
}

static inline bool psim_i32_mul(int32_t a, int32_t b, int32_t *out)
{
    int64_t wide = (int64_t)a * (int64_t)b;
    if (wide < INT32_MIN || wide > INT32_MAX) return false;
    *out = (int32_t)wide;
    return true;
}

static inline bool psim_index(int32_t lower, int32_t upper, int32_t requested, size_t *offset)
{
    int64_t delta;
    if (lower > upper || requested < lower || requested > upper) return false;
    delta = (int64_t)requested - (int64_t)lower;
    *offset = (size_t)delta;
    return true;
}

/* Explicit binary32 rounding points for profiles that require these operations. */
static inline float psim_f32_add(float a, float b) { volatile float r = a + b; return r; }
static inline float psim_f32_mul(float a, float b) { volatile float r = a * b; return r; }

static inline bool psim_f32_div(float a, float b, float *out)
{
    volatile float result;
    if (!isfinite(a) || !isfinite(b) || b == 0.0F) return false;
    result = a / b;
    if (!isfinite(result)) return false;
    *out = result;
    return true;
}

static inline bool psim_close(double expected, double actual, double abs_tol, double rel_tol)
{
    double limit;
    if (!isfinite(expected) || !isfinite(actual) || !isfinite(abs_tol) || !isfinite(rel_tol)
        || abs_tol < 0.0 || rel_tol < 0.0) return false;
    limit = fmax(abs_tol, rel_tol * fmax(fabs(expected), fabs(actual)));
    return fabs(expected - actual) <= limit;
}

/* Evaluate side-effectful operands as separate statements before using this helper. */
static inline bool psim_and_values(bool left, bool right) { return left & right; }

static inline uint32_t psim_random(uint32_t *state)
{
    uint32_t value = *state;
    value ^= value << 13;
    value ^= value >> 17;
    value ^= value << 5;
    *state = value;
    return value;
}

#define PSIM_MAX_CASES 64U
typedef struct { const char *id; uint64_t checks; uint64_t failures; } PSimCase;
typedef struct {
    const char *case_id;
    const char *field;
    const char *file;
    int line;
    uint64_t scan;
    uint64_t now_us;
    double expected;
    double actual;
} PSimFailure;
typedef struct {
    PSimCase cases[PSIM_MAX_CASES];
    size_t case_count;
    size_t current;
    uint64_t checks;
    uint64_t failures;
    uint64_t scans;
    uint64_t regression_checks;
    uint64_t comparison_checks;
    uint64_t long_sequence_scans;
    uint64_t scan;
    uint64_t now_us;
    uint32_t seed;
    PSimFailure first;
} PSimSession;

static inline void psim_json_string(const char *value)
{
    const unsigned char *p = (const unsigned char *)value;
    putchar('"');
    while (*p != 0U) {
        if (*p == '"' || *p == '\\') { putchar('\\'); putchar(*p); }
        else if (*p < 32U) { printf("\\u%04x", (unsigned int)*p); }
        else putchar(*p);
        ++p;
    }
    putchar('"');
}

static inline void psim_json_number(double value)
{
    if (isfinite(value)) printf("%.17g", value);
    else fputs("null", stdout);
}

static inline void psim_print_failure(const PSimFailure *f)
{
    fputs("{\"case\":", stdout); psim_json_string(f->case_id);
    fputs(",\"field\":", stdout); psim_json_string(f->field);
    fputs(",\"file\":", stdout); psim_json_string(f->file);
    printf(",\"line\":%d,\"scan\":%" PRIu64 ",\"time_us\":%" PRIu64 ",\"expected\":",
           f->line, f->scan, f->now_us);
    psim_json_number(f->expected);
    fputs(",\"actual\":", stdout); psim_json_number(f->actual);
    printf(",\"nonfinite\":%s}", (!isfinite(f->expected) || !isfinite(f->actual)) ? "true" : "false");
}

static inline void psim_session_init(PSimSession *s, uint32_t seed)
{
    memset(s, 0, sizeof(*s));
    s->seed = seed;
}

static inline bool psim_begin_case(PSimSession *s, const char *id)
{
    size_t i;
    if (s->case_count >= PSIM_MAX_CASES) return false;
    for (i = 0U; i < s->case_count; ++i) {
        if (strcmp(s->cases[i].id, id) == 0) return false;
    }
    s->current = s->case_count;
    s->cases[s->case_count].id = id;
    s->case_count += 1U;
    s->scan = 0U;
    s->now_us = 0U;
    return true;
}

static inline void psim_check(PSimSession *s, bool condition, const char *field,
                             double expected, double actual, const char *file, int line)
{
    PSimCase *c;
    if (s->case_count == 0U) {
        if (!psim_begin_case(s, "__invalid_unscoped_check")) return;
        condition = false;
    }
    c = &s->cases[s->current];
    ++c->checks;
    ++s->checks;
    if (!condition) {
        ++c->failures;
        ++s->failures;
        if (s->failures == 1U) {
            s->first.case_id = c->id;
            s->first.field = field;
            s->first.file = file;
            s->first.line = line;
            s->first.scan = s->scan;
            s->first.now_us = s->now_us;
            s->first.expected = expected;
            s->first.actual = actual;
            fputs("PSIM_FAILURE ", stdout);
            psim_print_failure(&s->first);
            putchar('\n');
        }
    }
}

#define PSIM_CHECK(s, condition, field, expected, actual) \
    do { \
        bool psim_condition_ = (condition); \
        double psim_expected_ = (double)(expected); \
        double psim_actual_ = (double)(actual); \
        psim_check((s), psim_condition_, (field), psim_expected_, psim_actual_, __FILE__, __LINE__); \
    } while (0)
#define PSIM_REGRESSION(s, condition, field, expected, actual) \
    do { ++(s)->regression_checks; PSIM_CHECK((s), condition, field, expected, actual); } while (0)
#define PSIM_COMPARE(s, condition, field, expected, actual) \
    do { ++(s)->comparison_checks; PSIM_CHECK((s), condition, field, expected, actual); } while (0)

static inline int psim_finish(PSimSession *s)
{
    size_t i;
    bool empty = s->checks == 0U || s->case_count == 0U;
    for (i = 0U; i < s->case_count; ++i) if (s->cases[i].checks == 0U) empty = true;
    if (empty) {
        if (s->case_count == 0U) (void)psim_begin_case(s, "__empty");
        PSIM_CHECK(s, false, "nonempty_tests", 1, 0);
    }
    fputs("PSIM_RESULT {\"cases\":[", stdout);
    for (i = 0U; i < s->case_count; ++i) {
        if (i != 0U) putchar(',');
        fputs("{\"id\":", stdout); psim_json_string(s->cases[i].id);
        printf(",\"checks\":%" PRIu64 ",\"failures\":%" PRIu64 "}",
               s->cases[i].checks, s->cases[i].failures);
    }
    printf("],\"checks\":%" PRIu64 ",\"failures\":%" PRIu64 ",\"scans\":%" PRIu64
           ",\"regression_checks\":%" PRIu64 ",\"comparison_checks\":%" PRIu64
           ",\"long_sequence_scans\":%" PRIu64 ",\"seed\":%" PRIu32 ",\"first_failure\":",
           s->checks, s->failures, s->scans, s->regression_checks, s->comparison_checks,
           s->long_sequence_scans, s->seed);
    if (s->failures == 0U) fputs("null", stdout); else psim_print_failure(&s->first);
    fputs("}\n", stdout);
    return s->failures == 0U ? 0 : 1;
}

#endif
