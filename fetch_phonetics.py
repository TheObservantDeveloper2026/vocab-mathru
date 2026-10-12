# -*- coding: utf-8 -*-
"""Attach IPA phonetics to all EN cards using offline ipa-dict files.
Sources: ipa_en_UK.txt (preferred) / ipa_en_US.txt from open-dict-data/ipa-dict.
Fallback: letter-name IPA for pure upper-case acronyms.
Outputs: 'ipa' field embedded into data.json / phrases_data.json / network_data.json;
         per-word + per-expression cache in phonetics.json (used by build_network.py).
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent
CACHE_FILE = BASE / "phonetics.json"

LETTER_IPA = {
    'a': 'eɪ', 'b': 'biː', 'c': 'siː', 'd': 'diː', 'e': 'iː', 'f': 'ef',
    'g': 'dʒiː', 'h': 'eɪtʃ', 'i': 'aɪ', 'j': 'dʒeɪ', 'k': 'keɪ', 'l': 'el',
    'm': 'em', 'n': 'en', 'o': 'oʊ', 'p': 'piː', 'q': 'kjuː', 'r': 'ɑːr',
    's': 'es', 't': 'tiː', 'u': 'juː', 'v': 'viː', 'w': 'ˈdʌbəljuː',
    'x': 'eks', 'y': 'waɪ', 'z': 'ziː',
}


def load_dict(path):
    """word -> first IPA (dots stripped, slashes normalized)."""
    d = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "\t" not in line:
            continue
        w, ipas = line.split("\t", 1)
        first = ipas.split(",")[0].strip()
        if not first:
            continue
        if not first.startswith("/"):
            first = "/" + first
        if not first.endswith("/"):
            first = first + "/"
        d[w.lower()] = first.replace(".", "").replace("ɐ", "ə")
    return d


UK = load_dict(BASE / "ipa_en_UK.txt")
US = load_dict(BASE / "ipa_en_US.txt")
print(f"dict loaded: UK {len(UK)}, US {len(US)}")

# manual overrides for terms missing from ipa-dict (UK style)
MANUAL = {
    'decapsulation': '/diːkæpˈsjuːləʃən/',
    'connectionless': '/kəˈnekʃənləs/',
    'multiplexing': '/ˈmʌltɪpleksɪŋ/',
    'demultiplexing': '/diːˈmʌltɪpleksɪŋ/',
    'baseband': '/ˈbeɪsbænd/',
    'subnetting': '/ˈsʌbnɛtɪŋ/',
    'ipv4': '/ˌaɪ piː viː fɔː/',
    'ipv6': '/ˌaɪ piː viː sɪks/',
    'datagram': '/ˈdeɪtəɡræm/',
    'telnet': '/ˈtelnɛt/',
    'ipsec': '/ˌaɪ piː ˈsɛk/',
    'ransomware': '/ˈrænsəmwɛə/',
    'ddos': '/ˌdiː diː ˈɒs/',
    'qos': '/ˌkjuː əʊ ˈɛs/',
    'diffserv': '/ˈdɪfsɜːv/',
    'intserv': '/ˈɪntsɜːv/',
    'zigbee': '/ˈzɪɡbiː/',
    '2.4': '/tuː pɔɪnt fɔː/',
    '5': '/faɪv/',
    'ghz': '/ˈɡɪɡəhɜːts/',
    'iaas': '/aɪ æs/',
    'paas': '/pæs/',
    'virtualization': '/ˌvɜːtʃuəlaɪˈzeɪʃən/',
    'hypervisor': '/ˈhaɪpəvaɪzə/',
    'kubernetes': '/kuːbəˈnɛtiːz/',
    'iot': '/ˌaɪ əʊ ˈtiː/',
}

cache = json.loads(CACHE_FILE.read_text(encoding='utf-8')) if CACHE_FILE.exists() else {}

DIGIT_IPA = {'0': 'zɪərəʊ', '1': 'wʌn', '2': 'tuː', '3': 'θriː', '4': 'fɔː',
             '5': 'faɪv', '6': 'sɪks', '7': 'ˈsɛvən', '8': 'eɪt', '9': 'naɪn'}


def spell_out(tok):
    """Letter/digit reading for acronym-ish tokens (e.g. IPv4, QoS)."""
    parts = []
    for ch in tok:
        cl = ch.lower()
        if cl in LETTER_IPA:
            parts.append(LETTER_IPA[cl])
        elif cl in DIGIT_IPA:
            parts.append(DIGIT_IPA[cl])
        elif ch == '.':
            parts.append('pɔɪnt')
    return '/' + ' '.join(parts) + '/' if parts else None


def word_ipa(tok):
    if not re.fullmatch(r"[A-Za-z0-9.]+", tok):
        return None
    manual = MANUAL.get(tok.lower())
    if manual:
        return manual
    key = 'w:' + tok.lower()
    if key in cache:
        return cache[key]
    ipa = UK.get(tok.lower()) or US.get(tok.lower())
    if ipa is None and any(c.isupper() or c.isdigit() for c in tok):
        ipa = spell_out(tok)  # acronyms/mixed-case: letter reading; plain words stay empty
    cache[key] = ipa
    return ipa


def expr_ipa(en):
    parts = [word_ipa(t) for t in re.findall(r"[A-Za-z0-9.]+", en.replace('...', ' '))]
    return ' '.join(p for p in parts if p)


def main():
    words_data = json.loads((BASE / 'data.json').read_text(encoding='utf-8'))
    phrases_data = json.loads((BASE / 'phrases_data.json').read_text(encoding='utf-8'))
    net_path = BASE / 'network_data.json'
    net_data = json.loads(net_path.read_text(encoding='utf-8')) if net_path.exists() else []

    for d in words_data:
        d['ipa'] = expr_ipa(d['en'])
    for d in phrases_data:
        d['ipa'] = expr_ipa(d['en'])
    for d in net_data:
        d['ipa'] = expr_ipa(d['en'])
        cache['e:' + d['en']] = d['ipa']

    miss_words = [d['en'] for d in words_data if not d['ipa']]
    miss_phr = [d['en'] for d in phrases_data if not d['ipa']]
    miss_net = [d['en'] for d in net_data if not d['ipa']]

    (BASE / 'data.json').write_text(json.dumps(words_data, ensure_ascii=False, indent=1), encoding='utf-8')
    (BASE / 'phrases_data.json').write_text(json.dumps(phrases_data, ensure_ascii=False, indent=1), encoding='utf-8')
    net_path.write_text(json.dumps(net_data, ensure_ascii=False, indent=1), encoding='utf-8')
    save_expressions = {k: v for k, v in cache.items() if k.startswith('e:')}
    CACHE_FILE.write_text(json.dumps({**cache, **save_expressions}, ensure_ascii=False, indent=0), encoding='utf-8')

    print(f"words: {len(words_data) - len(miss_words)}/{len(words_data)} got ipa")
    print(f"phrases: {len(phrases_data) - len(miss_phr)}/{len(phrases_data)} got ipa")
    print(f"network: {len(net_data) - len(miss_net)}/{len(net_data)} got ipa")
    if miss_words:
        print("words w/o ipa:", miss_words[:60])
    if miss_phr:
        print("phrases w/o ipa:", miss_phr[:30])
    if miss_net:
        print("network w/o ipa:", miss_net[:60])
    print("DONE")


if __name__ == '__main__':
    main()
