# Kursk K-141 picture/sound timeline. DUR is the measured voice.wav
# duration; every beat is anchored to words.json / sentences.json.
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 61.261 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 3.788, 2: 8.04, 3: 12.675, 4: 16.9, 5: 18.118, 6: 21.414, 7: 25.611, 8: 27.786, 9: 30.781, 10: 34.596, 11: 38.52, 12: 42.581, 13: 46.861, 14: 48.68, 15: 51.019, 16: 54.315, 17: 57.556}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: Barents exercise
SETTING_END = SENT[3]                    # practice torpedo sentence
HOOP = SENT[2]
SLIP = SENT[2]                           # Oscar-two giant
BURST = 25.611                           # Luckily, rescue bells and ships came
BURST_SENT = 27.786                      # Unluckily, rough seas
BLAST = SENT[9]                          # four days of docking tries
WALL = 48.403                            # died (plainly stated, dead stop)
GALLONS = 15.022                         # peroxide leaked
WAVE = SENT[10]                          # British and Norwegian divers
TEA = 0.981                              # tapped
WAKE = SENT[15]                          # raised and brought home
SNAP = 48.403                            # died: soft thud, then quiet
DIED2 = SENT[17]
LUCKILY = SENT[7]
UNLUCKY = SENT[8]
VAT = SENT[11]                           # fizzy-bottle analogy
HOOPS = SENT[11]
STRAIN = 39.992                          # fizzy: cap pops
BALLOON = 43.534                         # note listed the names
POP = 50.590                             # respect
AFTER = SENT[15]                         # raised / memorial consequence
CENTURY = SENT[17]
THEATRE = SENT[17]                       # listen sooner callback
STILL = SENT[17]
END = DUR

# music dropout: dead stop on the first explosion, silent through the
# second blast and the sinking, returning as the 23 wait aft. Respectful.
QUAKE = 17.212                           # "exploded."
DROPOUT_START = QUAKE
RETURN = SENT[6]                         # rear compartment, waiting
CRASH = SNAP
BOWL_ANALOGY = SENT[11]
LAKE = SENT[17]

SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
