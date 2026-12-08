"""Tiny Empires Shorts (v2 format): hook text + voice from frame one, 20-30 s, picture changes on key words.
Line = (caption, spoken, overlays, beats). overlay = (kind, text, trigger word); kind: tape | stamp | big.
beat = (trigger word or None, image prompt). A trigger word is matched against the caption words."""

CLAY = ("clay diorama, plasticine figurines, tilt-shift macro photo, cinematic lighting, "
        "natural proportions, detailed, no text")

YOUNG_JEN = "a young clay Asian man with neat black hair and round black glasses, detailed natural friendly face"

SHORTS = {}

SHORTS["nvidia"] = dict(title=("30 DAYS FROM", "BANKRUPTCY"), accent=(118, 185, 0), lines=[
 ("In 1997, NVIDIA had 30 days of money left.", "In nineteen ninety-seven, NVIDIA had thirty days of money left.", [],
  [(None, "close-up of a handmade plasticine clay figurine, " + YOUNG_JEN + ", worried expression, stop-motion puppet look, standing in front of an almost empty open red bank vault with a few coins, dramatic red light")]),
 ("Their first chip flopped. Half the team was gone.", "Their first chip flopped. Half the team was gone.", [("stamp", "FLOP", "flopped"), ("stamp", "LAYOFFS", "Half")],
  [(None, "a pile of returned cardboard boxes full of green computer chips in a dark warehouse, gloomy"),
   ("Half", "a half empty clay office at night with many empty desks and chairs, two engineers left working, dim light")]),
 ("So they bet everything on one chip, with no test version.", "So they bet everything on one chip... with no test version.", [("stamp", "NO TEST CHIP", "test")],
  [(None, "three clay engineers staring up at a huge old computer machine covered in blinking colored lights, dark room")]),
 ("If it failed, the company was dead.", "If it failed... the company was dead.", [("stamp", "GAME OVER?", "dead")],
  [(None, YOUNG_JEN + ", sitting alone at a desk in a dark office at night, head resting on his hand, big clock on the wall, tense")]),
 ("It worked. They sold a million in four months.", "It worked! They sold a million in four months.", [("big", "1,000,000 SOLD", "million")],
  [(None, "clay engineers cheering and hugging in an office, confetti, a computer screen showing colorful 3D graphics"),
   ("million", "a huge warehouse stacked to the ceiling with boxes of green graphics cards, tiny forklifts")]),
 ("Today, NVIDIA is worth about five trillion dollars.", "Today, NVIDIA is worth about five trillion dollars.", [("big", "$5 TRILLION", "five")],
  [(None, "a giant glowing green skyscraper in a futuristic city at night with golden fireworks, crowds of tiny people")]),
])

