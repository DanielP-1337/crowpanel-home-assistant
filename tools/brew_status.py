"""Convert virtual BrewControl 1.1.27 status messages to the panel's 29 display fields."""

import math
import re
from urllib.parse import unquote


def recipe_names(report):
    names = {}
    for line in unquote(report, encoding="latin1").splitlines()[1:]:
        match = re.match(r"(\d{1,2})X[^.;]*\.([^;]+)", line)
        if match:
            name = "".join(c for c in match[2] if c.isprintable()).strip()[:50]
            names[int(match[1])] = name
    return names


def decode_status(report, names, language="en"):
    """Read only display values. Never turn message contents into commands."""
    parts = report.split(";")
    if len(parts) < 4:
        raise ValueError("Missing status")
    data = [v.strip() for v in unquote(parts[3]).split("X")]
    if not 16 <= len(data) <= 40 or any(len(v) > 30 for v in data):
        raise ValueError("Invalid status length")

    def tr(en, de):
        return de if language == "de" else en

    def natural(index):
        if index < len(data) and re.fullmatch(r"[0-9]{1,9}", data[index]):
            return int(data[index])
        return None

    code = natural(3)
    clock, unit = data[1:3]
    target, actual = int(data[4]), float(data[5])
    layout, flags, editor = data[13:16]
    if (code is None or code > 99999 or not -60 <= actual <= 200 or unit not in ("C", "F")
            or not re.fullmatch(r"[Ppq][Hhi]", flags) or not re.fullmatch(r"[a-zA-Z0-9]{4}", layout)
            or not re.fullmatch(r"[a-zA-Z0-9]{0,6}", editor)):
        raise ValueError("Invalid status field")
    if not re.fullmatch(r"(?:[01]?[0-9]|2[0-3]):[0-5][0-9]", clock):
        clock = ""
    if target <= -1000 or code == 101:
        target = None
    else:
        target /= 10

    program = 2000 <= code < 4000
    timed = 2810 <= code < 2910 or code == 3010
    mode = "manual" if code in (4006, 4007) else "automatic" if program else "waiting"
    slot = natural(9) if program else None
    progress = natural(12) if program else None
    if progress is not None:
        progress = min(100, math.ceil(progress * 100 / 318))
    delay = natural(17) if (code, layout, editor) == (2120, "A00S", "000") else None
    rest = natural(10)
    rest = rest + 1 if rest is not None and rest < 5 else None

    phase = None
    step = tr(f"Screen {code}", f"Statuscode {code}")
    if code == 101:
        phase = step = tr("Main menu", "Hauptmenü")
    elif 2000 <= code <= 2020 or code == 6010:
        phase = step = tr("Select recipe", "Rezept auswählen")
    elif 2020 < code < 2810:
        phase = tr("Mash in", "Einmaischen")
        if code < 2200:
            step = tr("Water added?", "Wasser eingefüllt?")
        elif code < 2400:
            step = tr("Priming pump", "Pumpe wird entlüftet")
        elif code < 2500:
            step = tr("Heating", "Aufheizen")
        elif code < 2610:
            step = tr("Mash-in temperature reached", "Einmaischtemperatur erreicht")
        elif code < 2705:
            step = tr("Add malt", "Malz einfüllen!")
        else:
            step = tr("Malt added?", "Malz eingefüllt?")
    elif 2810 <= code < 2910:
        phase = tr(f"Rest {rest}", f"{rest}. Rast") if rest else tr("Rest", "Rast")
        step = tr("Pump break", "Pumpenpause") if flags[0] == "q" else phase
    elif 2910 <= code < 2930:
        phase = step = tr("Rest complete", "Rastende erreicht")
    elif 2930 <= code < 2960:
        phase = step = tr("Remove malt pipe", "Malzrohr entnehmen!")
    elif 2960 <= code < 3450:
        phase = tr("Boil", "Hopfen kochen")
        if code < 3010:
            step = tr("Start boil?", "Start Hopfenkochen?")
        elif code < 3070:
            step = tr("Heating to boil", "Aufheizen zum Kochen")
        elif code < 3080:
            step = phase
        else:
            step = tr("Add hops", "Hopfen zugeben")
    elif 3450 <= code <= 3700:
        phase = step = tr("Brew complete", "Brauvorgang beendet")
        if 3500 < code <= 3600:
            phase = step = "Whirlpool"
    elif mode == "manual":
        phase = tr("Manual mode", "Manueller Betrieb")
        step = tr("Set temperature", "Temperatur einstellen") if code == 4007 else phase
    elif code >= 8000:
        phase = step = tr("Settings", "Einstellungen")

    indicator = editor[1:2]
    interrupt = int(editor[0]) if editor[:1].isdigit() else 0
    alarm = None
    if indicator == "D":
        alarm, interrupt = "remove_lid", 1
        step = tr("Remove lid", "Bitte Deckel entfernen.")
    elif indicator in ("1", "2"):
        alarm = {2510: "mash_in_temperature_reached", 2610: "mash_in_temperature_reached",
                 2910: "rest_end_reached", 3450: "brew_finished"}.get(code, "alarm")
        if 3080 <= code < 3450:
            alarm = "hop_addition"
    if interrupt > 1:
        step = tr("Temperature error", "Temperaturfehler")
    elif interrupt and indicator != "D":
        step = tr("Program paused", "Automatik angehalten")

    # The input order is shared with panel.yaml and scripts.yaml.
    values = [
        actual, target, step, names.get(slot), natural(8), mode, "online", "off",
        "on" if flags[0] == "P" else "off", "on" if flags[1] == "H" else "off",
        progress, "on" if alarm else "off", clock, phase, code, flags[0], flags[1],
        natural(7) if timed else None, natural(6) if timed else None,
        delay, interrupt, rest, slot, "False", alarm, "°" + unit, "°" + unit, layout, editor,
    ]
    return [str(value) for value in values]
