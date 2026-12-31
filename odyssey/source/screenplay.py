"""The Long Way Home: screenplay.

Each scene is a list of lines: (cue, speaker, text, options).
  cue      name the drawing code uses to time pictures to the words
  options  pre / post: extra silence in seconds, say: text for the voice if it differs from the caption

Every business figure comes from the e-book (ebook/source/chapters) or the blog demos it is based on;
the chapter is noted next to each scene.
"""

SPEAKERS = {
    #  key       name on caption   voice      rate   pitch   effect
    "N":  (None,          "David",    -4,   -6, "narrator"),
    "GR": ("HOMER",       "Stefanos", -14,  -8, "hall"),
    "O":  ("ODYSSEUS",    "Mark",      0,    0, None),
    "A":  ("ATHENA",      "Zira",     -4,   -8, "goddess"),
    "P":  ("PENELOPE",    "Zira",      0,    8, None),
    "T":  ("TELEMACHUS",  "Mark",      6,   22, None),
    "C":  ("CYCLOPS",     "David",   -12,  -30, "giant"),
    "E":  ("AEOLUS",      "David",    -6,   10, "hall"),
    "S":  ("THE SIRENS",  "Zira",     -8,   14, "sirens"),
    "R":  ("TIRESIAS",    "Mark",    -16,  -28, "hall"),
    "G1": ("A SHADE",     "Zira",    -14,  -14, "ghost"),
    "G2": ("A SHADE",     "David",   -14,    0, "ghost"),
    "L1": ("LOTUS EATER", "Mark",    -10,   12, None),
    "L2": ("LOTUS EATER", "Zira",    -10,   -4, None),
    "L3": ("LOTUS EATER", "David",   -10,    8, None),
    "M1": ("CREW",        "Mark",      4,  -14, None),
    "M2": ("CREW",        "David",     6,   20, None),
    "U":  ("A SUITOR",    "David",     2,   12, None),
}

# Names the voices get wrong, as IPA
IPA = {
    "Odysseus": "oʊˈdɪsiəs", "Telemachus": "təˈlɛməkəs", "Charybdis": "kəˈrɪbdɪs",
    "Tiresias": "taɪˈrisiəs", "Argos": "ˈɑrgɑs", "Circe": "ˈsɜrsi", "Aeolus": "ˈiələs",
}