SHORTS["labubu"] = dict(title=("THIS UGLY TOY", "MADE BILLIONS"), accent=(236, 92, 140), lines=[
 ("This ugly little monster made one company billions.", "This ugly little monster... made one company billions.", [],
  [(None, "close-up of a small ugly-cute furry monster toy with a wide toothy grin and big round eyes sitting on a shelf in a dark toy shop, spotlight"),
   ("billions", "a small furry monster toy sitting on top of a huge pile of gold coins, sparkles, dark background")]),
 ("Artist Kasing Lung created it in 2015 for his picture books.", "Artist Kasing Lung created it in twenty fifteen, for his picture books.", [("tape", "KASING LUNG", "Kasing"), ("tape", "2015", "2015")],
  [(None, "a clay artist with glasses and a short beard drawing little furry monsters in a sketchbook at a wooden desk, lamp light, detailed face"),
   ("picture", "an open children's picture book with colorful drawings of a forest full of small furry monsters, warm light")]),
 ("Then Pop Mart sold it in blind boxes. You never know which one you'll get.", "Then Pop Mart sold it in blind boxes. You never know which one you'll get.", [("tape", "POP MART", "Pop"), ("stamp", "BLIND BOX", "blind")],
  [(None, "a wall of hundreds of small identical sealed colorful mystery boxes in a bright toy store"),
   ("never", "a clay girl opening a small sealed mystery box, golden light shining out of the box, surprised happy face")]),
 ("In 2024, Lisa from Blackpink posted hers, and the craze exploded.", "In twenty twenty-four, Lisa from Blackpink posted hers, and the craze exploded.", [("tape", "2024", "2024"), ("stamp", "VIRAL", "exploded")],
  [(None, "a giant glowing smartphone screen with hearts and likes flying out of it, a crowd of tiny fans looking up amazed, pink lights"),
   ("exploded", "a huge crowd of clay fans cheering and holding up small furry monster toys, pink confetti, night")]),
 ("People queued overnight. Fights broke out in stores.", "People queued overnight. Fights broke out in stores.", [("stamp", "SOLD OUT", "Fights")],
  [(None, "a very long queue of clay people with sleeping bags waiting outside a brightly lit toy shop at night"),
   ("Fights", "two clay shoppers pulling the same small toy box in a messy toy store, boxes falling off shelves, chaos")]),
 ("In 2025, it brought in almost two billion dollars.", "In twenty twenty-five, it brought in almost two billion dollars.", [("big", "$2 BILLION", "two")],
  [(None, "a small furry monster toy sitting on a golden throne on top of a mountain of gold coins, royal, glowing")]),
])

SHORTS["buldak"] = dict(title=("TOO SPICY", "TO SELL?"), accent=(230, 50, 30), lines=[
 ("Everyone said these noodles were too spicy to sell.", "Everyone said these noodles were too spicy to sell.", [],
  [(None, "close-up of a bowl of bright red spicy instant noodles with real flames rising from it, chopsticks lifting noodles, dark kitchen, dramatic light")]),
 ("In 2010, Samyang's Kim Jung-soo sees diners in Seoul sweating over spicy chicken, but they can't stop eating.",
  "In twenty ten, Samyang's Kim Jung-soo sees diners in Seoul sweating over spicy chicken... but they can't stop eating.", [("tape", "KIM JUNG-SOO", "Kim"), ("stamp", "CAN'T STOP", "stop")],
  [(None, "a clay Korean businesswoman with short black hair in a navy suit at a small restaurant table with a plate of glossy red spicy chicken, detailed face, warm light"),
   ("sweating", "cozy Korean restaurant, friendly clay diners with small sweat drops on their foreheads fanning their mouths and laughing, plates of spicy chicken")]),
 ("Her team tests two tons of sauce to make it.", "Her team tests two tons of sauce to make it.", [("big", "2 TONS OF SAUCE", "two")],
  [(None, "giant steel vats full of bright red spicy sauce in a factory, clay workers stirring with big paddles")]),
 ("In 2012, Buldak launches. Stores say it's way too spicy.", "In twenty twelve, Bool-dahk launches. Stores say it's way too spicy.", [("tape", "2012 · BULDAK", "2012"), ("stamp", "TOO SPICY", "spicy")],
  [(None, "PACK"),
   ("Stores", "a frowning clay supermarket manager in a shirt and tie shaking his head next to a box of red noodle packets, bright store")]),
 ("Then YouTubers start the Fire Noodle Challenge. Millions watch them cry.", "Then YouTubers start the Fire Noodle Challenge. Millions watch them cry.", [("stamp", "FIRE NOODLE CHALLENGE", "Fire"), ("big", "MILLIONS OF VIEWS", "Millions")],
  [(None, "a young clay vlogger in a colorful bedroom filming himself with a camera on a tripod and a ring light, big bowl of red noodles, excited face"),
   ("cry", "a friendly young clay man with tears on his cheeks drinking a glass of milk at a kitchen table, bowl of noodles, warm light, natural skin tone")]),
 ("Today, Buldak has sold over ten billion packs.", "Today, Bool-dahk has sold over ten billion packs.", [("big", "10 BILLION PACKS", "ten")],
  [(None, "a gigantic pyramid of red instant noodle packets in a huge bright warehouse, tiny workers with forklifts")]),
])

