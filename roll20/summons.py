#!/usr/bin/env python3
"""Roll20 summon deck: character abilities built from site/data/summons.js.

  summons.py               show every macro (offline)
  summons.py diff          compare with the abilities in Roll20
  summons.py push --apply  create or update them, then read them back

Writes only `Summon` (a token action: the menu) and `sm-*` abilities. Never deletes.
"""
import json
import os
import re
import sys

import sync

DATA = os.path.join(sync.HERE, "..", "site", "data", "summons.js")
ROMAN = ["", "I", "II", "III", "IV"]
WHISPER = '/w "@{character_name}" &{template:default} '
LOAD = "if (!ch.abilities.length) { ch.abilities.fetch(ch.abilities); await new Promise(r => setTimeout(r, 4000)); }"


def deck():
    with open(DATA, encoding="utf-8") as f:
        return json.loads(re.search(r"window\.SUMMONS = (.*);", f.read(), re.S).group(1))


def number(creature_level, spell_level):
    return {0: "1", 1: "1d3"}.get(spell_level - creature_level, "1d4+1")


def button(label, name):
    return f"[{label}](~@{{character_id}}|{name})"


def macros():
    cards = deck()
    # Summoner's Charm adds half the wizard level; Extend Spell does not double that part.
    cl, charm = "@{caster1_level}", "floor(@{class1_level}/2)"
    rows = [("Lasts", f"[[{cl}+{charm}]] rounds, Summoner's Charm included"),
            ("Master of Pentacles", f"[[{cl}+2+{charm}]] rounds (1/day)"),
            ("Extend rod", f"[[2*{cl}+{charm}]] rounds (Monster I-III, 3/day)"),
            ("Both", f"[[2*({cl}+2)+{charm}]] rounds (Monster I-III)")]
    out = {}
    for lvl in sorted({c["level"] for c in cards}):
        rows.append((f"Monster {ROMAN[lvl]}", " ".join(
            button(c["name"] + ("*" if c.get("alt") else ""), f"sm-{c['id']}") for c in cards if c["level"] == lvl)))
    rows.append(("*", "ask the GM first"))
    out["Summon"] = WHISPER + template("Summon deck", rows)
    for c in cards:
        name, cel = f"sm-{c['id']}", c.get("celestial")
        counts = ", ".join(f"{ROMAN[s]}: {n if n == '1' else f'[[{n}]]'}"
                           for s in range(c["level"], 5) for n in [number(c["level"], s)])
        special = list(c["special"])
        if cel:
            special.append(celestial_text(cel))
        rows = [("How many", counts), ("HP", str(c["hp"])), ("AC", c["ac"]), ("Saves", c["saves"]),
                ("Speed", c["speed"]), ("Senses", c["senses"]), ("CMB / CMD", f"{c['cmb']} / {c['cmd']}")]
        rows += [("Special", " ".join(special))] if special else []
        rows.append(("Roll", button("Attack", name + "-atk") + " " + button("Back to deck", "Summon")))
        out[name] = WHISPER + template(c["name"], rows)
        bonus = "?{Other attack bonus|0}"
        smite = f"+?{{Smite evil?|No,0|Yes,{cel['hd']}}}" if cel else ""
        rows = []
        for a in c["attacks"]:
            for i in range(a.get("count", 1)):
                label = a["name"] + (f" {i + 1}" if a.get("count", 1) > 1 else "")
                note = f" ({a['note']})" if a.get("note") else ""
                rows.append((label, f"[[1d20+{a['atk']}+{bonus}]] to hit, [[{a['dmg']}{smite}]] damage{note}"))
        out[name + "-atk"] = "&{template:default} " + template(c["name"] + " attacks", rows)
    return out


def celestial_text(cel):
    tough = cel["hd"] >= 5
    return (f"Celestial: SR {cel['sr']}, resist acid, cold and electricity {10 if tough else 5}"
            + (", DR 5/evil" if tough else "") + f". Smite evil once, swift action: +{cel['hd']} damage against one evil foe.")


def template(name, rows):
    return f"{{{{name={name}}}}} " + " ".join(f"{{{{{k}={v}}}}}" for k, v in rows)


def live():
    return sync.run_in_game(LOAD + " return JSON.stringify(Object.fromEntries(ch.abilities.models.map("
                            "a => [a.get('name'), {action: a.get('action'), token: !!a.get('istokenaction')}])));")


def changes(want, have):
    return {n: a for n, a in want.items() if have.get(n) != {"action": a, "token": n == "Summon"}}


def main(args):
    want = macros()
    if not args:
        print("\n\n".join(f"## {n}\n{a}" for n, a in want.items()))
        return
    if args not in (["diff"], ["push", "--apply"]):
        sys.exit(__doc__)
    have = live()
    todo = changes(want, have)
    for n in todo:
        print("change" if n in have else "new   ", n)
    print(f"{len(todo)} of {len(want)} to write; {len(have)} abilities in Roll20 now")
    if args == ["diff"] or not todo:
        return
    sync.run_in_game(LOAD + f" const todo = {json.dumps(todo)}; for (const [name, action] of Object.entries(todo)) {{"
                     " const v = {name, action, istokenaction: name === 'Summon'};"
                     " const a = ch.abilities.models.find(m => m.get('name') === name);"
                     " a ? a.save(v) : ch.abilities.create(v); }"
                     " await new Promise(r => setTimeout(r, 4000)); return JSON.stringify({});")
    left = changes(want, live())
    if left:
        sys.exit(f"not saved: {', '.join(left)}")
    print("Saved. Reload the Roll20 page and run `summons.py diff` to confirm.")


if __name__ == "__main__":
    main(sys.argv[1:])
