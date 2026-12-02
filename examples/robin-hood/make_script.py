"""Writes script.json. Run from the project folder."""
import json

S = []


def scene(id, title, location=None, montage=False):
    S.append({"id": id, "title": title, "location": location, "montage": montage, "shots": []})


def shot(n, dur, in_frame, action, cut=True, narration=None, dialogue=None, speakers=None, refs_extra=None):
    sc = S[-1]
    s = {"id": f"{sc['id']}_{n:02d}", "duration": dur, "in_frame": in_frame, "action": action}
    if cut:
        s["cut"] = True
    if narration:
        s["narration"] = narration
    if dialogue:
        s["dialogue"], s["speakers"] = dialogue, speakers
    if refs_extra:
        s["plates"] = refs_extra
    sc["shots"].append(s)


# 1. The wager (ch 1)
scene("s01", "Sherwood Forest, long ago")
shot(1, 8, ["young_robin"], "Wide shot, the camera low among wildflowers: young Robin strides toward us along a green forest path at dawn in May, longbow in hand, past hedgerows of white apple blossom and daisies, sunbeams slanting through the oaks, birds singing. He walks out of frame to the right.",
     narration="When Robin was a youth of eighteen, stout of sinew and bold of heart, the Sheriff of Nottingham proclaimed a shooting match and offered a prize of a butt of ale to whosoever should shoot the best shaft in Nottinghamshire.")
shot(2, 7, ["foresters"], "Wide shot of a sunny glade: beneath a great spreading oak on the left, fifteen foresters sit on the grass around a huge pie, drinking from great horns of ale drawn from a barrel, laughing and singing, all facing each other in a rough circle. Slow push-in. Native ambient sound of laughter and birds.")
shot(3, 6, ["young_robin", "foresters"], "Medium-wide shot from behind the foresters' circle: in the foreground the foresters sit with their backs half to us, turned toward young Robin, who stands on the path in the background facing them, bow in hand. The biggest forester raises his ale horn toward Robin and jeers: \"Hulloa, where goest thou, little lad, with thy one-penny bow and thy farthing shafts?\" The others roar with laughter.",
     dialogue="Hulloa, where goest thou, little lad, with thy one-penny bow and thy farthing shafts?", speakers=["forester"])
shot(4, 5, ["young_robin"], "Medium close-up, new angle: young Robin on the forest path, face flushing with anger, lifts his chin, looks to the left at the foresters off screen and says hotly: \"I'll hold the best of you twenty marks\"",
     dialogue="I'll hold the best of you twenty marks", speakers=["young_robin"])
shot(5, 8, ["young_robin"], "Wide shot from behind young Robin's right shoulder, looking down a long open glade: far away at the end of the glade a herd of red deer grazes, small in the distance. Robin nocks an arrow, draws his yew bow to his ear and looses; the arrow streaks away down the glade and the leading hart drops into the bracken as the rest of the herd bolts into the trees. Real time, no slow motion.")
shot(6, 7, ["young_robin"], "Wide shot at dusk: young Robin runs alone into the deep shadowy oak forest away from us, the light fading red behind the trees, until the greenwood swallows him.",
     narration="And so he came to dwell in the greenwood that was to be his home for many a year to come, never again to see the happy days with the lads and lasses of sweet Locksley Town")

# 2. The band gathers (montage)
scene("s02", "The merry band", "greenwood", montage=True)
shot(1, 5, ["merry_men"], "Wide shot: yeomen in Lincoln green come walking into a sunny forest glade from every side, carrying bows and bundles, greeting one another.",
     narration="So, in all that year, fivescore or more good stout yeomen gathered about Robin Hood, and chose him to be their leader and chief.")
shot(2, 5, ["robin", "merry_men"], "Wide shot: beneath the huge spreading oak, Robin Hood, now a grown man with a golden beard, stands on the mossy roots facing the band of yeomen in Lincoln green gathered before him; they raise their bows and cheer him.", refs_extra=["greenwood"])

# 3. The log bridge (ch 1) - shots 2-4 reuse the v2 clips
scene("s03", "The log bridge", "log_bridge")
shot(1, 7, ["robin", "little_john"], "Wide shot: Robin Hood walks down a forest bypath toward a broad pebbly brook spanned by a single felled log, the camera following behind him. On the far bank a very tall stranger in russet leather, small in the distance, steps toward the log from the other side.",
     narration="As he drew nigh this bridge he saw a tall stranger coming from the other side. Thereupon Robin quickened his pace, as did the stranger likewise, each thinking to cross first.", refs_extra=["log_bridge"])
shot(2, 7, ["robin", "little_john"], "(reused)", cut=False, dialogue="Now stand thou back, and let the better man cross first.", speakers=["robin"])
shot(3, 9, ["robin", "little_john"], "(reused)", cut=False, narration="And this time so fairly that he fell heels over head into the water, as the queen pin falls in a game of bowls.")
shot(4, 8, ["robin", "little_john"], "(reused)", cut=False, dialogue="And where art thou now, my good lad? Oh, in the flood and floating adown with the tide.", speakers=["little_john", "robin"])
shot(5, 8, ["little_john", "will_stutely", "merry_men"], "Medium-wide shot under the great oak: Little John, a giant, stands laughing in the middle of the yeomen in Lincoln green; Will Stutely, standing on a stump in front of him, pours a brimming pot of ale over Little John's head so it streams down his bushy beard, and everyone roars with laughter.",
     narration="Then Robin took this sweet, pretty babe, clothed him all anew from top to toe in Lincoln green, and gave him a good stout bow, and so made him a member of the merry band.", refs_extra=["greenwood"])

# 4. The Sheriff's warrant (montage, ch 1 Tinker)
scene("s04", "The Sheriff's warrant", montage=True)
shot(1, 5, ["sheriff"], "Medium shot: the Sheriff of Nottingham, alone in his torchlit stone hall, slams his fist down on the table and glares straight ahead.",
     narration="the Sheriff of Nottingham swore that he himself would seize Robin")