SCENES = [
    # ------------------------------------------------------------------------------------------ chapter: preface, 23
    dict(id="prologue", card=None, mood="muse", lines=[
        ("greek", "GR", "Ἄνδρα μοι ἔννεπε, Μοῦσα, πολύτροπον…", dict(say="Άνδρα μοι έννεπε, Μούσα, πολύτροπον.", pre=2.6, post=.9)),
        ("muse", "N", "Tell me, Muse, about a man of many turns.", dict(post=.7)),
        ("notking", "N", "Not a king this time. The owner of a small company.", {}),
        ("assets", "N", "One warehouse, seven vans, and a café by the harbor.", dict(post=.5)),
        ("name", "N", "His name was Odysseus. His mother had expected a great deal.", dict(post=.7)),
        ("war", "N", "For ten years he fought to build that company. And he won.", dict(post=.5)),
        ("home", "N", "What he could not do was get home.", dict(post=1.0)),
        ("table", "N", "Every evening, across the bay, his wife Penelope set a place for him at dinner.", {}),
        ("dog", "N", "Every evening, the dog watched the door.", dict(post=.6)),
        ("start", "O", "Start without me. I just need to check one more thing.", dict(post=.7)),
        ("onemore", "N", "It was always one more thing.", dict(post=.9)),
        ("title", None, "", dict(hold=6.0)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 1, 14
    dict(id="lotus", card=("I", "The Lotus Eaters"), mood="lotus", lines=[
        ("island", "N", "The first island was warm and pleasant, and nobody there had asked a question in years.", {}),
        ("flower", "N", "They ate a sweet flower called the lotus. One bite, and you forgot to ask why.", dict(post=.4)),
        ("cost", "L2", "Cost plus forty percent.", dict(post=.2)),
        ("off", "L3", "Twenty percent off always works.", dict(post=.2)),
        ("first", "L2", "First come, first served. It's the fairest.", dict(post=.6)),
        ("howmany", "O", "How many people do we put in the café on a Saturday?", {}),
        ("three", "L1", "Three.", dict(post=.5)),
        ("whythree", "O", "Why three?", dict(post=.5)),
        ("always", "L1", "It's always been three.", dict(post=.8)),
        ("nod", "N", "Odysseus nodded. It sounded like wisdom.", {}),
        ("habit", "N", "It was a habit: a decision that is repeated every week without ever being made again.", dict(post=.6)),
        ("queue", "N", "At half past twelve that Saturday, people looked at the queue outside the café, and walked away.", {}),
        ("silent", "N", "Nobody noticed. No accounting system has a line for the customer who didn't buy.", dict(post=.6)),
        ("took", "N", "Odysseus took a flower for the road.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapter 11
    dict(id="winds", card=("II", "The Bag of Winds"), mood="sail", lines=[
        ("slow", "N", "Sales were slow that autumn. So he went to see Aeolus, the keeper of the winds.", {}),
        ("bag", "E", "In this bag is every wind there is. Twenty percent off, everything, everywhere. Open it with care.", dict(post=.6)),
        ("nine", "N", "For nine days they sailed. On the tenth, Odysseus could see Ithaca. He could see the smoke from his own chimney.", dict(post=.4)),
        ("asleep", "N", "And he fell asleep.", dict(post=.7)),
        ("friday", "M2", "It's Black Friday. Discount everything!", dict(post=1.6)),
        ("conv", "M1", "Conversion is up twenty-six percent!", dict(post=.3)),
        ("true", "N", "And that was true. Out of every thousand people they wrote to, forty bought something, instead of thirty-two.", {}),
        ("less", "N", "But each of them spent nearly nine euros less.", dict(post=.3)),
        ("still", "N", "And on a product with a margin of twenty-four percent, twenty percent off needs six times the sales, just to stand still.", {}),
        ("double", "N", "The best they could hope for was double.", dict(post=.7)),
        ("blown", "N", "The wind blew them all the way back to where they had started. Then it blew them a little further.", dict(post=.9)),
        ("money", "O", "Everyone was so busy. So where is the money?", dict(post=1.3)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 5, 7, 14
    dict(id="athena", card=("III", "The Goddess on the Beach"), mood="athena", lines=[
        ("beach", "N", "He woke on an empty beach, with a broken ship, and a phone at four percent.", {}),
        ("someone", "N", "Somebody was standing over him.", dict(post=.7)),
        ("terrible", "A", "You look terrible.", dict(post=.3)),
        ("consult", "O", "Are you a consultant?", dict(post=.4)),
        ("goddess", "A", "I am Athena, goddess of wisdom. But people do confuse the two.", dict(post=.4)),
        ("tellme", "O", "Then tell me what to do.", dict(post=.3)),
        ("steer", "A", "No. I will show you the water. You will steer.", dict(post=.6)),
        ("compass", "A", "This compass has five points. Follow them in order.", dict(post=.3)),
        ("p1", "A", "One. Choose a goal, and the decision behind it. Never start with the data.", {}),
        ("p2", "A", "Two. Look at the data, honestly.", {}),
        ("p3", "A", "Three. Change something.", {}),
        ("p4", "A", "Four. Check that it worked.", {}),
        ("p5", "A", "Five. Only then, make it run by itself. And go around again.", dict(post=.4)),
        ("thatsall", "O", "That's all?", dict(post=.3)),
        ("skip", "A", "Everyone skips number four.", dict(post=.7)),
        ("began", "A", "Now. What was the last sentence you heard that began with: it's always been?", dict(post=1.0)),
        ("receipts", "N", "So they took six months of receipts from the café till.", {}),
        ("threeam", "O", "This says we had customers at three in the morning.", dict(post=.3)),
        ("process", "A", "Then a clock is wrong, or somebody is closing up late. Bad data is a process asking for help. Go and ask.", dict(post=.4)),
        ("rest", "N", "They set the broken rows aside, and the rest told a story.", {}),
        ("grid", "N", "On Saturdays, three people were too many at nine, and too few at noon. At lunchtime the average wait was nearly thirteen minutes.", {}),
        ("places", "N", "The café had the right number of hours. They were in the wrong places.", dict(post=.4)),
        ("move", "N", "So they moved the quiet hours to the middle of the day, and the queue almost disappeared.", {}),
        ("check", "N", "Six weeks later, they checked. It had held.", dict(post=.5)),
        ("ninety", "N", "Over the whole week, the old roster had been costing about ninety-five thousand euros a year.", dict(post=.4)),
        ("nobodyd", "O", "But nobody ever decided to spend that.", dict(post=.4)),
        ("thatis", "A", "No. That is what a habit is.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 6, 10
    dict(id="cyclops", card=("IV", "The Cyclops"), mood="cave", lines=[
        ("oneeye", "N", "With a mended ship they came to the cave of the Cyclops, a giant with a single eye.", {}),
        ("onenumber", "N", "He could see only one number. And he loved it.", dict(post=.4)),
        ("revenue", "C", "Revenue!", dict(post=.8)),
        ("herd", "N", "In the cave stood the four biggest sellers of the company. The giant stroked them, like sheep.", {}),
        ("buymore", "C", "Beautiful. Buy more.", dict(post=.5)),
        ("other", "A", "Use your other eye.", dict(post=.5)),
        ("twice", "N", "So Odysseus did what the Cyclops could not. He looked twice. Once at the sale, and once at everything that came after it.", {}),
        ("tent", "N", "The tent sold beautifully. But one in eight came back, and each one took five minutes to handle.", {}),
        ("sixty", "N", "After its share of the costs, it ended the year almost sixty-one thousand euros down.", {}),
        ("threefour", "N", "Of the four best sellers, three lost money.", dict(post=.7)),
        ("whowatch", "C", "Who looks after these products?", dict(post=.6)),
        ("nobody", "O", "Nobody.", dict(post=1.0)),
        ("trouble", "N", "It was the truth, and it was the whole trouble. A decision that belongs to nobody never gets better.", {}),
        ("names", "N", "So he wrote a name next to every product. They dropped the tent. They repaired the one that nearly broke even.", {}),
        ("slipped", "N", "And they slipped out past the giant, who was still admiring the revenue.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 18, 19, 20
    dict(id="circe", card=("V", "Circe's Spreadsheet"), mood="circe", lines=[
        ("host", "N", "Circe was a wonderful host. Whenever Odysseus wanted a report, she raised her cup, and it appeared.", {}),
        ("never", "N", "He never asked how.", dict(post=.6)),
        ("behind", "N", "Then he looked behind the house. In the old story, she turns his crew into pigs.", dict(post=.3)),
        ("cables", "N", "This was worse. She had turned them into cables.", dict(post=.5)),
        ("copy", "M1", "Copy from the sales system. Paste into the spreadsheet.", dict(post=.15)),
        ("fix", "M2", "Fix the dates. Match the names.", dict(post=.15)),
        ("eleni", "M1", "Don't touch that sheet. Only Eleni knows how it works.", dict(post=.4)),
        ("tendays", "N", "Ten days of every month. His cleverest people, carrying numbers from one system to another.", dict(post=.4)),
        ("weave", "N", "And across the sea, Penelope did the books. By day she wove the monthly report.", {}),
        ("unweave", "N", "By night two numbers disagreed, and she pulled it all apart again.", dict(post=.8)),
        ("cure", "N", "The cure came from their son. Telemachus had a laptop, and a free afternoon.", {}),
        ("program", "T", "I didn't ask the AI for the answer. I asked it to write the program.", {}),
        ("same", "T", "It does the same thing every time. It tells us what it rejected. And we can test it.", dict(post=.4)),
        ("rooms", "N", "Then they built the numbers a house of their own, with three rooms.", {}),
        ("r1", "N", "One keeps the data as it arrived.", {}),
        ("r2", "N", "One cleans it, and connects it.", {}),
        ("r3", "N", "And one arranges it for questions.", dict(post=.4)),
        ("remember", "A", "Your systems only know today. This one will remember.", dict(post=.5)),
        ("people", "N", "And the crew turned back into people. It turned out they had ideas.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 8, 9
    dict(id="under", card=("VI", "The Land of the Dead"), mood="under", lines=[
        ("down", "N", "To go further, he had to go down, to the place where lost customers are.", dict(post=.4)),
        ("came", "N", "They came to him out of the dark. They were not angry. They were only gone.", dict(post=.5)),
        ("weeks", "G1", "We used to order every three weeks.", dict(post=.4)),
        ("called", "G2", "Nobody called.", dict(post=.9)),
        ("tires", "N", "And there stood Tiresias, the blind prophet, who sees what has not happened yet.", dict(post=.3)),
        ("silent", "R", "Do not ask who is silent. Ask who is silent for longer than usual.", dict(post=.4)),
        ("this", "R", "This one ordered every twenty-three days. It has been seventy-two.", dict(post=.4)),
        ("loyal", "O", "But our report calls them loyal.", dict(post=.4)),
        ("river", "R", "Your report looks backwards. They are standing at the river, with seventy thousand euros.", dict(post=.4)),
        ("reach", "O", "Can I still reach them?", dict(post=.4)),
        ("call", "R", "They have not crossed. Call.", dict(post=1.4)),
        ("notdisc", "N", "He did not send a discount. He picked up the phone.", {}),
        ("twenty", "N", "Twenty names, in order of the money at risk. Two people. One week.", dict(post=.3)),
        ("waiting", "N", "Some had already crossed. And some had only been waiting for somebody to ask.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapter 20
    dict(id="sirens", card=("VII", "The Sirens"), mood="sirens", lines=[
        ("flat", "N", "Then the sea went flat, and they heard the singing.", dict(post=.8)),
        ("song", "S", "Ask us anything. We know everything. We are never unsure.", dict(post=.8)),
        ("ai", "N", "The Sirens were artificial intelligences. The beautiful kind, from the brochure.", {}),
        ("wax", "N", "Some captains fill the ears of the crew with wax, and forbid it. Then the crew listen anyway, in secret.", {}),
        ("mast", "N", "Odysseus wanted to hear. So he had himself tied to the mast.", {}),
        ("cedar", "N", "It was made of cedar. And carved into it was every word his company used, and what it meant.", dict(post=.5)),
        ("active", "O", "How many active customers do we have?", dict(post=.3)),
        ("decimal", "S", "One thousand, four hundred and twelve. Point six.", dict(post=.9)),
        ("mean", "O", "What do you mean by active?", dict(post=1.8)),
        ("stopped", "N", "The singing stopped. Nobody had ever told them.", dict(post=.4)),
        ("read", "N", "So he read them the words on the mast. An active customer has paid for an order in the last year. On time means this. Margin means that.", dict(post=.4)),
        ("tune", "S", "Then the answer is different. And here is how we counted.", dict(post=.5)),
        ("draft", "A", "Let them draft. Let them search. Let them send the small reminders.", {}),
        ("name", "A", "But when someone asks who decided, the answer must be a person.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapter 12
    dict(id="strait", card=("VIII", "Scylla and Charybdis"), mood="strait", lines=[
        ("ahead", "N", "Ahead was the strait. On one side Scylla, with six heads, one for every empty shelf.", {}),
        ("whirl", "N", "On the other Charybdis, the whirlpool that swallows warehouses whole.", dict(post=.3)),
        ("little", "O", "Order too little, and the customers go hungry. Order too much, and it eats our cash.", {}),
        ("same", "M2", "What did we order last month?", dict(post=.2)),
        ("average", "N", "The old way was to steer by the average. The average looked fine. It always does.", {}),
        ("cancel", "N", "Too much here, and too little there, add up to nothing at all.", dict(post=.5)),
        ("hid", "T", "I hid the last three months, and let three simple forecasts guess them. None of them was best at everything. So each product gets its own.", dict(post=.2)),
        ("trust", "T", "Three products almost forecast themselves. Eighteen need a sensible buffer. And nine of them need you.", dict(post=.4)),
        ("channel", "N", "And that was the channel. He would never be certain. But he knew how wrong he might be.", dict(post=.9)),
        ("through", "N", "They came through with a fifth less safety stock, and the same service.", {}),
        ("fortysix", "N", "Forty-six thousand euros of goods that no longer had to sit in the dark.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapter 15
    dict(id="storm", card=("IX", "Poseidon"), mood="storm", lines=[
        ("poseidon", "N", "One enemy was left. Poseidon, the sea itself.", dict(post=.3)),
        ("tuesday", "N", "Companies rarely sink because they are unprofitable. They sink because they run out of cash, on a Tuesday.", dict(post=.4)),
        ("fine", "O", "The plan says we're fine. Forty-five thousand in the bank today, and twenty-six thousand at the end of the quarter.", {}),
        ("onevoy", "A", "That is one voyage. Sail it a thousand times.", dict(post=1.0)),
        ("thousand", "N", "A thousand ships set out on the same plan. Some customers paid on time. Some paid late. Here and there, a machine broke.", dict(post=.5)),
        ("lost", "N", "Two hundred and forty of them went under on the way.", dict(post=.8)),
        ("later", "A", "And if your customers pay one week later?", dict(post=1.4)),
        ("six", "N", "Six hundred and twenty.", dict(post=.7)),
        ("oneweek", "O", "One week.", dict(post=.7)),
        ("credit", "N", "So he arranged the credit line while the sea was calm. He moved one large payment away from payday.", {}),
        ("weather", "N", "And when the storm came, it was only weather.", dict(post=1.6)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 15, 17
    dict(id="ithaca", card=("X", "The Bow and the Twelve Axes"), mood="ithaca", lines=[
        ("hall", "N", "Ithaca, at last. But his hall was full of guests.", {}),
        ("eating", "N", "They had been at his table for months, eating his bread, drinking his wine, and promising to pay on Friday.", {}),
        ("account", "U", "Put it on the account!", dict(post=.5)),
        ("slowones", "O", "Most of them pay fine. There are one or two slow ones.", dict(post=.4)),
        ("three", "P", "Three. Three customers hold seventy percent of everything overdue.", {}),
        ("seventy8", "P", "That one has paid us seventy-eight invoices. Every single one was late.", dict(post=.4)),
        ("asked", "P", "I keep the books, Odysseus. You could have asked.", dict(post=.9)),
        ("calls", "N", "It took three phone calls. A hundred and seventy-two thousand euros had been sitting at that table.", dict(post=.7)),
        ("bow", "N", "Then Penelope took down the old bow. Whoever runs this house, she said, must send one arrow through twelve axes.", {}),
        ("page", "N", "Twelve axes. Twelve numbers. One page.", dict(post=1.0)),
        ("shot", None, "", dict(hold=7.0)),
        ("colors", "N", "Green, leave it alone. Amber, watch it. Red, act, and you have already written down how.", {}),
        ("monday", "N", "Fifteen minutes, every Monday. Then you stop.", dict(post=.4)),
        ("cloud", "N", "When a supplier slipped, he could see it three weeks before his customers did. The storm was still a cloud.", dict(post=1.2)),
    ]),

    # ------------------------------------------------------------------------------------------ chapters 1, 8, 26
    dict(id="home", card=None, mood="home", lines=[
        ("tenTo", "N", "On an ordinary Friday, at ten to six, Odysseus closed the laptop.", dict(pre=1.0, post=.8)),
        ("walk", "N", "The dog saw him first.", dict(post=.4)),
        ("argos", "N", "In the old story, this is where the dog dies. Not in this one.", dict(post=1.0)),
        ("early", "P", "You're early.", dict(post=.4)),
        ("howlong", "O", "How long have I been away?", dict(post=.4)),
        ("tenyears", "P", "Ten years. Wash your hands.", dict(post=1.0)),
        ("same", "N", "He had not become a different man. His instincts were still good. He had only learned to ask them for a number.", {}),
        ("ledger", "N", "And the company kept a ledger now: what they had expected, and what they got. Including the zeros.", dict(post=.7)),
        ("fish", "T", "We always have fish on Fridays.", dict(post=1.6)),
        ("why", "P", "Why?", dict(post=2.0)),
        ("choose", "N", "Choose one sentence this week. Put a number next to it.", dict(post=.3)),
        ("next", "N", "Then choose the next.", dict(post=1.2)),
        ("end", None, "", dict(hold=13.0)),
        ("credits", None, "", dict(hold=11.0)),
    ]),
]

if __name__ == "__main__":
    words = sum(len(l[2].split()) for s in SCENES for l in s["lines"])
    print(len(SCENES), "scenes,", sum(len(s["lines"]) for s in SCENES), "lines,", words, "words")
