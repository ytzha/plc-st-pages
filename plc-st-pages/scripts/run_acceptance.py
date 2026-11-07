"""Actually compile/run the immutable generic C fixture and negative gate probes."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import uuid

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / 'assets/c-simulation'
RUNNER = SKILL / 'scripts/run_c_simulation.py'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def bind_fixture(task, provenance):
    """Reuse a real earlier independent readback ONLY for pinned, unchanged fixtures."""
    p = read(provenance)
    if p.get('fixture_only') is not True:
        raise ValueError('Fixture provenance missing')
    for key in ('source_materials_sha256', 'final_st_sha256', 'readback_sources_sha256'):
        if any(sha(task / name) != value for name, value in p[key].items()):
            raise ValueError('Fixture inputs changed; obtain a genuinely new independent readback')
    pointer = read(task / 'latest-primary.json')
    primary = task / pointer['report']
    if sha(primary) != pointer['sha256'] or read(primary)['status'] != 'passed':
        raise ValueError('No current primary receipt')
    p['primary_report_sha256'] = sha(primary)
    write(task / read(task / 'simulation.json')['readback_proof'], p)

def prepare(destination):
    shutil.copytree(ASSETS / 'example', destination)
    shutil.copy2(ASSETS / 'psim.h', destination / 'psim.h')

def receipt(task, phase):
    return task / read(task / ('latest-' + phase + '.json'))['report']

def clone_verified(source, destination):
    # Copy inputs and just the two required receipts, not large executable/log archives.
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns('.runs'))
    for phase in ('primary', 'final'):
        relative = read(source / ('latest-' + phase + '.json'))['report']
        (destination / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / relative, destination / relative)

def edit(path, before, after):
    data = path.read_text(encoding='utf-8')
    if before not in data:
        raise ValueError('Missing mutation site: ' + before)
    path.write_text(data.replace(before, after, 1), encoding='utf-8')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, help='Local parent for a new isolated acceptance run')
    parser.add_argument('--vcvars')
    args = parser.parse_args()
    output = Path(args.output).resolve() / (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:6])
    output.mkdir(parents=True, exist_ok=False)
    results = []

    def invoke(case, task, phase='primary', expected='passed', codes=(), extra=()):
        command = [sys.executable, str(RUNNER), str(task), '--phase', phase]
        if args.vcvars:
            command += ['--vcvars', args.vcvars]
        command += list(extra)
        run = subprocess.run(command, capture_output=True, encoding='utf-8', timeout=120)
        (output / (case + '.stdout.log')).write_text(run.stdout, encoding='utf-8')
        (output / (case + '.stderr.log')).write_text(run.stderr, encoding='utf-8')
        try:
            data = json.loads(run.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            data = {'status': 'invalid_output'}
        accepted = (data.get('status') == expected and run.returncode == 0) if expected in ('passed', 'verified_current') else (run.returncode != 0 and data.get('status') in ('failed', 'blocked') and data.get('error_code') in codes)
        result = {'case': case, 'accepted': accepted, 'command': command, 'returncode': run.returncode, 'result': data}
        if data.get('report'):
            result['report_sha256'] = sha(Path(data['report']))
        results.append(result)
        write(output / 'results.json', {'runner_sha256': sha(RUNNER), 'results': results})
        print(json.dumps({'case': case, 'accepted': accepted, 'status': data.get('status'), 'gate': data.get('error_code')}, ensure_ascii=False), flush=True)
        if not accepted:
            raise RuntimeError('Unexpected acceptance outcome: ' + case)
        return data

    positive = output / 'positive'
    prepare(positive)
    invoke('positive-primary', positive)
    bind_fixture(positive, ASSETS / 'example/fixture-provenance.json')
    final = invoke('positive-final', positive, 'final')
    invoke('current-report', positive, 'final', 'verified_current', extra=['--check-report', final['report']])

    def task(name):
        dest = output / name
        clone_verified(positive, dest)
        return dest

    mutant = task('st-condition-difference')
    negative = ASSETS / 'negative/st-condition'
    shutil.copytree(negative / 'st', mutant / 'st', dirs_exist_ok=True)
    shutil.copy2(negative / 'readback_model.c', mutant / 'readback_model.c')
    bind_fixture(mutant, negative / 'fixture-provenance.json')
    detected = invoke('st-condition-difference', mutant, 'final', 'failed', ['test_failed'])
    failure = read(Path(detected['report']))['metrics']['first_failure']
    if failure['case'] != 'start_done_rearm' or failure['scan'] != 1 or failure['field'] != 'step':
        raise RuntimeError('Wrong condition mutation was not located at its first changed scan')

    stale = task('stale-st-report')
    edit(stale / 'st/controller_body.st', 'IF xError THEN', 'IF NOT xError THEN')
    invoke('stale-st-report', stale, 'final', 'failed', ['report_stale'], ['--check-report', str(receipt(stale, 'final'))])
    invoke('stale-st-proof', stale, 'final', 'failed', ['readback_stale'])

    unknown = task('missing-contract')
    m = read(unknown / 'simulation.json'); m['profile']['fb_contracts'] = ''
    write(unknown / 'simulation.json', m)
    invoke('missing-contract', unknown, expected='failed', codes=['unconfirmed_semantics'])
    m['profile']['fb_contracts'] = 'contracts.md'; m['critical_unknowns'] = ['Feedback cancellation semantics unknown']
    write(unknown / 'simulation.json', m)
    invoke('critical-unknown', unknown, expected='failed', codes=['unmodelled_critical_behavior'])

    empty = task('empty-cases')
    m = read(empty / 'simulation.json'); m['required_cases'] = []
    write(empty / 'simulation.json', m)
    invoke('empty-cases', empty, expected='failed', codes=['empty_tests'])
    zero = task('zero-assertions')
    (zero / 'driver.c').write_text('#include "model_types.h"\nint main(void) { PSimSession s; psim_session_init(&s, 1U); (void)psim_begin_case(&s, "empty"); return psim_finish(&s); }\n', encoding='utf-8')
    invoke('zero-assertions', zero, expected='failed', codes=['runtime_failed', 'empty_tests'])

    missing = task('missing-interface')
    edit(missing / 'new_model.c', '#include "model_types.h"', '#include "model_types.h"\nvoid invalid_interface(void) { missing_critical_fb(); }')
    invoke('missing-interface', missing, expected='failed', codes=['compile_failed'])
    bad = task('build-error')
    with (bad / 'new_model.c').open('a', encoding='utf-8') as stream:
        stream.write('\ninvalid @ syntax\n')
    invoke('build-error', bad, expected='failed', codes=['compile_failed'])
    hang = task('run-timeout')
    (hang / 'driver.c').write_text('int main(void) { volatile unsigned int ticks = 0U; for (;;) { ++ticks; } }\n', encoding='utf-8')
    invoke('run-timeout', hang, expected='failed', codes=['run_timeout'], extra=['--run-timeout', '0.25'])
    crash = task('crash')
    (crash / 'driver.c').write_text('#include <signal.h>\nint main(void) { (void)raise(SIGSEGV); return 7; }\n', encoding='utf-8')
    invoke('crash', crash, expected='failed', codes=['runtime_failed'])
    compile_hang = task('compile-timeout')
    invoke('compile-timeout', compile_hang, expected='failed', codes=['compile_timeout'], extra=['--compile-timeout', '0.001'])

    absent = task('missing-readback')
    # No deletion: make the manifest refer to an absent model instead.
    m = read(absent / 'simulation.json'); m['readback_sources'] = ['missing_readback.c']
    write(absent / 'simulation.json', m)
    invoke('missing-readback', absent, 'final', 'failed', ['primary_receipt_stale', 'invalid_path', 'untracked_dependency'])
    no_proof = task('missing-proof')
    m = read(no_proof / 'simulation.json'); m['readback_proof'] = 'absent-proof.json'
    write(no_proof / 'simulation.json', m)
    invoke('missing-proof', no_proof, 'final', 'failed', ['invalid_path'])
    old_primary = task('stale-primary')
    with (old_primary / 'new_model.c').open('a', encoding='utf-8') as stream:
        stream.write('\n/* source changed */\n')
    invoke('stale-primary', old_primary, 'final', 'failed', ['primary_receipt_stale'])

    for name, replacement, codes in [
        ('header-only-trace', '', ['missing_trace']),
        ('last-scan-only-comparison', '#if PSIM_WITH_READBACK\n    if (clock->scan == 9999U) {', ['missing_comparison']),
    ]:
        probe = task(name)
        if name == 'header-only-trace':
            edit(probe / 'driver.c', '    printf("PSIM_TRACE %s,', '#if !PSIM_WITH_READBACK\n    printf("PSIM_TRACE %s,')
            edit(probe / 'driver.c', '    PSIM_CHECK(s, psim_clock_advance(clock)', '#endif\n    PSIM_CHECK(s, psim_clock_advance(clock)')
        else:
            edit(probe / 'driver.c', '#if PSIM_WITH_READBACK\n    psim_calls_begin', replacement + '\n    psim_calls_begin')
            edit(probe / 'driver.c', '\n#endif\n    printf("PSIM_TRACE', '\n    }\n#endif\n    printf("PSIM_TRACE')
        invoke(name + '-primary', probe)
        bind_fixture(probe, ASSETS / 'example/fixture-provenance.json')
        invoke(name, probe, 'final', 'failed', codes)

    extra_inc = task('unregistered-include')
    (extra_inc / 'hidden.inc').write_text('#define HIDDEN_VALUE 5\n', encoding='utf-8')
    edit(extra_inc / 'new_model.c', '#include "model_types.h"', '#include "model_types.h"\n#include "hidden.inc"')
    invoke('unregistered-include', extra_inc, expected='failed', codes=['untracked_dependency'])
    run_header = task('output-directory-header')
    (run_header / '.runs/injected.h').write_text('#define HIDDEN_VALUE 5\n', encoding='utf-8')
    edit(run_header / 'new_model.c', '#include "model_types.h"', '#include "model_types.h"\n#include ".runs/injected.h"')
    invoke('output-directory-header', run_header, expected='failed', codes=['untracked_dependency'])
    short = task('shortened-long-sequence')
    edit(short / 'driver.c', 'long_sequence(&s, seed, cycles);', 'long_sequence(&s, seed, cycles - 1U);')
    invoke('shortened-long-sequence', short, expected='failed', codes=['missing_cases'])

    msource = task('c-disguised-as-st')
    m = read(msource / 'simulation.json'); m['final_st'] = ['new_model.c']
    write(msource / 'simulation.json', m)
    invoke('c-disguised-as-st', msource, 'final', 'failed', ['invalid_manifest'])

    summary = {'status': 'passed', 'checks': len(results), 'runner_sha256': sha(RUNNER),
               'positive_final_report': final['report'], 'primary_checks': read(receipt(positive, 'primary'))['metrics']['checks'],
               'final_metrics': read(receipt(positive, 'final'))['metrics'],
               'mutant_first_failure': failure, 'target_ide_compile': 'not_performed', 'machine_test': 'not_performed',
               'independence': 'Reuses pinned real independent-context fixture provenance; no new readback is claimed on reruns.',
               'results': results}
    write(output / 'acceptance.json', summary)
    print(json.dumps({'status': 'passed', 'checks': len(results), 'report': str(output / 'acceptance.json')}, ensure_ascii=False))
    return 0

if __name__ == '__main__':
    from simulation_policy import require_simulation_enabled
    require_simulation_enabled()
    sys.exit(main())
