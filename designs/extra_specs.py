"""ORANGE PHONE EDIT: 41 new pixel art shirts for Dime Design volume 3. Same kit as the game shirts.
Each: key, title, gag line, layout, sprite brief, extras. The sprite lives in designs/game_sprites/extra<N>.py."""

G = [
 ("works-on-my-machine", "IT WORKS ON MY MACHINE", "SO WE SHIP THE MACHINE", "poster", "a laptop sitting inside an open cardboard shipping box with packing tape", {"title_lines": ["IT WORKS ON", "MY MACHINE"]}),
 ("turn-it-off", "HAVE YOU TRIED TURNING IT OFF", "AND NEVER BACK ON", "sign", "a big round power button symbol with a little sparkle", {}),
 ("nap-not-found", "404 NAP NOT FOUND", "PLEASE TRY AGAIN TOMORROW", "screen", "a pillow with a broken chain link and tiny zzz letters", {"hud": ["ERROR 404", "SLEEP 0%"]}),
 ("field-tech", "FIELD TECH", "I FIX WHAT YOU PLUGGED IN WRONG", "badge", "a crossed wrench and screwdriver over a power plug", {}),
 ("zip-tie-enthusiast", "ZIP TIE ENTHUSIAST", "HOLDING IT ALL TOGETHER", "badge", "a bundle of colored cables cinched tight by one zip tie with its tail sticking out", {}),
 ("desert-rat", "DESERT RAT", "SHADE IS A LUXURY", "sign", "a little rat in sunglasses holding a canteen next to a cactus", {}),
 ("cactus-hugger", "CACTUS HUGGER", "IT WAS WORTH IT", "poster", "a person hugging a tall cactus with bandages on their arms", {}),
 ("tumbleweed-racing", "TUMBLEWEED RACING LEAGUE", "NO DRIVERS. NO RULES.", "ticket", "a round tumbleweed with a racing number circle and speed lines", {"title_lines": ["TUMBLEWEED", "RACING", "LEAGUE"], "ticket_label": "RACE DAY", "ticket_info": ["HEAT 1", "WIND 40"]}),
 ("solar-powered", "SOLAR POWERED", "RUNS ON NAPS AND SUNSHINE", "badge", "a smiling sun with a battery icon charging", {}),
 ("off-grid", "OFF GRID", "NO SIGNAL. NO PROBLEM.", "sign", "a phone showing zero signal bars next to a tiny cabin with a solar panel", {}),
 ("taco-protocol", "TACO TUESDAY PROTOCOL", "SHELLS FIRST. QUESTIONS LATER.", "ticket", "a crunchy taco with lettuce, tomato and cheese", {"title_lines": ["TACO", "TUESDAY", "PROTOCOL"], "ticket_label": "ORDER 002", "ticket_info": ["SHELLS 3", "NAPKINS 9"]}),
 ("hot-sauce-sommelier", "HOT SAUCE SOMMELIER", "NOTES OF REGRET", "poster", "a hot sauce bottle with a flame on the label and a drip", {"title_lines": ["HOT SAUCE", "SOMMELIER"]}),
 ("breakfast-burrito", "BREAKFAST BURRITO", "A HUG YOU CAN EAT", "badge", "a fat wrapped burrito with egg and bacon peeking out of one end", {}),
 ("donut-disturb", "DONUT DISTURB", "SPRINKLES IN PROGRESS", "sign", "a frosted donut with sprinkles and a bite taken out", {}),
 ("professional-napper", "PROFESSIONAL NAPPER", "LEVEL 99", "screen", "a cozy bed with a sleeping lump under the blanket and zzz", {"hud": ["XP 9999", "NAPS 99"]}),
 ("loot-goblin", "CERTIFIED LOOT GOBLIN", "I PICK UP EVERYTHING", "cartridge", "a small original goblin with big ears hauling an overflowing sack of coins", {}),
 ("side-quest", "SIDE QUEST ENJOYER", "THE MAIN QUEST CAN WAIT", "cartridge", "an unrolled treasure map scroll with a big exclamation mark above it", {}),
 ("save-point", "SAVE POINT", "I NEED A MINUTE", "screen", "a glowing floppy disk with sparkles around it", {"hud": ["SAVING", "DO NOT TURN OFF"]}),
 ("press-start-coffee", "PRESS START TO CONTINUE", "COFFEE FIRST", "screen", "a game controller next to a steaming coffee cup", {"hud": ["PLAYER 1", "INSERT COFFEE"]}),
 ("one-more-level", "ONE MORE LEVEL", "SAID AT 3 AM", "poster", "a crescent moon over a stack of glowing level blocks", {}),
 ("touch-grass", "TOUCH GRASS", "ACHIEVEMENT UNLOCKED", "badge", "a pointing hand touching a tuft of grass with a little trophy star", {}),
 ("speed-runner", "SPEED RUNNER", "SKIPPED THE TUTORIAL", "poster", "a little runner sprinting with a stopwatch and speed lines", {}),
 ("rage-quit", "RAGE QUIT CHAMPION", "UNDEFEATED AT LEAVING", "badge", "a game controller flying through the air with anger marks and a broken cord", {}),
 ("lag-cardio", "LAG IS MY CARDIO", "STILL BUFFERING", "screen", "a loading spinner wheel with sweat drops flying off it", {"hud": ["PING 999", "FPS 3"]}),
 ("giggle-bytes", "GIGGLE BYTES", "STORAGE FULL OF JOKES", "cartridge", "a memory chip with pins and a laughing face, tears of joy", {}),
 ("large-hawaiian", "LARGE HAWAIIAN", "HOLD THE APOLOGIES. ADD ANCHOVIES.", "poster", "a round pizza with pineapple chunks, ham and little fish on top", {}),
 ("buffet-outing", "ANY OUTING IS FOR THE BUFFET", "PLATE NUMBER FOUR", "sign", "a tall stack of empty plates with a fork stuck on top", {}),
 ("untanglement", "UNTANGLEMENT", "UNSUBSCRIBE", "badge", "a messy knotted string on the left that straightens into a clean line on the right", {}),
 ("multimeter-magician", "MULTIMETER MAGICIAN", "MEASURE TWICE. ZAP ONCE.", "badge", "a handheld digital multimeter with two probe leads and a small spark", {}),
 ("solder-smoke", "SOLDER SMOKE", "SMELLS LIKE PROGRESS", "poster", "a soldering iron touching a circuit board with a curl of smoke rising", {}),
 ("pixel-perfect", "PIXEL PERFECT", "MOSTLY", "poster", "a ruler and a magnifying glass over one slightly crooked pixel square", {}),
 ("duct-tape-engineer", "DUCT TAPE ENGINEER", "PERMANENT TEMPORARY FIX", "sign", "a roll of duct tape with a torn strip hanging off", {}),
 ("my-house-has-tires", "RV LIFE", "MY HOUSE HAS TIRES", "poster", "a travel trailer with a window, a door and an awning, parked under a sun", {}),
 ("long-commute", "LONG COMMUTE CLUB", "PODCASTS FINISHED: ALL", "ticket", "a small car on a long straight desert road with headphones on the roof", {"ticket_label": "COMMUTER PASS", "ticket_info": ["MILES 120", "EACH WAY"]}),
 ("tractor-naps", "TRACTOR NAPS", "DIESEL AND DREAMS", "badge", "a little farm tractor with big back wheels and zzz rising from the seat", {}),
 ("dig-it", "DIG IT", "I REALLY DO", "sign", "an excavator arm and bucket scooping a load of dirt", {}),
 ("the-cloud", "THE CLOUD", "IS SOMEONE ELSE'S GARAGE", "poster", "a puffy cloud sitting on top of a small garage with a server rack inside", {}),
 ("rubber-duck-debugger", "RUBBER DUCK DEBUGGER", "IT LISTENS. IT JUDGES.", "badge", "a rubber duck wearing a tiny headset with a skeptical eyebrow", {}),
 ("semicolon-survivor", "SEMICOLON SURVIVOR", "IT WAS ONE CHARACTER", "screen", "a giant semicolon wearing a bandage", {"hud": ["LINE 1047", "ERRORS 0"]}),
 ("merge-conflict", "MERGE CONFLICT", "BOTH SIDES ARE WRONG", "sign", "two arrows crashing head on with a burst between them", {}),
 ("tabs-not-spaces", "TABS NOT SPACES", "ARGUE WITH ME POLITELY", "cartridge", "a big keyboard Tab key with an arrow on it next to a tiny space bar", {}),
]


def specs():
    out = []
    for key, title, tag, layout, brief, ex in G:
        d = {"id": "orange-" + key, "game": key, "title": title, "tagline": tag, "layout": layout, "sprite": key, "brief": brief}
        d.update(ex)
        out.append(d)
    return out
