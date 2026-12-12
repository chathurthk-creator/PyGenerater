import json, copy
s = json.load(open('stories/the_eighth_name.json'))
E = {  # index -> new text, or None to delete
 2: "Just an old leather-bound register from a hotel closed for nearly twenty years.",
 3: "On one page, seven names in neat handwriting.",
 7: None,
 8: "Every name had been written with the same pen pressure, the same slant, the same unusual crossed T.",
 11: "Detective Kabir Sen had spent fourteen years on murders and disappearances.",
 12: "He had never investigated a woman with seven identities.",
 13: "And according to every official record…",
 16: "Three entries came from a Bengaluru hotel, two from a Kolkata guesthouse, two from a small hotel in Prague.",
 17: None,
 27: None,
 28: "Some names belonged to real people. Others had no traceable identity.",
 30: "Every time one of these women checked into a hotel, someone connected to a financial fraud investigation vanished within forty-eight hours.",
 42: "The guesthouse was now a storage building. Its owner, Joseph D'Costa, refused to speak at first.",
 49: "She always asked for a room facing the street. She never ordered food, never made calls from the lobby.",
 52: None,
 53: "On her final visit, she left an envelope behind the mirror.",
 54: "Joseph had kept it ever since.",
 57: None,
 60: None,
 64: "Back in Bengaluru, a forensic analyst examined the photograph.",
 65: None,
 68: "But one person had written every entry.",
 69: "Someone had made seven women look like one.",
 71: None,
 72: "The three missing staff had all worked for Meridian Global, a company accused of moving money through shell companies abroad.",
 73: None,
 76: "A junior records officer, Leena Varma, had reported irregularities months before the collapse.",
 81: None,
 82: "Kabir searched for her. No passport record, no bank activity, no confirmed sighting in eleven years.",
 89: "Beneath the seventh entry was a faint indentation, left by writing on a page that had since been removed.",
 95: None,
 96: "The package had come from an abandoned storage unit, rented under the name of a man who had died six years earlier.",
 97: None,
 103: "Malik had led the original Meridian investigation eleven years earlier, and retired soon after it collapsed.",
 104: None,
 105: "That evening, Malik did not deny knowing Leena.",
 119: "Malik gave him an address on the edge of Bengaluru.",
 120: None,
 126: "She was older than the photograph, her hair shorter, her face worn by years of watching every passing car.",
 135: "It showed Dev Malik beside Vikram Sethi, Meridian's missing director.",
 141: "Leena had created the register to keep the seven witnesses' new identities safe. Malik had stolen a copy.",
 142: "Now he had sent it to Kabir, knowing Leena was about to expose him.",
 148: "It held the Meridian records, payment trails and recordings linking Malik to the cover-up.",
 157: "By morning, Malik was in custody, the Meridian case was reopened, and Leena Varma gave a statement under her real name.",
 159: "They had followed seven identities across three cities.",
}
v2 = copy.deepcopy(s)
v2['slug'] = 'the_eighth_name_v2'
i = 0
before = after = 0
for sc in v2['scenes']:
    for sh in sc['shots']:
        keep = []
        for ln in sh['lines']:
            before += len(ln['text'].split())
            if i in E:
                if E[i] is None:
                    i += 1; continue
                ln['text'] = E[i]; ln.pop('say', None)
            after += len(ln['text'].split())
            keep.append(ln); i += 1
        sh['lines'] = keep
    sc['shots'] = [sh for sh in sc['shots'] if sh['lines']]
json.dump(v2, open('stories/the_eighth_name_v2.json', 'w'), indent=1, ensure_ascii=False)
print('words', before, '->', after, 'cut', before - after)