SHORTS["nintendo"] = dict(title=("NINTENDO SOLD", "PLAYING CARDS?"), accent=(228, 0, 18), lines=[
 ("Before Mario, Nintendo sold playing cards.", "Before Mario, Nintendo sold playing cards.", [],
  [(None, "close-up of colorful hand-painted Japanese flower playing cards spread on a dark wooden table, cherry blossom and moon designs, lantern light")]),
 ("It started in Kyoto in 1889, making hand-painted cards.", "It started in Kyoto in eighteen eighty-nine, making hand-painted cards.", [("tape", "1889 · KYOTO", "1889")],
  [(None, "an old clay craftsman in a traditional kimono painting colorful flower playing cards by hand at a low wooden table, paper lantern light, detailed face")]),
 ("In the 1960s it tried everything: a taxi company, instant rice, even a love hotel.", "In the nineteen sixties it tried everything. A taxi company, instant rice... even a love hotel.", [("tape", "1960s", "1960s")],
  [(None, "a street of small vintage 1960s Japanese taxi cars in many colors on an old Kyoto street, evening"),
   ("rice", "bowls of steaming white rice next to a retro instant rice box in a 1960s kitchen"),
   ("hotel", "a small 1960s hotel at night with a pink neon heart sign above the door, wet street")]),
 ("Almost all of it failed.", "Almost all of it failed.", [("stamp", "FAILED", "failed")],
  [(None, "a row of closed dusty shops with shutters down, a sad clay businessman in a suit walking away in the rain")]),
 ("Then an engineer built a toy grabber arm for fun. It sold over a million.", "Then an engineer built a toy grabber arm, just for fun. It sold over a million.", [("big", "1,000,000+", "million")],
  [(None, "full body small clay figurine of a smiling young engineer in a white lab coat standing in a toy workshop, holding up a toy, shelves of toys behind, warm light, wide shot"),
   ("million", "a toy store with a huge stack of boxed toys and excited clay kids pointing")]),
 ("Toys led to video games, and Nintendo changed gaming forever.", "Toys led to video games... and Nintendo changed gaming forever.", [],
  [(None, "a happy clay family in a 1980s living room playing a video game on an old TV with a red and white game console, glowing screen")]),
])

SHORTS["crocs"] = dict(title=("THE UGLIEST", "SHOE EVER?"), accent=(110, 190, 40), lines=[
 ("The world called it the ugliest shoe ever made.", "The world called it the ugliest shoe ever made.", [],
  [(None, "close-up of one bright green rubber clog sandal with many round ventilation holes and a heel strap on a pedestal under a spotlight, dramatic")]),
 ("In 2002, three friends from Colorado turned it into a boat shoe. It sold out.", "In two thousand two, three friends from Colorado turned it into a boat shoe. It sold out.", [("tape", "2002 · COLORADO", "2002"), ("stamp", "SOLD OUT", "sold")],
  [(None, "three clay friends on a sailboat deck wearing colorful rubber clogs with holes, sunny lake and mountains, detailed faces"),
   ("sold", "a busy boat show booth by the sea with clay people buying colorful rubber clogs, empty shelves, sunny marina")]),
 ("By 2007, everyone wore them.", "By two thousand seven, everyone wore them.", [("tape", "2007", "2007")],
  [(None, "a busy city street of clay people all wearing colorful rubber clogs, kids, a doctor in scrubs, sunny")]),
 ("Then the 2008 crash hit. The stock fell to about three dollars.", "Then the two thousand eight crash hit. The stock fell to about three dollars.", [("big", "$3", "three")],
  [(None, "a giant red arrow pointing down crashing through the floor of a stock trading room, shocked clay traders"),
   ("three", "a gloomy warehouse full of piles of unsold colorful rubber clogs, a sad clay worker, rain on the window")]),
 ("So Crocs leaned into being weird. Charms, wild collabs, platform heels.", "So Crocs leaned into being weird. Charms, wild collabs, platform heels.", [("stamp", "UGLY IS COOL", "weird")],
  [(None, "a runway fashion show with clay models wearing colorful rubber clogs, camera flashes"),
   ("Charms", "close-up of a colorful rubber clog with holes covered in many small fun charms, flowers, stars and letters")]),
 ("Now the ugly shoe is cool again.", "Now... the ugly shoe is cool again.", [("big", "COMEBACK", "cool")],
  [(None, "a huge crowd of happy clay people cheering and jumping, all wearing colorful rubber clogs, confetti, sunset")]),
])