shot(2, 5, ["tinker"], "Wide shot: a burly tinker swaggers down a shady country lane beside grass full of daisies, coming toward the camera, singing, his bag and hammer on his back and his crabstaff in his hand.",
     narration="As thus he walked down a shady lane he saw a tinker coming, trolling a merry song as he drew nigh.")
shot(3, 6, ["robin", "tinker"], "Medium shot inside a low timbered inn: the tinker sprawls asleep at the table on the right, snoring, head on his arm, ale cups before him. On the left Robin Hood leans over, grinning, and with deft fingers slips a rolled parchment with a great red seal out of the tinker's pouch.",
     narration="Then Robin Hood laughed aloud and quickly took the warrant from out the Tinker's pouch with his deft fingers.")
shot(4, 5, ["robin", "tinker", "little_john"], "Wide shot on a moonlit forest path: the tinker on the left clasps Robin Hood's hand and laughs, while Little John claps him on the back; the three turn and walk away from us into the forest together.",
     narration="So all turned their steps to the forest depths, where the Tinker was to live henceforth.")

# 5. The golden arrow (ch 2) - shots 2-4 reuse v2
scene("s05", "The golden arrow", "nottingham_range")
shot(1, 7, ["townsfolk"], "Wide shot from high above the meadow before Nottingham's grey town wall on a bright morning: a great crowd of townsfolk fills the tiered benches, coloured flags flutter on the striped tent, and far away the round straw target stands at the end of the green range.",
     narration="and everyone was bidden that could draw a longbow, and the prize was to be an arrow of pure beaten gold.", refs_extra=["nottingham_range"])
shot(2, 7, ["robin_disguised", "gilbert", "sheriff", "townsfolk"], "(reused)", dialogue="Now, thou ragged knave, let me see thee shoot a better shaft than that.", speakers=["sheriff"])
shot(3, 7, ["robin_disguised", "townsfolk"], "(reused)", narration="then he drew his trusty yew, holding it drawn but a moment, then loosed the string.")
shot(4, 7, ["townsfolk"], "(reused)", narration="Straight flew the arrow, and so true that it smote a gray goose feather from off Gilbert's shaft")
shot(5, 8, ["robin_disguised", "merry_men"], "Medium shot at dusk under the great oak: the tattered stranger in scarlet sits on the mossy roots holding up a shining golden arrow while disguised yeomen laugh around him. He pulls the black patch off his eye and tugs off his scarlet rags.",
     narration="Then, amidst a noise of talking and laughter, he took the patch from off his eye and stripped away the scarlet rags from off his body and showed himself all clothed in fair Lincoln green", refs_extra=["greenwood"])
shot(6, 6, ["robin"], "Medium close-up, continuing at dusk under the oak: Robin Hood in Lincoln green, golden arrow in his hand, rubs at his brown-stained beard and laughs: \"Easy come these things away, but walnut stain cometh not so speedily from yellow hair.\"",
     dialogue="Easy come these things away, but walnut stain cometh not so speedily from yellow hair.", speakers=["robin"])

# 6. Will Stutely rescued (montage, ch 3)
scene("s06", "Will Stutely rescued", montage=True)
shot(1, 6, ["will_stutely_friar"], "Close shot inside a crowded inn: a man in a brown friar's gown sits alone on a bench with his cowl drawn low, hands folded. A big house cat rubs against his knee and lifts the hem of the gown, showing Lincoln-green hose underneath. Men in chain mail in the soft background turn to look.",
     narration="As Stutely sat thus, there came a great house cat and rubbed against his knee, raising his robe a palm's-breadth high.")
shot(2, 6, ["sheriff", "men_at_arms", "will_stutely"], "Wide shot at sunset outside Nottingham's great gate: a column of men-at-arms with spears marches out toward us, the Sheriff riding a white horse at their head, and behind him a cart in which Will Stutely stands with his hands bound, his head high.",
     narration="Presently the castle gates opened wide and a great array of men-at-arms came forth with noise and clatter")
shot(3, 6, ["little_john", "will_stutely", "men_at_arms"], "Medium shot by the cart in the crowd at sunset: Little John bursts through the men-at-arms, leaps up onto the cart beside Will Stutely, cuts the ropes on his wrists and hands him a sword; the two stand back to back facing the soldiers.",
     narration=None)
shot(4, 6, ["merry_men", "will_stutely"], "Wide shot at sunset: the yeomen in Lincoln green move away from us across green fields in a close rank, bows ready, with Will Stutely in the middle, toward the dark line of Sherwood far away.",
     narration="Then Robin Hood gathered his band together in a close rank, with Will Stutely in the midst, and thus they moved slowly away toward Sherwood, and were gone")

# 7. Robin turns butcher (ch 4)
scene("s07", "Robin Hood turns butcher")
shot(1, 8, ["robin_butcher"], "Wide shot on a sunlit forest road: Robin Hood, in a butcher's apron, drives a stout cart hung with meat and pulled by a fine mare toward the camera, reins in his hands, whistling.",
     narration="So saying, he donned the Butcher's apron, and, climbing into the cart, he took the reins in his hand and drove off through the forest to Nottingham Town.")
shot(2, 7, ["robin_butcher", "townsfolk"], "Medium-wide shot in the busy market of Nottingham: Robin Hood in his butcher's apron stands behind his stall facing us, meat spread on the bench, clattering his cleaver on his steel, and calls out loudly to the laughing crowd in front of him: \"Now, who'll buy? Who'll buy? Four fixed prices have I.\"",
     dialogue="Now, who'll buy? Who'll buy? Four fixed prices have I.", speakers=["robin"])
shot(3, 7, ["sheriff", "robin_butcher", "townsfolk"], "Wide shot inside the great timbered Guild Hall: long tables laden with food and many butchers feasting. At the raised table under the canopy, the Sheriff of Nottingham beckons Robin Hood in his butcher's apron to sit close beside him on his right, and they sit side by side facing the hall.",
     narration="Then the Sheriff called Robin to him, not knowing him in his butcher's dress, and made him sit close to him on his right hand", refs_extra=["guild_hall"])
