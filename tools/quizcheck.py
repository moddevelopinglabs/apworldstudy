"""Check that multiple-choice answers can't be guessed from their length.

    python3 tools/quizcheck.py assets/ch7-data.js     # check a built data file

A question is flagged when its right answer is much longer than every wrong
choice. The whole quiz fails if any question is flagged, if the right answer
is the longest choice much more often than chance (25%) or almost never, or if
right answers are on average much longer or shorter than wrong ones.
"""
import json, re, sys

def check_quiz(questions):
    mc = [q for q in questions if q['type'] == 'mc']
    if not mc:
        return True, 'No multiple-choice questions.'
    flagged, longest, shortest, ratios = [], 0, 0, []
    for q in mc:
        L = len(q['answer']); W = [len(w) for w in q['wrong']]
        mean = sum(W) / len(W)
        ratios.append(L / mean)
        if L > max(W): longest += 1
        if L < min(W): shortest += 1
        if L > 1.25 * max(W) + 4 or L > 1.5 * mean + 4:
            flagged.append(f'  - {q["q"][:70]}  (right answer {L} chars, wrong ones {W})')
    n = len(mc)
    avg = sum(ratios) / n
    lines = [f'{n} multiple-choice questions: right answer is the longest in {longest} ({longest * 100 // n}%), '
             f'the shortest in {shortest} ({shortest * 100 // n}%); average length ratio {avg:.2f} (1.00 is even).']
    ok = True
    if flagged:
        ok = False; lines.append(f'{len(flagged)} questions where the right answer stands out by length:'); lines += flagged
    if longest / n > 0.35:
        ok = False; lines.append('The right answer is the longest choice too often (limit 35%).')
    if n >= 20 and longest / n < 0.12:
        ok = False; lines.append('The right answer is almost never the longest choice (under 12%), which gives it away the other way.')
    if shortest / n > 0.45:
        ok = False; lines.append('The right answer is the shortest choice too often (limit 45%).')
    if not 0.85 <= avg <= 1.15:
        ok = False; lines.append('Right answers are on average too much longer or shorter than wrong ones (allowed 0.85 to 1.15).')
    return ok, '\n'.join(lines)

def load_data_file(path):
    m = re.search(r'^\s*quiz: (\[.*\]),$', open(path).read(), re.M)
    return json.loads(m.group(1))

if __name__ == '__main__':
    bad = False
    for path in sys.argv[1:]:
        ok, report = check_quiz(load_data_file(path))
        print(f'{path}: {"OK" if ok else "FAIL"}\n{report}\n')
        bad |= not ok
    sys.exit(1 if bad else 0)