SHORTS["instagram"] = dict(title=("INSTAGRAM WAS", "A FAILED APP?"), accent=(214, 41, 118), lines=[
 ("Instagram started as an app nobody wanted.", "Instagram started as an app... nobody wanted.", [],
  [(None, "close-up of a bored young clay man on a sofa frowning at a smartphone showing a cluttered confusing app full of map pins and buttons, detailed face")]),
 ("It was called Burbn, a check-in app with way too many features.", "It was called Burbn. A check-in app, with way too many features.", [("tape", "BURBN", "Burbn"), ("stamp", "TOO MANY FEATURES", "features")],
  [(None, "close-up of a smartphone screen showing a city map with many colorful location pins and buttons")]),
 ("People ignored everything except one thing: posting photos.", "People ignored everything except one thing... posting photos.", [("stamp", "PHOTOS!", "photos")],
  [(None, "three clay friends in an autumn park looking bored at their phones"),
   ("posting", "a clay girl taking a photo of a beautiful sunset over the sea with her smartphone, hearts floating up")]),
 ("So the founders deleted everything else. Just photos, likes and comments.", "So the founders deleted everything else. Just photos, likes, and comments.", [("stamp", "DELETED", "deleted")],
  [(None, "a trash can overflowing with colorful app buttons and icons, dramatic light"),
   ("Just", "close-up of a smartphone showing one simple square photo of a dog with a red heart below it, clean white screen")]),
 ("Launch day: 25,000 people joined.", "Launch day... twenty-five thousand people joined.", [("big", "25,000 ON DAY ONE", "25,000")],
  [(None, "a huge crowd of tiny clay people all holding up glowing smartphones in a night city square")]),
 ("18 months later, Facebook bought it for one billion dollars. It had 13 employees.", "Eighteen months later, Facebook bought it for one billion dollars. It had thirteen employees.", [("big", "$1 BILLION", "billion"), ("big", "13 EMPLOYEES", "13")],
  [(None, "two clay businessmen shaking hands across a table with a giant stack of money between them, glass office, city view"),
   ("13", "thirteen young clay office workers standing together in a small office, waving, warm light")]),
])