shot(4, 7, ["robin_butcher", "sheriff"], "Medium two-shot at the high table, new angle: Robin Hood on the left leans toward the Sheriff on the right with a merry, secret look and says: \"five hundred and more horned beasts have I and my brothers\" The Sheriff's greedy eyes widen as he turns to Robin.",
     dialogue="five hundred and more horned beasts have I and my brothers", speakers=["robin"])
shot(5, 7, ["sheriff", "robin_butcher"], "Medium tracking shot on a shady forest road: the Sheriff rides a horse on the right and Robin Hood in his butcher's apron walks beside him on the left; the Sheriff glances nervously at the dark trees and mutters: \"may Heaven and its saints preserve us this day from a rogue men call Robin Hood.\" Robin hides a grin.",
     dialogue="may Heaven and its saints preserve us this day from a rogue men call Robin Hood.", speakers=["sheriff"])
shot(6, 6, ["robin_butcher", "sheriff"], "Wide shot from behind the two of them where the forest road bends: ahead, a herd of dun deer goes tripping across the path. Robin Hood stops and points at the deer.",
     narration="At last they came to where the road took a sudden bend, and before them a herd of dun deer went tripping across the path.")
shot(7, 7, ["robin_butcher", "sheriff"], "Medium shot, new angle facing them: Robin Hood on the left, grinning, sweeps his arm out to the right and says: \"These are my horned beasts, good Master Sheriff. How dost thou like them? Are they not fat and fair to see?\" On the horse beside him the Sheriff's face falls.",
     dialogue="These are my horned beasts, good Master Sheriff. How dost thou like them? Are they not fat and fair to see?", speakers=["robin"])
shot(8, 8, ["robin", "sheriff", "merry_men"], "Medium-wide shot at night under the great oak, fires and torches glowing: the yeomen feast on the grass; Robin Hood, now in his Lincoln green, stands over the glum Sheriff seated on a log and says with a bow: \"We keep a merry inn here in the greenwood, but whoever becometh our guest must pay his reckoning.\"",
     dialogue="We keep a merry inn here in the greenwood, but whoever becometh our guest must pay his reckoning.", speakers=["robin"], refs_extra=["greenwood"])
shot(9, 6, ["little_john", "sheriff"], "Close shot by firelight: Little John pours a heap of silver and gold coins out of the Sheriff's fat purse onto a cloth and counts them, grinning; behind him the Sheriff watches, miserable.",
     narration="Then Little John counted the money and found that the bag held three hundred pounds in silver and gold.")

# 8. The band grows (montage, ch 5-10)
scene("s08", "The band grows", montage=True)
shot(1, 5, ["little_john_scarlet", "townsfolk"], "Wide shot of a busy autumn fair before Nottingham's town gate, booths and coloured tents: Little John, dressed all in scarlet, strides through the crowd toward us, head and shoulders above everyone.",
     narration="So Little John clad himself all in scarlet and started off to the Fair at Nottingham Town.")
shot(2, 5, ["little_john", "arthur_a_bland"], "Wide shot in a forest clearing: the tanner on the right swings his quarterstaff and cracks Little John on the head; Little John on the left falls flat on his back in the grass, his cudgel flying from his hand. Real time, real weight.",
     narration="the stroke reached its mark, and down went Little John at full length, his cudgel flying from his hand as he fell.")
shot(3, 5, ["will_scarlet"], "Medium-wide shot on a dusty highway: the young man in scarlet silk grips a young sapling by the roadside, sets his heel against the ground and with one mighty pull plucks it up by the roots, soil spraying.",
     narration="he laid hold of it, placed his heel against the ground, and, with one mighty pull, plucked the young tree up by the roots from out the very earth.")
shot(4, 6, ["midge", "robin", "little_john"], "Medium-wide shot on a country road: the flour-dusted young miller on the right flings two great handfuls of white meal into the faces of Robin Hood and Little John on the left, who stagger back coughing and blinded in a white cloud.",
     narration="he suddenly cast the meal into their faces, filling their eyes and noses and mouths with the flour, blinding and half choking them.")
shot(5, 5, ["allan_a_dale"], "Wide shot at sunset: by the side of a still pool, beneath a willow, a young man lies on the grass on his face, weeping; from the willow branches above him hangs a beautiful harp inlaid with gold and silver.",
     narration="By the side of this pool, and beneath the branches of a willow, lay a youth upon his face, weeping aloud")
shot(6, 5, ["allan_a_dale", "robin", "merry_men"], "Wide shot at night in the greenwood: a great fire throws a red glow; the young minstrel sits by it playing his harp and singing while Robin Hood and the yeomen listen, rapt.",
     narration="And thus the famous Allan a Dale became one of Robin Hood's band.")

# 9. The Friar's ford (ch 11)
scene("s09", "Friar Tuck", "friar_ford")
shot(1, 8, ["friar_tuck"], "Wide shot of a lily-padded stream on a summer afternoon: under a great willow on the near bank, half hidden by ferns, a stout friar sits with his broad back against the trunk, eating a meat pie and drinking from a flask, singing merrily to himself. Slow push-in.",
     narration="Here, with his broad back against the rugged trunk of the willow tree, and half hidden by the soft ferns around him, sat a stout, brawny fellow, but no other man was there.", refs_extra=["friar_ford"])
shot(2, 8, ["robin", "friar_tuck"], "Medium two-shot on the bank, the stream behind them: Robin Hood on the left, in Lincoln green with a sword at his side, smiles sweetly down at the friar on the right, who has stood up, and says: \"Methinks thy shoulders are stout and broad; couldst thou not find it in thy heart to carry me across?\"",
     dialogue="Methinks thy shoulders are stout and broad; couldst thou not find it in thy heart to carry me across?", speakers=["robin"])
