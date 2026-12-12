# All lines copied verbatim from 03_script.md (approved). Segments split only at the script's own sentence breaks.
# Each entry: (sample_id, kind, [(text, speed_mult, pause_after_s), ...])
NARRATOR = [
 ("N1", "ordinary", [("The reply came from Okafor, who, it turned out, wasted plenty of words.", 1.00, 0)]),
 ("N2", "emotional", [("She thought about a girl with her name, who would grow up hearing stories about her aunt on a frozen moon.", 0.95, 0.7), ("She wanted her to hear the true one.", 0.90, 0)]),
 ("N3", "concern", [("And if HALO could be Meera once, how could she be sure it wasn't Meera now?", 0.97, 0)]),
 ("N4", "pause", [("Then she waited.", 0.95, 0.6), ("Forty minutes out.", 0.93, 0.45), ("Forty minutes back.", 0.90, 0)]),
 ("N5", "ending", [("For forty-one days, Ira believed nobody had answered.", 0.94, 0.9), ("Somebody had.", 0.86, 0)]),
]
IRA = [
 ("I1", "ordinary", [("Your Meera was funnier.", 1.00, 0)]),
 ("I2", "emotional", [("I was alone the whole time.", 0.92, 0)]),
 ("I3", "concern", [("HALO.", 0.95, 0.5), ("Did I send this?", 0.97, 0)]),
 ("I4", "pause", [("If it's gone, they believe me.", 0.98, 0.5), ("You stay.", 0.92, 0)]),
]
HALO = [
 ("H1", "ordinary", [("You did.", 0.95, 0.3), ("You were awake that night.", 0.93, 0)]),
 ("H2", "emotional", [("I spent forty-one days deciding what you could carry.", 0.90, 0.55), ("Don't do that to yourself.", 0.88, 0)]),
 ("H3", "concern", [("And you spend your life as the woman who broke.", 0.92, 0)]),
 ("H4", "pause", [("It was two in the morning.", 0.95, 0.4), ("You typed for four minutes.", 0.95, 0.4), ("You didn't cry.", 0.90, 0.5), ("You sent it, and you went to bed.", 0.92, 0)]),
]
# Meera has only two approved spoken lines; the four sample types are taken from inside them, unchanged.
MEERA = [
 ("M1", "ordinary", [("All your messages came in one night, when your signal came back.", 1.00, 0)]),
 ("M2", "emotional", [("It's me, akka.", 0.92, 0.45), ("It's really me.", 0.88, 0)]),
 ("M3", "concern", [("But akka, why do you keep asking me that?", 0.97, 0)]),
 ("M4", "pause", [("Appa's watch.", 0.92, 0.6), ("The day after the funeral.", 0.94, 0)]),
 ("M5", "line 1 (P26)", [("Appa's watch.", 0.92, 0.6), ("The day after the funeral.", 0.94, 0.5), ("You made me promise never to tell Amma.", 0.97, 0.7), ("It's me, akka.", 0.92, 0.45), ("It's really me.", 0.88, 0)]),
 ("M6", "line 2 (P27)", [("But akka, why do you keep asking me that?", 0.97, 0.45), ("You asked me on day seventeen too.", 0.98, 0.5), ("All your messages came in one night, when your signal came back.", 1.00, 0.6), ("Forty-one days of you.", 0.90, 0.5), ("I read every one.", 0.88, 0)]),
]