SHORTS["ronaldo"] = dict(title=("POOR ISLAND BOY", "TO BILLIONAIRE"), accent=(200, 30, 50), lines=[
 ("This boy from a poor island became football's first billionaire.", "This boy from a poor island... became football's first billionaire.", [],
  [(None, "close-up of a small clay boy with short dark hair kicking a worn football on a steep cobblestone street of an island town, ocean behind, warm evening light, detailed face"),
   ("billionaire", "a football resting on top of a huge mountain of gold coins, spotlight, dark background")]),
 ("At 12, he left home alone to join Sporting in Lisbon. He cried every night.", "At twelve, he left home alone to join Sporting in Lisbon. He cried every night.", [("tape", "AGE 12 · LISBON", "12"), ("stamp", "HOMESICK", "cried")],
  [(None, "a small clay boy with a big suitcase standing alone at an old airport gate looking at a plane, sad"),
   ("cried", "a small clay boy sitting alone on a bed in a dark dormitory room at night crying, moonlight through the window")]),
 ("At 15, he needed heart surgery. Weeks later, he was training again.", "At fifteen, he needed heart surgery. Weeks later, he was training again.", [("tape", "AGE 15", "15"), ("stamp", "HEART SURGERY", "heart")],
  [(None, "a clay teenage boy lying in a hospital bed with a heart monitor, a kind clay doctor next to him, detailed faces"),
   ("training", "a clay teenage footballer sprinting on a green training pitch with orange cones, sunny, determined")]),
 ("At 18, Manchester United signed him for about 12 million pounds.", "At eighteen, Manchester United signed him, for about twelve million pounds.", [("big", "£12 MILLION", "12")],
  [(None, "a clay teenage footballer signing a contract at a desk with two clay managers in suits, camera flashes, detailed faces")]),
 ("In 2009, Real Madrid paid a world record 80 million.", "In two thousand nine, Real Madrid paid a world record, eighty million.", [("big", "£80M RECORD", "80")],
  [(None, "a huge white stadium at night full of fans with fireworks, a clay footballer in an all white shirt with number 7 waving on the pitch")]),
 ("Then he became a brand. Now he's worth about 1.4 billion dollars.", "Then he became a brand. Now he's worth about one point four billion dollars.", [("big", "$1.4 BILLION", "1.4")],
  [(None, "a stylish clothing store window with mannequins and perfume bottles on display, clean bright light"),
   ("worth", "a clay footballer in a white shirt standing on a giant pile of gold coins next to a golden football, confetti, spotlight")]),
])

SHORTS["netflix"] = dict(title=("BLOCKBUSTER LAUGHED", "AT NETFLIX"), accent=(229, 9, 20), lines=[
 ("In 2000, Netflix offered to sell itself for 50 million dollars.", "In two thousand, Netflix offered to sell itself, for fifty million dollars.", [("big", "$50 MILLION", "50")],
  [(None, "two nervous young clay founders in casual clothes presenting at a long boardroom table to a clay CEO in a suit, detailed faces, dramatic light")]),
 ("The buyer: Blockbuster, the king of video rentals.", "The buyer? Blockbuster. The king of video rentals.", [("tape", "BLOCKBUSTER", "Blockbuster,")],
  [(None, "a huge busy 2000s video rental store with long shelves of movie cases, blue and yellow decor, clay customers")]),
 ("Its CEO said no. The founders say they were laughed out of the room.", "Its CEO said no. The founders say they were laughed out of the room.", [("stamp", "NO DEAL", "no.")],
  [(None, "a clay CEO in a suit laughing loudly in a boardroom, leaning back in his chair, detailed face"),
   ("laughed", "two young clay founders walking out of a tall office building in the rain, sad")]),
 ("So Netflix kept mailing DVDs, then started streaming.", "So Netflix kept mailing DVDs... then started streaming.", [],
  [(None, "a mailbox stuffed with red paper envelopes containing DVDs, sunny suburban street"),
   ("streaming", "a happy clay family on a sofa watching a big glowing flat TV in a cozy living room at night")]),
 ("In 2010, Blockbuster went bankrupt.", "In twenty ten, Blockbuster went bankrupt.", [("tape", "2010", "2010"), ("stamp", "BANKRUPT", "bankrupt.")],
  [(None, "a closed empty video rental store with bare shelves and boxes on the floor, a lonely clay worker, dim light")]),
 ("Netflix now has over 300 million subscribers.", "Netflix now has over three hundred million subscribers.", [("big", "300M+ SUBSCRIBERS", "300")],
  [(None, "planet Earth with thousands of tiny glowing TV screens floating around it, space, red glow")]),
])