shot(3, 9, ["friar_tuck", "robin"], "Medium shot, new angle on the friar: the friar on the right puts on a holy face, folds his hands and says meekly: \"Did not the holy Saint Christopher ever carry the stranger across the river? And should I, poor sinner that I am, be ashamed to do likewise?\" Then he bends his broad back toward Robin Hood on the left.",
     dialogue="Did not the holy Saint Christopher ever carry the stranger across the river? And should I, poor sinner that I am, be ashamed to do likewise?", speakers=["friar_tuck"])
shot(10, 12, ["friar_tuck", "robin"], "Wide shot from the near bank on a sunny summer afternoon, one continuous shot, no cuts: the stout friar wades through the shallow pebbly ford away from us, carrying Robin Hood on his back, two swords in their scabbards tucked under the friar's arm. On the far bank Robin hops down, turns and holds out his hand for his sword. The friar hugs both swords to his chest, shakes his head with a sly grin and points back across the water toward us. Nobody speaks.",
     narration="The friar carried him over, with Robin's sword tucked under his arm to keep it dry. But on the far bank he kept it, and said that now Robin must carry him back.", refs_extra=["friar_ford"])
shot(4, 8, ["robin", "friar_tuck"], "Wide shot from the near bank: Robin Hood wades through the ford away from us toward the far bank, staggering under the weight of the fat friar riding on his back, the friar's legs kicking happily. Robin grumbles: \"Thou cunning Friar, thou hast me fair and fast enow.\"",
     dialogue="Thou cunning Friar, thou hast me fair and fast enow.", speakers=["robin"])
shot(5, 8, ["friar_tuck", "robin"], "Wide shot from the bank: now the friar wades into the ford carrying Robin Hood on his back, splashing through the shallows, breaking the smooth water into rings. In the middle, where the water is deepest, he stops, then with a sudden heave of his shoulders throws Robin over his head into the stream with a huge splash. Real time, one continuous shot, no cuts.",
     narration="At last he reached the middle of the ford where the water was deepest. Here he stopped for a moment, and then, with a sudden lift of his hand and heave of his shoulders, fairly shot Robin over his head as though he were a sack of grain.")
shot(6, 6, ["friar_tuck", "robin"], "Continuing from the last shot: Robin Hood sits up in the stream, soaked and spluttering; the friar stands in the water above him, laughing, and calls: \"let that cool thy hot spirit, if it may.\"", cut=False,
     dialogue="let that cool thy hot spirit, if it may.", speakers=["friar_tuck"])
shot(7, 8, ["robin", "friar_tuck"], "Medium two-shot on the bank, later: Robin Hood, dripping wet on the left, stares at the friar on the right and asks: \"art thou the man that I have been at such pains to seek all day, and have got such a ducking for?\" The friar laughs and claps him on the shoulder.",
     dialogue="art thou the man that I have been at such pains to seek all day, and have got such a ducking for?", speakers=["robin"])

# 10. Righting wrongs (montage, ch 12-14)
scene("s10", "Righting wrongs", montage=True)
shot(1, 6, ["robin_minstrel", "ellen"], "Medium-wide shot inside a small stone country church: a pale young bride in white stands at the altar beside a rich old knight in furs; a man in a minstrel's coat fluttering with red and yellow ribbons strides forward from a pillar and steps between them.",
     narration="Then, in all his fluttering tags and ribbons of red and yellow, Robin Hood strode forward. Three steps he took from the pillar whereby he leaned, and stood between the bride and bridegroom.")
shot(2, 6, ["allan_a_dale", "ellen", "friar_tuck"], "Medium shot at the altar of the little church: Friar Tuck joins the hands of the young minstrel and the bride in white, who smile at each other.")
shot(3, 6, ["sir_richard"], "Wide shot: a sorrowful knight in a long grey robe rides slowly over a hill and down a stony road toward the camera, head bowed.",
     narration="He was a good stout knight, but sorrowful of face and downcast of mien.")
shot(4, 6, ["little_john", "sir_richard"], "Close shot at night by torchlight: Little John strikes an iron-bound chest three times with a mallet; it bursts open and a heap of gold coins rolls out, gleaming red in the torchlight, while the grey knight behind it stares.",
     narration="Thrice he smote that strong, ironbound box, and at the third blow it burst open and a great heap of gold came rolling forth, gleaming red in the light of the torches.")
shot(5, 6, ["sir_richard"], "Medium shot in a monastery refectory: the grey knight stands at a long table and pours a glittering stream of gold coins out of a bag onto it, in front of a fat, astonished prior in black.",
     narration="Sir Richard took the bag and shot from it upon the table a glittering stream of golden money.")

# 11. The Queen and the King's wrath (montage, ch 15-19)
scene("s11", "More adventures", montage=True)
shot(1, 6, ["little_john_friar"], "Wide shot on a sunny country road: the giant in a grey friar's robe far too short for him, his bare shins showing, tramps along carrying a basket of eggs, laughing with three pretty village lasses who walk beside him.",
     narration="never had anybody seen such a merry sight as this tall, strapping Gray Friar, with robes all too short for him, laden with eggs, and tramping the road with three pretty lasses.")
shot(2, 6, ["robin"], "Wide shot from behind Robin Hood at a great archery field outside London: he draws and looses; far down the range the arrow strikes the very centre of the target, beside two other arrows already there.",
     narration="a third time he loosed his bowstring and dropped his arrow just betwixt the other two and into the very center")
shot(3, 5, ["robin"], "Wide shot at night in a royal rose garden: Robin Hood climbs to the top of a high stone wall, hangs a moment, and drops lightly onto the grass inside, crouching among the roses.",
     narration="Of a sudden a man leaped up to the top of the wall from the other side, and then, hanging for a moment, dropped lightly upon the grass within.")
shot(4, 5, ["guy_of_gisbourne"], "Medium-wide shot in a dark forest: a fierce man clad from head to foot in a hairy horse's hide, the horse's ears standing up on his hood, steps out from behind an oak, bow in hand, peering around.",
     narration="From his head to his feet he was clad in a horse's hide, dressed with the hair upon it.")

