# Kursk Submarine - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed lean (`render_cache.py` + `lean_mix.py` + ffmpeg limiter) to avoid OOM on a busy VM.
Voice = `voice/voice.wav` (avocado_v2:vdc_3756, speed 135), gain only. Music +3 dB standard section targets (ducked -3 dB under speech), SFX -6 dB under naive level, ambience beds unreduced.

## Master
- mix.wav: **-14.0 LUFS** integrated, true peak **-1.3 dBFS** (ffmpeg loudnorm/ebur128 verified; ceiling spec -1.2 dBTP), 48 kHz stereo 24-bit, exactly 61.261 s.
- Premaster -20.46 LUFS / TP -2.14; master gain +7.3 dB into ffmpeg alimiter (limit 0.85, level=false).
- Voice stem reference -20.42 LUFS before master gain.

## Music cues
| time s | cue |
|---|---|
| 0.00 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 2.6-3.55 under 'hoping the world could hear.' |
| 3.85 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 7.85 | full band: theme A3-A4 (cymbal) under Oscar-two giant, 118 aboard |
| 12.75 | action march: practice torpedo, peroxide leaking |
| 16.30 | snare roll crescendo into the dead stop on the first explosion |
| 17.21 | DEAD STOP on the first explosion - silent through second blast and sinking |
| 21.70 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes as the 23 wait and rescue is tried |
| 38.70 | analogy: music-box theme A1 over the shaken fizzy-bottle analogy |
| 42.75 | the note: soft march returns, 6 whistlers, theme A1-A4 |
| 48.40 | DEAD STOP on died - held breath, plainly remembered |
| 51.05 | raised and brought home: warm pad returns, flowers and candles |
| 57.65 | callback: listen sooner, sailing home golden, relaxed swung version, vibes, walking pizzicato bass, brushes |
| 60.90 | final Bb chord on come home, rings out to the end |

## SFX cues
| time s | frame | cue | what | kind | naive LU | applied LU | measured rel voice |
|---|---|---|---|---|---|---|---|
| 0.00 | 0 | amb_farm | Barents sea air: breeze, gulls, water (hook-setting) | bed | -29 | -29.0 | -29.0 |
| 17.21 | 516 | amb_blast | underwater rumble bed (two blasts and sinking, distant, respectful) | bed | -18 | -18.0 | -18.0 |
| 21.41 | 642 | amb_farm2 | warm sea air returns (waiting-rescue-analogy-memorial-callback) | bed | -30 | -30.0 | -30.0 |
| 0.98 | 29 | bell_knock | tapping on the hull from inside (hook) | event | -8 | -14.0 | -14.0 |
| 3.79 | 114 | family_murmur | fleet murmur + gulls, Barents exercise | event | -10 | -16.0 | -16.1 |
| 8.04 | 241 | warning_clank | Oscar-two giant: hatch clank + rigging rattle | event | -7 | -13.0 | -13.0 |
| 25.61 | 768 | release_clank | rescue bells arrive: chain tap + brass clink | event | -10 | -16.0 | -16.0 |
| 30.78 | 923 | exploded_hit | docking tries: splash + cable clink in rough seas | event | -6 | -12.0 | -12.0 |
| 48.40 | 1452 | house_wreck | died, plainly: soft thud, then quiet (gentle) | event | -5 | -11.0 | -11.0 |
| 15.02 | 451 | doors_smash | peroxide leak fizzing at the weld (no voices) | event | -5 | -11.0 | -11.0 |
| 34.60 | 1038 | fall_whistle | divers descend: underwater whoosh + splash | event | -6 | -12.0 | -12.0 |
| 0.98 | 29 | cat_bell | tapping, gentle and far | event | -16 | -22.0 | -22.0 |
| 51.02 | 1531 | chickens_gone | quiet murmur as Kursk is raised home | event | -13 | -19.0 | -19.3 |
| 48.40 | 1452 | impact_boom | the loss stated: soft thud, then quiet | event | -12 | -18.0 | -18.0 |
| 38.52 | 1156 | squeeze_creak | fizzy bottle shaken: seal creak | event | -9 | -15.0 | -15.0 |
| 39.99 | 1200 | hands_strain | cap pops: soft whoosh + fizz | event | -10 | -16.0 | -16.0 |
| 43.53 | 1306 | empty_swell | gentle swell as the note lists the names | event | -10 | -16.0 | -16.0 |
| 50.59 | 1518 | empty_pop | respect: soft chime of remembrance | event | -5 | -11.0 | -11.0 |
| 51.02 | 1531 | survived_clank | raising cables: quiet brass clanks | event | -11 | -17.0 | -17.0 |
| 57.56 | 1727 | crater_steps | deck steps, sailing home golden | event | -16 | -22.0 | -22.0 |
| 58.36 | 1751 | theatre_step | quiet deck step 2/3, sailing home | event | -16 | -22.0 | -22.0 |
| 59.16 | 1775 | theatre_step | quiet deck step 3/3, sailing home | event | -16 | -22.0 | -22.0 |
| 60.36 | 1811 | final_chime | soft triangle chime on the final chord | event | -12 | -18.0 | -18.0 |