SHORTS["redbull"] = dict(title=("A DRINK FOR", "THAI TRUCKERS?"), accent=(219, 10, 64), lines=[
 ("The world's biggest energy drink started as a cheap drink for Thai truck drivers.", "The world's biggest energy drink started as a cheap drink... for Thai truck drivers.", [],
  [(None, "close-up of a small brown glass tonic bottle on the dashboard of an old colorful Thai truck, warm sunset light")]),
 ("In the early 1980s, Austrian marketer Dietrich Mateschitz lands in Thailand with bad jet lag.", "In the early nineteen eighties, Austrian marketer Dietrich Mateschitz lands in Thailand with bad jet lag.", [("tape", "DIETRICH MATESCHITZ", "Dietrich")],
  [(None, "a very tired clay businessman in a suit yawning in a Bangkok hotel lobby, suitcase, detailed face")]),
 ("He tries a local drink called Krating Daeng. His jet lag is gone.", "He tries a local drink called Krating Daeng. His jet lag... is gone.", [("tape", "KRATING DAENG", "Krating")],
  [(None, "a busy Bangkok street stall selling small brown glass bottles of drink, colorful, night market"),
   ("gone", "the same clay businessman now wide awake and smiling energetically with a small bottle in his hand, detailed face")]),
 ("He teams up with its creator, Chaleo Yoovidhya. They add bubbles and call it Red Bull.", "He teams up with its creator, Chaleo Yoovidhya. They add bubbles, and call it Red Bull.", [("tape", "CHALEO YOOVIDHYA", "Chaleo")],
  [(None, "two clay businessmen shaking hands in a small office in Thailand, one Thai and one Austrian, detailed faces"),
   ("bubbles", "close-up of a slim silver and blue aluminium can with fizzy bubbles splashing around it, no text")]),
 ("1987, Austria. Experts say nobody will buy it.", "Nineteen eighty-seven, Austria. Experts say nobody will buy it.", [("tape", "1987 · AUSTRIA", "1987,"), ("stamp", "NO CHANCE", "nobody")],
  [(None, "a small alpine village shop in Austria with snowy mountains, slim cans on a shelf, a doubtful clay shopkeeper")]),
 ("Today, Red Bull sells over 12 billion cans a year.", "Today, Red Bull sells over twelve billion cans a year.", [("big", "12 BILLION CANS", "12")],
  [(None, "a gigantic pyramid of slim silver and blue cans in a huge warehouse, tiny forklifts, no text")]),
])

SHORTS["apple"] = dict(title=("APPLE WAS 90 DAYS", "FROM BANKRUPTCY"), accent=(90, 170, 255), lines=[
 ("In 1997, Apple was 90 days from going bankrupt.", "In nineteen ninety-seven, Apple was ninety days from going bankrupt.", [],
  [(None, "close-up of an old beige 1990s desktop computer on a desk in a dark empty office, a red warning light, dust, gloomy")]),
 ("Its co-founder Steve Jobs had been pushed out years earlier.", "Its co-founder, Steve Jobs, had been pushed out years earlier.", [("tape", "STEVE JOBS", "Steve")],
  [(None, "a clay man with short dark hair and round glasses in a black turtleneck carrying a cardboard box out of an office building, detailed face")]),
 ("Apple was so desperate, it brought him back.", "Apple was so desperate... it brought him back.", [("stamp", "HE'S BACK", "back.")],
  [(None, "the clay man in a black turtleneck and round glasses walking confidently into an office as surprised employees turn their heads, detailed faces")]),
 ("His first move? Getting rival Microsoft to invest 150 million dollars.", "His first move? Getting rival Microsoft to invest one hundred and fifty million dollars.", [("big", "$150 MILLION", "150")],
  [(None, "two clay men shaking hands on a big stage with a giant screen behind them, audience, spotlights")]),
 ("Then came the colorful iMac, the iPod and the iPhone.", "Then came the colorful iMac... the iPod... and the iPhone.", [],
  [(None, "a row of colorful translucent rounded 1998 computers in blue, orange, green and purple, bright studio, no text"),
   ("iPod", "a small white portable music player with white earphones on a table, clean light, no text"),
   ("iPhone", "a sleek modern black smartphone glowing on a table, clean light, no text")]),
 ("Today, Apple is worth over four trillion dollars.", "Today, Apple is worth over four trillion dollars.", [("big", "$4 TRILLION+", "four")],
  [(None, "a giant round glass headquarters building glowing at sunset surrounded by trees, golden light, tiny people")]),
])