# 12. King Richard (ch 20)
scene("s12", "King Richard comes to Sherwood")
shot(1, 8, ["king_richard", "townsfolk"], "Wide shot of a crowded Nottingham street hung with banners: a royal procession rides toward the camera, knights two by two, and in their midst King Richard on a great horse, bowing to the cheering crowds on both sides.",
     narration="As he rode along he bowed to the right hand and the left, and a mighty roar of voices followed him as he passed; for this was King Richard.")
shot(2, 8, ["king_richard"], "Medium shot at a torchlit feast: King Richard sits at the head of the table, smiling, cup in hand, leans forward and says: \"I would freely give a hundred pounds to meet this roguish fellow, Robin Hood, and to see somewhat of his doings in Sherwood Forest.\"",
     dialogue="I would freely give a hundred pounds to meet this roguish fellow, Robin Hood, and to see somewhat of his doings in Sherwood Forest.", speakers=["king_richard"])
shot(3, 8, ["king_richard_friar", "black_friars", "merry_men"], "Wide shot on a forest road: seven tall riders in black friars' habits, cowls drawn up, ride slowly toward the camera, the tallest at their head. Suddenly the bushes on both sides of the road crackle and dozens of yeomen in Lincoln green burst out and surround them.",
     narration="Then straightway the bushes and branches on either side of the road swayed and crackled, and threescore broad-shouldered yeomen in Lincoln green burst out of the covert.")
shot(4, 7, ["robin", "king_richard_friar"], "Medium two-shot in the greenwood: Robin Hood on the left, laughing, holds out his cheek to the tall Black Friar on the right and says: \"I prythee, brother, wilt thou take my punishing into thy holy hands?\"",
     dialogue="I prythee, brother, wilt thou take my punishing into thy holy hands?", speakers=["robin"], refs_extra=["greenwood"])
shot(5, 7, ["king_richard_friar", "robin", "merry_men"], "Continuing from the last shot: the tall Black Friar on the right rolls back his sleeve, swings his arm and deals Robin Hood a mighty buffet; Robin goes flying headlong onto the grass to the left, and the yeomen around them roar with laughter. Real time, real weight, one continuous shot.", cut=False,
     narration="Then the King swung back his arm, and, balancing himself a moment, he delivered a buffet at Robin that fell like a thunderbolt.")
shot(6, 7, ["king_richard", "robin", "merry_men"], "Medium-wide shot under the great oak: the tall friar throws back his black cowl, revealing a golden-haired, golden-bearded king; Robin Hood and the yeomen in front of him freeze, staring.",
     narration="At this, the King, seeing that Sir Richard knew him, threw back his cowl, and all the yeomen saw his face and knew him also", refs_extra=["greenwood"])
shot(7, 5, ["robin", "merry_men"], "Low wide shot under the great oak: Robin Hood and all the yeomen in Lincoln green fall to their knees on the grass, heads bowed.",
     narration="Down they fell upon their knees, nor could they say a word.")
shot(8, 8, ["king_richard", "robin"], "Medium shot, new angle: King Richard, standing on the right, smiles down at Robin Hood kneeling on the left and says warmly: \"Thy danger is past, for hereby I give thee and all thy band free pardon.\" Robin looks up, overjoyed.",
     dialogue="Thy danger is past, for hereby I give thee and all thy band free pardon.", speakers=["king_richard"])

# 13. The last arrow (ch 21)
scene("s13", "The last arrow")
shot(1, 7, ["robin_earl"], "Wide shot: under a grey sky, an army with banners marches away from the camera across a plain; at its head rides Robin Hood as the Earl of Huntingdon, in a green velvet surcoat over mail.",
     narration="At last the King, seeing how faithful and how loyal he was, created him Earl of Huntingdon; so Robin followed the King to the wars")
shot(2, 8, ["robin_old", "little_john"], "Wide shot, years later, under the great oak in the greenwood: Robin Hood, grown old, lowers his old bugle horn from his lips. Out of the thicket on the left bursts Little John, older and grey-bearded, twigs falling about him, and flings himself at Robin's feet.",
     narration="Out he burst from the covert, at last, a shower of little broken twigs falling about him, and, without pausing a moment, rushed forward and flung himself at Robin's feet.", refs_extra=["greenwood"])
shot(3, 8, ["robin_old"], "Medium close-up, new angle: old Robin Hood, tears in his eyes, looks around the greenwood and says: \"Now, I swear that never again will I leave these dear woodlands. I have been away from them and from you too long.\"",
     dialogue="Now, I swear that never again will I leave these dear woodlands. I have been away from them and from you too long.", speakers=["robin"])
shot(4, 7, ["robin_old", "prioress"], "Medium shot: the thin prioress in black leads old Robin Hood, pale and feverish, up a winding stone stair inside a high round tower, glancing back at him coldly.",
     narration="She led him up the winding stone stair to a room which was just beneath the eaves of a high, round tower; but she would not let Little John come with him.")
shot(5, 13, ["robin_old", "little_john"], "Medium shot in the small round tower room, red sunset light through the open casement: old Robin Hood, white and weak, sits up on the narrow bed held in Little John's arms, his bow in his hands, and says softly: \"Little John, mine own dear friend, and him I love better than all others in the world, mark, I prythee, where this arrow lodges, and there let my grave be digged.\"",
     dialogue="Little John, mine own dear friend, and him I love better than all others in the world, mark, I prythee, where this arrow lodges, and there let my grave be digged.", speakers=["robin"], refs_extra=["kirklees"])
shot(6, 7, ["robin_old", "little_john"], "Medium shot from behind them, looking out through the open casement at the red sky over the forest: supported by Little John, old Robin Hood draws the bowstring to his ear and looses; the arrow flies out of the window toward the distant trees.",
     narration="His old strength seemed to come back to him, and, drawing the bowstring to his ear, he sped the arrow out of the open casement.")
