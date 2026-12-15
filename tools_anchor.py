import json, re, sys

d = json.load(open('data/events_prologue.json'))
byid = {e['id']: e for e in d}

def core(t):
    t = t.strip()
    t = t.strip('「」')
    # remove trailing narration verbs
    t = re.sub(r'(と聞く|と言う|と答える|と返す|と呟く|する|してみる|みる|てみる|と提案する)。?$', '', t)
    t = t.rstrip('。')
    return t

def find_anchor(lines, choice, start=0):
    c = core(choice['text'])
    if not c:
        return None
    best = None
    for i in range(start, len(lines)):
        lt = lines[i]['text']
        lc = lt.strip().strip('「」').rstrip('。')
        if c and (c in lc or lc in c) and len(lc) >= 4:
            return i
    # fallback: partial match on first 8 chars
    frag = c[:8]
    for i in range(start, len(lines)):
        if frag and frag in lines[i]['text']:
            return i
    return None

for e in d:
    if not e['choices']:
        continue
    lines = e['lines']
    anchors = []
    pos = 0
    for ch in e['choices']:
        a = find_anchor(lines, ch, pos)
        anchors.append(a)
        if a is not None:
            pos = a + 1
    print(f"== {e['id']} lines={len(lines)} choices={len(e['choices'])} anchors={anchors}")
    for i, ch in enumerate(e['choices']):
        print(f"   ch{i} anchor={anchors[i]} :: {ch['text'][:44]}")
