#!/usr/bin/env python3
"""Roll20 buttons: the summon deck (site/data/summons.js), the spells (the sheet copy), Defend and the sheet's own rolls.

  buttons.py               show every macro (offline)
  buttons.py diff          compare with the abilities in Roll20
  buttons.py push --apply  create or update them, then read them back

Writes only the token actions in TOKEN and the `sm-*` and `sp-*` abilities. Never deletes.
Prepared counts are read live. After adding a spell in Roll20: `sync.py pull`, then `buttons.py push --apply`.
"""
import json
import os
import re
import sys

import sync

DATA = os.path.join(sync.HERE, "..", "site", "data", "summons.js")
# Token button -> the sheet's own roll. Roll20 wants the name without the `roll_` prefix of the sheet's HTML.
SHEET_ROLLS = {"Init": "initiative", "Conc": "caster1_concentration_roll", "Fort": "fortitude", "Ref": "reflex",
               "Perc": "perception", "Shift": "repeating_abilities_-NFrI4LlyYpF8Xc-UJ8Z_ability"}
# Names ignore case, so `%{selected|will}` would call the Will button itself. This is the sheet's own roll text.
WILL = ("@{whispertype} &{template:pc} {{name=Will}} {{type=save}} {{showchar=@{rollshowchar}}} "
        "{{charname=@{character_name}}} {{roll=[[1d20+@{will}[MOD]+(@{saves_condition})[CONDITION]+@{rollmod_save}[QUERY]]]}} "
        "{{shownotes=@{rollnotes_save}}} {{notes=@{will_notes}}} {{conditionsflag=[[@{saves_condition}]]}} "
        "{{conditions=@{conditions_display}}}")
TOKEN = ("Summon", "Spells", "Defend", "Will", *SHEET_ROLLS)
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


def spells():
    """`Spells` opens one menu per level. Each lists every spell in the book with its live prepared count."""
    out, levels = {}, []
    for lvl in range(10):
        known = sync.load_yaml()["lists"].get(f"spell-{lvl}", [])
        if not known:
            continue
        title = f"Level {lvl}" if lvl else "Cantrips"
        levels.append(button(title, f"sp-{lvl}"))
        out[f"sp-{lvl}"] = WHISPER + template(title, [
            ("Prepared", " ".join(
                button(re.sub(r" I[iv]+$", lambda m: m.group().upper(), r["spellname"])
                       + f" (@{{repeating_spell-{lvl}_{r['_id']}_spellprepared}})",
                       f"repeating_spell-{lvl}_{r['_id']}_spell")
                for r in sorted(known, key=lambda r: r["spellname"]))),
            ("Menu", button("Back to levels", "Spells"))])
    out["Spells"] = WHISPER + template("Spells", [("Level", " ".join(levels))])
    return out


def defend():
    """Casting defensively with the Ruthol DC (see caster1_concentration_notes in the sheet copy)."""
    dc = ("[[15+2*?{Spell level|1|2|3|4|0}+{?{Highest attack bonus (BAB) among enemies next to you|10}-10,0}kh1"
          "+2*(?{How many enemies threaten you?|1}-1)]]")
    return "@{whispertype} &{template:default} " + template("Cast defensively", [
        ("Concentration", "[[1d20+@{caster1_concentration}+4[Combat Casting]]]"), ("Needs", dc),
        ("If it fails", "the spell is lost")])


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
    out.update({n: f"%{{selected|{target}}}" for n, target in SHEET_ROLLS.items()})
    out.update(spells(), Defend=defend(), Will=WILL)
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
    return {n: a for n, a in want.items() if have.get(n) != {"action": a, "token": n in TOKEN}}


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
                     f" const v = {{name, action, istokenaction: {json.dumps(TOKEN)}.includes(name)}};"
                     " const a = ch.abilities.models.find(m => m.get('name') === name);"
                     " a ? a.save(v) : ch.abilities.create(v); }"
                     " await new Promise(r => setTimeout(r, 4000)); return JSON.stringify({});")
    left = changes(want, live())
    if left:
        sys.exit(f"not saved: {', '.join(left)}")
    print("Saved. Reload the Roll20 page and run `buttons.py diff` to confirm.")


if __name__ == "__main__":
    main(sys.argv[1:])