shot(7, 9, ["grave"], "Wide shot at dawn: a single green grave mound beneath a great oak at the edge of the forest, an arrow standing upright in the grass at its head, mist drifting, birds singing. Very slow push-in.",
     narration="And now, dear friend, we also must part, for our merry journeyings have ended, and here, at the grave of Robin Hood, we turn, each going his own way.")


# Review fixes (draft 1): every reshoot states light, setting and continuity explicitly.
FIX = {
 "s01_05": dict(action="Wide shot from behind young Robin's right shoulder in a sunny May forest glade, one continuous shot, no cuts: fifty paces away, alone in the middle of the glade, a single great red hart stands broadside, facing left. Robin draws his yew bow to his ear and looses; the arrow flies straight down the glade and strikes the hart's flank; the hart stumbles, falls onto its side in the grass and lies still. Real time, no slow motion."),
 "s03_01": dict(in_frame=["robin", "little_john"], plates=["log_bridge"], action="Wide shot over Robin Hood's shoulder on a bright summer morning, one continuous shot, no cuts: Robin Hood in the foreground on the left walks away from us down a forest path toward a pebbly brook spanned by a single felled log. Beyond the brook, on dry ground on the far bank, a giant of a man in russet leather walks toward the far end of the log. Both quicken their pace toward their own ends of the log. Nobody enters the water."),
 "s05_05": dict(in_frame=["robin_disguised", "robin_stained", "merry_men"], plates=["greenwood"], action="Medium shot at dusk under the great oak, a campfire and torches glowing orange in the blue evening, one continuous shot, no cuts: the tattered stranger in scarlet (image 1) sits on the mossy roots holding up a shining golden arrow while disguised yeomen laugh around him. He pulls the black patch off his eye and tugs the scarlet rags off over his head; underneath he is dressed all in Lincoln green exactly as image 2, his hair and beard still dark brown."),
 "s05_06": dict(in_frame=["robin_stained"], plates=[], action="Medium close-up at dusk under the great oak, warm firelight on his face, dark blue forest behind: Robin Hood in Lincoln green, his hair and beard still stained dark brown, holds the golden arrow, rubs his brown beard ruefully and laughs: \"Easy come these things away, but walnut stain cometh not so speedily from yellow hair.\""),
 "s06_01": dict(action="Low close shot inside a dim timbered inn by candlelight, one continuous shot, no cuts: a man in a brown friar's gown sits on a bench with his cowl drawn low, hands folded. A big grey house cat rubs against his shins and pushes its head under the hem of the gown, lifting it up to his knee so bright Lincoln-green hose show clearly underneath. The camera stays low on the hem and the green hose."),
 "s07_06": dict(action="Wide shot from behind them on a shady forest road in daylight, where the road bends: on the right the Sheriff rides his horse, on the left Robin Hood in his butcher's apron walks beside him. Ahead of them a herd of dun deer trips across the path from left to right. Robin stops and points ahead at the deer with his right arm. The Sheriff stays on his horse the whole time."),
 "s07_09": dict(action="Close shot at night under the great oak in the dark forest, orange firelight flickering on their faces: Little John pours a heap of silver and gold coins out of a fat purse onto a cloth on the ground and counts them, grinning; behind him the Sheriff sits on a log, watching, miserable."),
 "s10_01": dict(in_frame=["robin_minstrel", "ellen", "sir_stephen"], action="Medium-wide shot indoors inside a small grey stone country church lit by candles, stone walls and an arched window behind, one continuous shot, no cuts: exactly two people stand side by side before the altar, a gap between them: the pale young bride in white on the left and the rich old knight in crimson and fur on the right. From a stone pillar at the left a man in a minstrel's coat fluttering with red and yellow ribbons strides three steps forward and stands between them, facing them. Only one bride, only one old knight."),
 "s10_02": dict(action="Medium shot indoors in the same small grey stone church, candlelit, grey stone walls and an arched window behind, no trees, no sky, no grass: Friar Tuck stands behind the altar facing us and joins the hands of the young minstrel on the left and the bride in white on the right, who smile at each other."),
 "s11_01": dict(clip_volume=0.0),
 "s12_05": dict(clip_volume=0.15),
 "s12_06": dict(in_frame=["king_richard_friar", "robin", "merry_men"], plates=["greenwood"], action="Medium-wide shot under the great oak in the greenwood in afternoon light, one continuous shot, no cuts: on the right stands the tall Black Friar in his black habit, side-on to us, facing left; on the left Robin Hood and the yeomen in Lincoln green stand facing him, all looking at him. He throws his black cowl back onto his shoulders, revealing golden hair and a golden beard: the face of King Richard. He still wears the black habit. Robin and the yeomen freeze, staring at him."),
 "s12_08": dict(in_frame=["king_richard_friar", "robin"], plates=["greenwood"], action="Medium shot under the great oak in the greenwood in afternoon light: King Richard, still in the black friar's habit with the cowl thrown back on his shoulders, golden hair and beard bare, no crown, stands on the right and smiles down at Robin Hood kneeling on the grass on the left, and says warmly: \"Thy danger is past, for hereby I give thee and all thy band free pardon.\" Robin looks up at him, overjoyed."),
 "s13_02": dict(in_frame=["robin_old", "little_john_old"], plates=["greenwood"], action="Wide shot under the great oak in the greenwood, years later, soft afternoon light, one continuous shot, no cuts: old Robin Hood stands on the right, lowering his old bugle horn from his lips. From the thicket on the left the old grey-bearded Little John bursts out, twigs falling about him, runs to Robin and drops to his knees at Robin's feet, clasping Robin's hands."),
 "s13_05": dict(in_frame=["robin_old", "little_john_old"], plates=["kirklees"], action="Medium shot in the small round stone tower room at sunset, red light through an unglazed stone casement open to the sky, bare grey stone walls with nothing hanging on them: old Robin Hood, white and weak, sits up on the narrow bed held in the arms of old grey-bearded Little John, his bow in his hands, and says softly: \"Little John, mine own dear friend, and him I love better than all others in the world, mark, I prythee, where this arrow lodges, and there let my grave be digged.\""),
 "s13_06": dict(in_frame=["robin_old", "little_john_old"], plates=[], action="Medium shot from behind them in the small round stone tower room, looking out through the unglazed stone casement, open to the red sunset sky over the forest: supported by old grey-bearded Little John, old Robin Hood draws the bowstring to his ear and looses; the arrow flies out of the casement toward the distant trees."),
}

