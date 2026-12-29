# 출제각: 녹음된 수능 영어 듣기 문제를 번호마다 섞어 시험지 한 장을 만든다.
# 실행하기 전에 정하는 값: USED(이미 준 출제 번호 목록), BIG(확대), READ(화면낭독)
import json, random, subprocess
BASE = globals().get('BASE', 'https://raw.githubusercontent.com/CathyPalug/chuljegak-exam/main/')
def get(f):
    return subprocess.run(['curl', '-sSfL', '-m', '30', BASE + f], capture_output=True, check=True).stdout.decode('utf-8')
bank = json.loads(get('csat_bank.json'))
sets, used = bank['sets'], [str(u) for u in USED if len(str(u)) == 16]
def pick(i):  # 아직 안 준 문제를 먼저 고르고, 다 줬으면 바로 앞 시험지와만 겹치지 않게 한다
    every = [str(k + 1) for k in range(len(sets))]
    return random.choice([k for k in every if all(u[i] != k for u in used)] or [k for k in every if k != used[-1][i]] or every)
code = ''.join(pick(i) for i in range(16))  # 16번과 17번은 같은 담화라 한 묶음이다
qs, marks, t = [], [], bank['head']
for i, k in enumerate(code):
    s = sets[int(k) - 1]
    marks.append(round(t, 1)); qs.append(s['q'][i]); t += s['sec'][i]
marks.append(round(t, 1)); qs.append(sets[int(code[15]) - 1]['q'][16])
exam = {**{k: bank[k] for k in ('subject', 'period', 'forms', 'fixed', 'rate', 'intro')}, 'title': '수능 영어 듣기 모의평가 · 출제 번호 ' + code, 'big': bool(BIG), 'read': bool(READ), 'questions': qs, 'marks': marks,
        'audio': [BASE + 'csat/' + f + '.mp3' for f in ['head', *(f's{k}q{i + 1:02d}' for i, k in enumerate(code)), 'tail']]}
html = get('exam_template.html')
assert html.count('__EXAM_JSON__') == 1 and len(qs) == 17
name = f'수능_영어듣기_{len(used) + 1}회.html'
open(name, 'w', encoding='utf-8').write(html.replace('__EXAM_JSON__', json.dumps(exam, ensure_ascii=False).replace('<', '\\u003c')))
print(name, '· 출제 번호', code, '· 약', round(t / 60), '분')
