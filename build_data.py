#!/usr/bin/env python3
"""『隣の焚火は青春い』序盤版データ構築。
- assets/sprites から sprite_map.json を生成
- bg_map.json / bgm_map.json（対応表）を生成
- events_prologue.json に手作業の分岐仕分け(splits)を適用し events_play.json を生成
"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data')

# ---------------- sprite map ----------------
COSTUMES = ['casual_summer', 'casual_winter', 'swimsuit2', 'swimsuit', 'halloween',
            'roomwear', 'yukata', 'apron', 'armband', 'tennis', 'work']
CHAR_PREFIX = {'karen': 'A_karen', 'maria': 'B_maria', 'natsu': 'C_natsu',
               'mashiro': 'D_mashiro', 'rin': 'E_rin'}

def build_sprite_map():
    smap = {}
    sdir = os.path.join(ROOT, 'assets', 'sprites')
    for char, pref in CHAR_PREFIX.items():
        entry = {}
        for path in sorted(glob.glob(os.path.join(sdir, char, '*.png'))):
            fn = os.path.basename(path)
            rest = fn[len(pref) + 1:-4]  # strip "A_karen_" and ".png"
            costume = 'uniform'
            expr = rest
            for c in COSTUMES:
                if rest == c:
                    costume, expr = c, 'normal'
                    break
                if rest.startswith(c + '_'):
                    costume, expr = c, rest[len(c) + 1:]
                    break
            else:
                if rest == 'normal':
                    expr = 'normal'
            entry.setdefault(costume, {})[expr] = f'assets/sprites/{char}/{fn}'
        smap[char] = entry
    subs = {}
    for path in sorted(glob.glob(os.path.join(sdir, 'sub', '*.png'))):
        fn = os.path.basename(path)
        m = re.match(r'sub_(\w+?)_(.+)\.png', fn)
        if m:
            subs.setdefault(m.group(1), {})[m.group(2)] = f'assets/sprites/sub/{fn}'
    smap['sub'] = subs
    return smap

# ---------------- bg map ----------------
# 優先順にキーワード照合。file=None はグラデーション代用。
BG_RULES = [
    ('カレン宅', 'カレン宅.webp'), ('マリア宅', 'マリア宅.webp'), ('ナツ宅', 'ナツ宅.webp'),
    ('マシロ宅', 'マシロ宅.webp'), ('リン宅', 'リン宅.webp'),
    ('水族館', '水族館.webp'), ('文化祭ステージ', '文化祭ステージ.webp'), ('文化祭喫茶', '文化祭喫茶.webp'),
    ('テニスコート', 'テニスコート.webp'), ('音楽室', '音楽室.webp'), ('軽音楽部', '音楽室.webp'),
    ('図書室', '図書室.webp'), ('居酒屋', '居酒屋.webp'), ('酔ってきな', '居酒屋.webp'),
    ('イオソ', 'デパート.webp'), ('デパート', 'デパート.webp'), ('店内', '店内.webp'),
    ('ジム', 'ジム.webp'), ('グラウンド', 'グラウンド.webp'), ('校庭', 'グラウンド.webp'),
    ('校門', '校門.webp'), ('教室', '教室.webp'), ('生徒会室', '教室.webp'),
    ('石浜', '海岸.webp'), ('海沿い', '海岸.webp'), ('海岸', '海岸.webp'), ('海', '海岸.webp'),
    ('自室', '自室.webp'), ('主人公の家', '自宅.webp'), ('祖母の家', '自宅.webp'), ('自宅', '自宅.webp'),
    ('商店街', '街並み.webp'), ('街並み', '街並み.webp'), ('住宅街', '街並み.webp'),
    ('通学路', '街並み.webp'), ('帰り道', '街並み.webp'), ('帰宅途中', '街並み.webp'),
    ('神社', None), ('境内', None), ('石段', None), ('屋台', None), ('花火', None),
    ('公園', None), ('廊下', None), ('屋上', None), ('駅', None), ('体育館', None),
    ('空き地', None), ('夜空', None), ('職員室', '教室.webp'), ('部室', None), ('校舎', None),
]
GRADIENTS = {
    '神社': 'shrine', '境内': 'shrine', '石段': 'shrine', '屋台': 'festival', '花火': 'fireworks',
    '公園': 'park', '廊下': 'corridor', '屋上': 'rooftop', '駅': 'station', '体育館': 'gymhall',
    '空き地': 'park', '夜空': 'night', '部室': 'corridor', '校舎': 'school',
}

def build_bg_map():
    return {'rules': BG_RULES, 'gradients': GRADIENTS,
            'dir': 'assets/extracted/bg/'}

# ---------------- bgm map ----------------
BGM_TRACKS = {
    'title':        ('assets/bgm/title.mp3', '放課後アフタースクール'),
    'daily':        ('assets/bgm/daily.mp3', 'ルート海岸線'),
    'morning':      ('assets/bgm/morning.mp3', '朝露の小庭'),
    'school':       ('assets/bgm/school.mp3', '変わらないもの'),
    'evening':      ('assets/bgm/evening.mp3', 'さようならのうた'),
    'evening_town': ('assets/bgm/evening_town.mp3', '夕餉の街並み'),
    'festival':     ('assets/bgm/festival.mp3', 'ファンク和風'),
    'festival2':    ('assets/bgm/festival2.mp3', 'ちゃっかり七兵衛'),
    'night':        ('assets/bgm/night.mp3', '朧月'),
    'night_tender': ('assets/bgm/night_tender.mp3', 'You Far Away'),
    'comic':        ('assets/bgm/comic.mp3', 'Do you have any evidence?'),
    'gag':          ('assets/bgm/gag.mp3', 'ヤラカシーノ'),
    'ex_sport':     ('assets/extracted/bgm/sport.m4a', '（抽出BGM）sport'),
    'ex_study':     ('assets/extracted/bgm/study.m4a', '（抽出BGM）study'),
    'ex_shop':      ('assets/extracted/bgm/shop.m4a', '（抽出BGM）shop'),
    'ex_date':      ('assets/extracted/bgm/date.m4a', '（抽出BGM）date'),
}
def bgm_resolve(desc, event_id=''):
    """bgm説明文→トラックキー。"""
    d = desc or ''
    if 'FEST' in event_id or '花火' in d or '夏祭り' in d:
        return 'festival2' if '賑やか' in d else 'festival'
    if '緊張' in d:
        return 'ex_study'
    if 'スポーティ' in d:
        return 'ex_sport'
    if 'コミカル' in d:
        return 'comic'
    if '静か' in d:
        return 'night_tender'
    if '恋愛' in d:
        return 'night_tender'
    if '穏やか' in d:
        return 'daily'
    if d.strip():
        return 'school'
    return None

# ---------------- effects parser ----------------
CHAR_OF_PREFIX = {'A': 'karen', 'B': 'maria', 'C': 'natsu', 'D': 'mashiro', 'E': 'rin'}
NAME2CHAR = {'カレン': 'karen', 'マリア': 'maria', 'ナツ': 'natsu', 'マシロ': 'mashiro', 'リン': 'rin'}

def parse_effects(ev):
    txt = (ev.get('rewards') or '')
    eff = {'stats': {}, 'affection': {}, 'money': 0, 'rank': None}
    heroine = None
    m = re.match(r'([A-E])_', ev['id'])
    if m:
        heroine = CHAR_OF_PREFIX[m.group(1)]
    tgt = (ev.get('fields') or {}).get('対象キャラクター', '')
    for nm, ck in NAME2CHAR.items():
        if nm in tgt:
            heroine = ck
    for stat in ['学力', '魅力', '勇気']:
        mm = re.search(stat + r'[＋+](\d+)', txt)
        if mm:
            eff['stats'][stat] = eff['stats'].get(stat, 0) + int(mm.group(1))
        mm = re.search(stat + r'[−\-－](\d+)', txt)
        if mm:
            eff['stats'][stat] = eff['stats'].get(stat, 0) - int(mm.group(1))
    if '全能力' in txt:
        mm = re.search(r'全能力[＋+](\d+)', txt)
        if mm:
            for stat in ['学力', '魅力', '勇気']:
                eff['stats'][stat] = eff['stats'].get(stat, 0) + int(mm.group(1))
    # affection: named first
    named = False
    for nm, ck in NAME2CHAR.items():
        mm = re.search(nm + r'(?:の)?内部好感度[＋+](\d+)', txt)
        if mm:
            eff['affection'][ck] = eff['affection'].get(ck, 0) + int(mm.group(1))
            named = True
    if not named:
        mm = re.search(r'内部好感度[＋+](\d+)', txt)
        if mm and heroine:
            eff['affection'][heroine] = eff['affection'].get(heroine, 0) + int(mm.group(1))
    mm = re.search(r'所持金[＋+](\d+)', txt)
    if mm:
        eff['money'] += int(mm.group(1))
    mm = re.search(r'(?:関係)?ランク(\d+)(?:に上昇|到達|へ)', txt)
    if mm and heroine:
        eff['rank'] = {'char': heroine, 'to': int(mm.group(1))}
    return eff

# ---------------- splits (hand-authored) ----------------
# L(a,b)=lines a..b inclusive / C=list of (choiceIndex,(a,b),altRange,altMode) / G=festival gate
def L(a, b): return {'lines': [a, b]}
def C(*opts):
    out = []
    for o in opts:
        d = {'ci': o[0], 'lines': list(o[1]) if o[1] else None}
        if len(o) > 2 and o[2]:
            d['alt'] = list(o[2])
            d['altMode'] = o[3] if len(o) > 3 else 'affLow'
        out.append(d)
    return {'choice': out}
def G(pre, ok, ng, main_from):
    return {'gate': {'pre': list(pre), 'ok': list(ok), 'ng': list(ng), 'mainFrom': main_from}}

SPLITS = {
 'OP_001': [L(0, 57), C((0, (58, 61)), (1, (62, 67), (68, 72), 'random'), (2, (73, 75))), L(76, 102)],
 'A_FIRST': [L(0, 12), C((0, (13, 19)), (1, (20, 27)), (2, (28, 34))), L(35, 42)],
 'B_FIRST': [L(0, 13), C((0, (14, 19)), (1, (20, 23)), (2, (24, 26))), L(27, 34)],
 'C_FIRST': [L(0, 11), C((0, (12, 14)), (1, (15, 18))), L(19, 30)],
 'D_FIRST': [L(0, 13), C((0, (14, 18)), (1, (19, 23)), (2, (24, 28))), L(29, 35)],
 'E_FIRST': [L(0, 12), C((0, (13, 17)), (1, (18, 22)), (2, (23, 26))), L(27, 34)],
 'A_RANK_01': [L(0, 15), C((0, (16, 20)), (1, (21, 28), (29, 35), 'condFail'), (2, (36, 41))), L(42, 52)],
 'A_RANK_02': [L(0, 17), C((0, (18, 22)), (1, (23, 28), (29, 33), 'affLow'), (2, (34, 39))), L(40, 48)],
 'B_RANK_01': [L(0, 17), C((0, (18, 22)), (1, (23, 27)), (2, (28, 30))), L(31, 39)],
 'B_RANK_02': [L(0, 14), C((0, (15, 22)), (1, (23, 29), (30, 35), 'condFail'), (2, (36, 39))), L(40, 48)],
 'C_RANK_01': [L(0, 14), C((0, (15, 21)), (1, (22, 27)), (2, (28, 33), (34, 39), 'affLow')), L(40, 50)],
 'C_RANK_02': [L(0, 16), C((0, (17, 21), (22, 27), 'affLow'), (1, (28, 33)), (2, (34, 38))), L(39, 48)],
 'D_RANK_01': [L(0, 15), C((0, (16, 22)), (1, (23, 28)), (2, (29, 35))), L(36, 48)],
 'D_RANK_02': [L(0, 8), C((0, (9, 19)), (1, (20, 26)), (2, (27, 32))), L(33, 45)],
 'E_RANK_01': [L(0, 16), C((0, (17, 24)), (1, (25, 32)), (2, (33, 40), (41, 47), 'condFail')), L(48, 55)],
 'E_RANK_02': [L(0, 14), C((0, (15, 18)), (1, (19, 24), (25, 29), 'condFail'), (2, (30, 35))), L(36, 50)],
 'A_TANABATA': [L(0, 19), C((0, (20, 28)), (1, (29, 37)), (2, (38, 44))), L(45, 54),
                C((3, (55, 59)), (4, (60, 68), (69, 73), 'affLow'), (5, (74, 79))), L(80, 80)],
 'B_TANABATA': [L(0, 17), C((0, (18, 23)), (1, (24, 28)), (2, (29, 33))), L(34, 47)],
 'C_TANABATA': [L(0, 10), C((0, (11, 16)), (1, (17, 25), (26, 31), 'affLow')), L(32, 41),
                C((3, (42, 47)), (4, (48, 53)), (5, (54, 61)))],
 'D_TANABATA': [L(0, 18), C((0, (19, 24)), (1, (25, 30)), (2, (31, 36))), L(37, 45)],
 'E_TANABATA': [L(0, 17), C((0, (18, 22)), (1, (23, 27)), (2, (28, 33))), L(34, 46),
                C((3, (47, 51)), (4, (52, 56)), (5, (57, 62))), L(63, 63)],
 'FLOW_FEST_GROUP': [L(0, 19), C((0, None), (1, None), (2, None)), L(20, 42)],
 'FLOW_EXAM1_STUDY': [L(0, 28), C((0, (29, 32)), (1, (33, 36)), (2, (37, 39))), L(40, 45)],
 'RESCUE_FEST': [L(0, 13), C((0, (14, 16)), (1, (17, 18)), (2, (19, 20))), L(21, 52)],
 'A_SUMMER_FESTIVAL': [G((0, 14), (15, 16), (17, 22), 23),
    L(23, 34), C((0, (35, 41)), (1, (42, 48)), (2, (49, 54))), L(55, 83),
    C((3, (84, 94), (95, 105), 'affLow'), (4, (106, 119)), (5, (120, 125))), L(126, 137),
    C((6, (138, 146), (147, 151), 'affLow'), (7, (152, 157)), (8, (158, 164))), L(165, 182),
    C((9, (183, 187)), (10, (188, 193)), (11, (194, 202))), L(203, 203)],
 'B_SUMMER_FESTIVAL': [G((0, 8), (9, 10), (11, 14), 15),
    L(15, 24), C((0, (25, 28)), (1, (29, 33)), (2, (34, 39))), L(40, 50),
    C((3, (51, 54)), (4, (55, 57)), (5, (58, 61))), L(62, 68),
    C((6, (69, 71)), (7, (72, 74)), (8, (75, 76))), L(77, 77)],
 'C_SUMMER_FESTIVAL': [G((0, 7), (8, 8), (9, 11), 12),
    L(12, 15), C((0, (16, 18)), (1, (19, 22)), (2, (23, 25))), L(26, 40),
    C((3, (41, 44)), (4, (45, 47)), (5, (48, 52), (53, 55), 'condFail')), L(56, 64),
    C((6, (65, 71), (72, 75), 'affLow'), (7, (76, 78)), (8, (79, 82))), L(83, 83)],
 'D_SUMMER_FESTIVAL': [G((0, 6), (7, 7), (8, 10), 11),
    L(11, 29), C((0, (30, 31)), (1, (33, 36)), (2, (37, 41))), L(42, 46),
    C((3, (47, 51)), (4, (52, 55)), (5, (56, 61))), L(62, 66),
    C((6, (67, 68)), (7, (69, 72)), (8, (73, 75))), L(76, 76)],
 'E_SUMMER_FESTIVAL': [G((0, 5), (6, 6), (7, 9), 10),
    L(10, 25), C((0, (26, 30)), (1, (31, 34)), (2, (35, 38))), L(39, 44),
    C((3, (45, 47)), (4, (48, 50)), (5, (51, 54))), L(55, 62),
    C((6, (63, 64)), (7, (65, 67)), (8, (68, 70))), L(71, 71)],
}

def build_play():
    src = json.load(open(os.path.join(DATA, 'events_prologue.json'), encoding='utf-8'))
    out = []
    split_ids, prov_ids = [], []
    for ev in src:
        lines = ev['lines']
        def rng(a, b):
            return lines[a:b + 1]
        script = []
        if ev['id'] in SPLITS:
            split_ids.append(ev['id'])
            for node in SPLITS[ev['id']]:
                if 'lines' in node:
                    script.append({'lines': rng(*node['lines'])})
                elif 'gate' in node:
                    g = node['gate']
                    script.append({'gate': {
                        'pre': rng(*g['pre']), 'ok': rng(*g['ok']), 'ng': rng(*g['ng']),
                        'mainFrom': g['mainFrom']}})
                    # main part is described by following nodes; mark gate so engine
                    # can play pre+ok/ng separately from the rest
                elif 'choice' in node:
                    opts = []
                    for o in node['choice']:
                        ch = ev['choices'][o['ci']]
                        d = {'text': ch['text'], 'condition': ch.get('condition', ''),
                             'lines': rng(*o['lines']) if o['lines'] else []}
                        if 'alt' in o:
                            d['alt'] = rng(*o['alt'])
                            d['altMode'] = o.get('altMode', 'affLow')
                        opts.append(d)
                    script.append({'choice': opts})
        elif ev['choices']:
            prov_ids.append(ev['id'])
            script.append({'lines': lines})
            opts = []
            for ch in ev['choices']:
                br = (ch.get('branches') or [{}])[0]
                opts.append({'text': ch['text'], 'condition': ch.get('condition', ''),
                             'lines': [], 'provisional': True,
                             'description': br.get('description', '')})
            script.append({'choice': opts})
        else:
            script.append({'lines': lines})
        heroine = None
        m = re.match(r'([A-E])_', ev['id'])
        if m:
            heroine = CHAR_OF_PREFIX[m.group(1)]
        out.append({
            'id': ev['id'], 'name': ev['name'], 'type': ev['type'], 'date': ev['date'],
            'conditions': ev['conditions'], 'cast': ev['cast'], 'background': ev['background'],
            'bgm': ev['bgm'], 'bgmTrack': bgm_resolve(ev['bgm'], ev['id']),
            'heroine': heroine, 'fields': ev.get('fields') or {},
            'flags': ev.get('flags_canonical') or ev.get('flags') or [],
            'effects': parse_effects(ev), 'script': script,
            'split': ev['id'] in SPLITS,
        })
    return out, split_ids, prov_ids

def main():
    smap = build_sprite_map()
    json.dump(smap, open(os.path.join(DATA, 'sprite_map.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    n_sprites = sum(len(e2) for e in smap.values() for e2 in e.values())
    json.dump(build_bg_map(), open(os.path.join(DATA, 'bg_map.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    json.dump({k: {'file': v[0], 'title': v[1]} for k, v in BGM_TRACKS.items()},
              open(os.path.join(DATA, 'bgm_map.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    play, split_ids, prov_ids = build_play()
    json.dump(play, open(os.path.join(DATA, 'events_play.json'), 'w', encoding='utf-8'),
              ensure_ascii=False)
    print('sprites mapped:', n_sprites)
    print('events:', len(play), 'split:', len(split_ids), 'provisional:', prov_ids)
    print('split ids:', split_ids)

if __name__ == '__main__':
    main()