FIX["s01_03"] = dict(in_frame=["foresters", "young_robin"], action="Medium shot, reverse angle, from just behind young Robin's right shoulder in a sunny May glade: Robin is a soft blurred shape at the left edge of frame with his back to us. Beneath a great oak the foresters sit in a circle on the grass facing us, ale horns in hand. The biggest forester, a burly black-bearded man in the middle, looks straight at Robin, raises his ale horn and jeers: \"Hulloa, where goest thou, little lad, with thy one-penny bow and thy farthing shafts?\" Only the biggest forester speaks; the others roar with laughter. Robin never turns his face to us.")

# Draft 3: the narrator tells the story in plain modern English (who, why, what is at stake); characters keep the book's voice.
NARR = {
 "s01_01": "England, long ago. A young man named Robin, eighteen years old and the best archer in the land, set out for Nottingham, where the Sheriff had called an archery contest. On the way he met a band of the King's foresters, who guarded the royal deer.",
 "s01_05": "Robin won his bet. But the deer belonged to the King, and a quarrel with the foresters ended in a death. Now Robin was an outlaw, with a price on his head, and he fled into Sherwood Forest.",
 "s01_06": None,
 "s02_01": "Other men joined him in the forest: poor men, and men the law had treated unfairly. Within a year there were a hundred of them. They chose Robin as their leader, and swore to take from the rich and give to the poor.",
 "s03_01": "One day Robin came to a stream crossed by a single narrow log. A giant of a stranger was coming the other way, and neither would step aside.",
 "s03_03": "They fought with wooden staffs, and the stranger knocked Robin into the water.",
 "s03_05": "Robin laughed, and asked the stranger to join the band. His name was John Little, so as a joke the men named the giant Little John. He became Robin's closest friend.",
 "s04_01": "The Sheriff of Nottingham was Robin's great enemy, and he wanted him caught. He sent a tinker into the forest, carrying a warrant for Robin's arrest.",
 "s04_02": None,
 "s04_03": "Robin got the tinker drunk at an inn, and stole the warrant from his pocket.",
 "s04_04": "In the end the tinker joined the band himself.",
 "s05_01": "The Sheriff set a trap: a contest for a golden arrow. Robin came anyway, in disguise.",
 "s05_03": "In rags, with a patch over one eye, Robin beat the best archers in England, and the Sheriff himself handed him the prize, never knowing who he was.",
 "s05_04": None,
 "s05_05": "Back in the forest, Robin threw off his disguise. He had dyed his golden hair brown with walnut juice, and now it would not wash out.",
 "s06_01": "Will Stutely, one of Robin's men, went into town dressed as a friar to spy. But a cat lifted the hem of his robe, his green clothes showed, and he was caught. The Sheriff sentenced him to hang.",
 "s06_02": None,
 "s06_03": "At the gallows, Little John jumped out of the crowd and cut him free, and the whole band carried him home to Sherwood.",
 "s06_04": None,
 "s07_01": "Next, Robin bought a butcher's cart and went to Nottingham market. He sold his meat so cheaply that the whole town crowded round him.",
 "s07_03": "The Sheriff took this butcher for a rich fool, and sat him at his side at a feast, hoping to cheat him.",
 "s07_06": "The Sheriff rode out with him to buy his cattle, straight into Sherwood Forest.",
 "s07_09": "The Sheriff paid for his supper with three hundred pounds, and went home with nothing.",
 "s08_01": "Year by year the band grew, and its fame spread across the land.",
 "s08_02": "A tanner named Arthur a Bland knocked down Little John himself, and was asked to join.",
 "s08_03": "Will Scarlet, Robin's own cousin, came too: a man strong enough to pull a young tree out of the ground.",
 "s08_04": "Midge, the miller's son, blinded Robin and Little John with a bag of flour, and they liked him for it.",
 "s08_05": "And there was Allan a Dale, a young singer, whose sweetheart was about to be married off to a rich old knight. Robin promised to help him.",
 "s08_06": None,
 "s09_01": "Robin had heard of a jolly fighting friar named Tuck, who lived by a river ford, and he went looking for him.",
 "s09_05": "Robin carried the friar back. Then he snatched up the swords, and made the friar carry him over once more. But in the deepest part of the river, the friar threw him in.",
 "s10_01": "Friar Tuck joined the band just in time. At the wedding of Allan's sweetheart, Ellen, to the rich old knight, Robin, dressed as a minstrel, stepped between them and stopped it.",
 "s10_02": "And Friar Tuck married Ellen to Allan instead.",
 "s10_03": "Sir Richard, a good knight, was about to lose his land to a greedy abbot over a debt.",
 "s10_04": "Robin's men broke open a rich man's strongbox, and Robin lent the knight all he needed.",
 "s10_05": "Sir Richard paid back every coin, and became Robin's loyal friend.",
 "s11_01": "There were many more adventures. Little John went begging dressed as a friar, and spent the day singing with three country girls.",
 "s11_02": "Queen Eleanor herself invited Robin to London to shoot in a royal contest, and he won.",
 "s11_03": "But the King's men chased him, and Robin had to run for his life all the way back to Sherwood.",
 "s11_04": "Then the Sheriff hired Guy of Gisbourne to hunt Robin down. Robin outfought him too.",
 "s12_01": "Years passed. King Richard the Lionheart came home from the Crusades, and rode through Nottingham in triumph.",
 "s12_03": "So the King and his knights dressed as monks and rode into Sherwood, hoping to be stopped by the outlaws. They were.",
 "s12_05": "Robin lost a shooting game, and by its rules had to take a punch from the tall friar. It knocked him flat.",
 "s12_06": "Then Sir Richard, Robin's friend, arrived, saw the tall friar's face, and knelt. The friar threw back his hood. It was King Richard himself, and the outlaws fell to their knees.",
 "s12_07": None,
 "s13_01": "The King pardoned them all, and made Robin an earl. Robin left the forest, and followed the King to war in foreign lands.",
 "s13_02": "Many years later Robin came home, old and tired, and blew his horn under the great oak. Little John, now grey, heard it and came running.",
 "s13_04": "Robin fell ill, and went to his cousin, the Prioress of Kirklees, to be healed. But she betrayed him, and he grew weaker and weaker.",
 "s13_06": "With the last of his strength, Robin shot one final arrow from the window.",
 "s13_07": "Little John buried him where it fell. And so ended the life of Robin Hood, the outlaw of Sherwood, who took from the rich and gave to the poor.",
}


# Draft 4: dialogue lines must be complete thoughts (rejoin quotes the book splits with "quoth").
W1 = "Yonder, at the glade's end, I see a herd of deer. I'll hold you twenty marks that I cause the best hart among them to die."
W2 = "Now, who'll buy? Who'll buy?"
W3 = "Five hundred and more horned beasts have I and my brothers, and none of them have we been able to sell."
FIX["s01_04"] = dict(duration=10, dialogue=W1, action="Medium close-up, new angle, in the sunny May glade: young Robin on the forest path, face flushed with anger, looks to the left at the foresters off screen, then turns and points with his bow arm away to the right, down the long glade into the distance, and says hotly: \"" + W1 + "\" Only Robin speaks. One continuous shot, no cuts.")
FIX["s07_02"] = dict(dialogue=W2, action="Medium-wide shot in the busy market of Nottingham in daylight: Robin Hood in his butcher's apron stands behind his stall facing us, meat spread on the bench, clattering his cleaver on his steel, and calls out loudly to the laughing crowd in front of him: \"" + W2 + "\" Only Robin speaks.")
FIX["s07_04"] = dict(duration=9, dialogue=W3, action="Medium two-shot at the Sheriff's high table in the candlelit hall, new angle: Robin Hood in his butcher's apron on the left, three-quarters toward us, leans toward the Sheriff on the right with a merry, secret look and says: \"" + W3 + "\" Only Robin speaks; the Sheriff listens in silence, his greedy eyes widening.")
FIX["s07_05"] = dict(dialogue="May Heaven and its saints preserve us this day from a rogue men call Robin Hood.")
FIX["s09_06"] = dict(dialogue="Let that cool thy hot spirit, if it may.")
NARR_D4 = {
 "s12_03": "So the King and his knights rode into Sherwood dressed as monks. Robin stopped them, and dared the tall friar to a shooting game, with a forfeit for whoever missed.",
 "s12_05": "Robin missed, and paid the forfeit. The tall friar was far stronger than he looked.",
}


# Draft 6: geography a viewer can read (side-on for crossings; camera on the landing side for climbs).
FIX["s03_01"] = dict(in_frame=["robin", "little_john"], plates=["log_bridge"], action="Wide shot on a bright summer morning, the camera low on the grassy near bank, right behind the near end of a single felled log that bridges a pebbly brook: the log runs straight away from us across the water to the far bank. One continuous shot, no cuts: Robin Hood comes in from the left along the dry grassy near bank, stops beside the near end of the log, his back half to us, and looks across. On the far bank a giant of a man in russet leather walks out of the trees to the far end of the log. They stare at each other across the log; then both step up onto their own ends of it at the same moment. Nobody steps into the water; the brook flows under the log from left to right.")
FIX["s11_03"] = dict(in_frame=["robin"], plates=[], action="Wide shot at night outside a high stone castle wall, the camera standing on the grass on the outside, looking at the wall; orange torchlight glows and flickers from beyond the wall, with distant shouts. One continuous shot, no cuts: Robin Hood's hands grip the top of the wall from the far side, then his head and shoulders appear over it; he swings his legs over the top toward us, hangs from the near side for a moment, drops onto the grass on our side, crouches, then sprints away past the camera to the right into the dark. He comes over from the far side and lands on our side.")


FIX["s13_06"] = dict(in_frame=["robin_old", "little_john_old"], plates=[], action="Medium shot from behind them in the small round stone tower room at sunset, one continuous shot, no cuts: old Robin Hood, too weak to stand, sits up on the narrow bed right under the unglazed stone casement, open to the red sunset sky over the forest. Old grey-bearded Little John kneels on the bed behind him and holds him up with both arms around his chest; Little John's hands are empty and he never holds a bow. Robin raises the only bow in the room, draws the single arrow to his ear and looses it out through the casement toward the distant trees, then sinks back against Little John. There is exactly one bow and one arrow in the shot.")

for sc in S:
    for s in sc["shots"]:
        for k, v in FIX.get(s["id"], {}).items():
            if k == "plates" and not v:
                s.pop("plates", None)
            else:
                s[k] = v
        NARR.update(NARR_D4)
        if s["id"] in NARR:
            if NARR[s["id"]]:
                s["narration"] = NARR[s["id"]]
            else:
                s.pop("narration", None)

import math, os, subprocess
for sc in S:
    for s in sc["shots"]:
        a = f"audio/{s['id']}.mp3"
        if s.get("narration") and os.path.exists(a) and s["action"] != "(reused)":
            d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a]))
            s["duration"] = min(15, max(s["duration"], math.ceil(d + 0.8)))
json.dump({"scenes": S}, open("script.json", "w"), indent=2)
n = sum(len(sc["shots"]) for sc in S)
print(n, "shots", sum(s["duration"] for sc in S for s in sc["shots"]), "s")
