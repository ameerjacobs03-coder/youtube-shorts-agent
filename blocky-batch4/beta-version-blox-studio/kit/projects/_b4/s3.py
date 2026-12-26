VOICE.update(Im3='bm_george', Max2='am_fenrir', Dust='bm_fable')
story(31, "Every Sock You Lose Goes Somewhere 🧦", "Ever wonder where lost socks go? Mia followed one. It had a job. 🧦", 'socks mystery', '''
Bed ws Mia@C:think/worried Leo@R:shrug/smile | Mia lost one sock every single week.
Bed mcu Mia@C:think/smug | So one night, she stayed awake and watched. | night
Bed+sock ins sock | At midnight, a sock stood up. | night crash
Bed cu Mia@C:shock/shock | And walked out of the room. | night d=1.6
Street ms Mia@X>Y:walk/think | She followed it down the road. | night
City ws Suit@C:cross_arms/smug Suit2@L:wave/smile | To a city. Full of lost socks. | crash
City mcu Suit@C:talk/smile** | Finally! A career!
City two Mia@l:shock/shock Suit@r:cross_arms/smug | They had jobs. They had houses. One was a mayor.
City mcu Suit2@C:sad/sad** | We were tired of feet.
City ms Mia@C:sad/think | Fair enough, she thought.
Bed ws Mia@C:shrug/smile Mom@L:facepalm/worried | Now Mia wears sandals. Out of respect. | d=2.5
''', cast={'Suit': P([0.95,0.95,0.98],[0.95,0.95,0.98],[0.95,0.95,0.98],hair='bald',extras=['tie'],shoes=[0.85,0.2,0.2],sleeves='long',height=0.75),'Suit2': P([0.35,0.6,0.95],[0.35,0.6,0.95],[0.35,0.6,0.95],hair='bald',shoes=[1.0,0.85,0.2],sleeves='long',height=0.75)},
 things={'sock': [['block','#f4f4fa',[0.8,0.9,2.0],[0,0.2,1.5]],['block','#f4f4fa',[0.8,1.7,0.7],[0,-0.2,0.45]],['block','#d83a3a',[0.84,0.94,0.25],[0,0.2,2.2]],['block','#d83a3a',[0.84,0.94,0.25],[0,0.2,1.75]],['block','#d83a3a',[0.84,0.5,0.72],[0,-0.85,0.45]],['ball','#1a1a1a',0.1,[0.18,-0.28,1.35]],['ball','#1a1a1a',0.1,[-0.18,-0.28,1.35]]]}, keys='sock midnight city career feet sandals')

story(32, "One Wish A Day, But It Costs A Snack 🍩", "In this town you get one wish a day. It costs you your favorite snack forever. 🍩", 'wish snack', '''
Park+well ins well | This well gives you one wish. But it takes your favorite snack. Forever.
Park ws Max@C:cheer/grin Zoe@L:think/worried Sam@R:cheer/smile | Max wished for a mansion. Goodbye, chips.
Park mcu Sam@C:cheer/laugh | Sam wished to fly. Goodbye, chocolate.
Play ws Sam@C:cheer/laugh Max@R:cross_arms/smug | They had everything.
Living mcu Max@C:sad/sad | But movie night was just water. | crash
Living two Sam@l:sad/sad Max@r:sad/sad | Flying is fine. But have you had chocolate?
Park ms Zoe@C:cross_arms/smug | Then Zoe walked up to the well.
Park cu Zoe@C:talk/smug** | My favorite snack is broccoli.
Park+well ins well | The well took all the broccoli in the world. | crash
Park ws Zoe@C:cheer/laugh Max@L:cheer/laugh Sam@R:cheer/laugh | Every kid on earth cheered.
Park low Zoe@C:cross_arms/smug | Her wish? Everyone gets their snacks back. | d=2.6 push
''', things={'well': [['tube','#8a8a94',1.5,1.8,[0,0,0.9]],['tube','#2a6ad8',1.25,0.1,[0,0,1.85],{'glow':2}],['tube','#6a4226',0.14,3.6,[-1.4,0,3.2]],['tube','#6a4226',0.14,3.6,[1.4,0,3.2]],['cone','#b03a2a',2.2,1.4,[0,0,5.6]]]}, keys='wish snack chips fly chocolate broccoli back')

story(33, "The Bus Driver Never Stops 🚌", "The new bus driver has never been late. Because he has never stopped. 🚌", 'schoolbus driver', '''
Street+bus ins bus | The new bus driver has never been late.
Street ws Noob@C:shock/shock Nia@L:shock/shock Leo@R:run/scared | Because he has never stopped.
Street mcu Nia@C:talk/worried* | You have to jump on.
Street ms Noob@X>Y:run/scared | You also have to jump off.
Bus ws Dre@C:cross_arms/smug Leo@L:scared/scared Nia@R:scared/scared | Nobody knows his name. Nobody knows his face.
Bus mcu Leo@C:talk/scared** | Sir, that was my house. And my school.
Bus cu Dre@C:idle/smug** | We have a schedule. | creep
Bus ms Nia@C:think/think | Nia stood up. She pressed the little stop button.
Bus low Dre@C:shock/shock | He hit the brakes. | crash d=1.4
Bus mcu Dre@C:sad/smile** | Twelve years. Nobody ever pressed it.
Street ws Dre@C:cheer/laugh Nia@L:cheer/laugh Leo@R:cheer/laugh | He got off. He stretched. He went home to his wife. | d=2.6
''', cast={'Dre': P(BRN,[0.3,0.4,0.55],[0.15,0.15,0.2],hair='cap',cap_color=[0.15,0.2,0.35],hair_color=INK,extras=['tie','glasses'])},
 rooms={'Bus': dict(wall='#ffcf3a', lower='#3a3a44', floor='concrete', light='panel', windows=[-8,0,8], props=[['chair',-10,3.5,0],['chair',10,3.5,0],['chair',-6.5,5.5,0],['chair',6.5,5.5,0]])},
 things={'bus': [['block','#ffc21a',[7.5,3.0,3.2],[0,0,2.6]],['block','#1a2a3a',[6.6,0.2,1.1],[0,-1.5,3.4]],['block','#1a1a1a',[7.6,3.1,0.25],[0,0,2.2]],['tube','#1a1a1a',0.75,0.5,[-2.4,-1.4,0.75],{'axis':'Y'}],['tube','#1a1a1a',0.75,0.5,[2.4,-1.4,0.75],{'axis':'Y'}],['block','#d83a3a',[0.7,0.3,0.7],[3.0,-1.55,2.6]]]}, keys='late stopped jump schedule button brakes Twelve wife')

story(34, "Whoever's Tallest Is Always Right 📏", "In this town, the tallest person is always right. So Mia bought some very big shoes. 👠", 'tall family', '''
Living ws BigBro@C:cross_arms/smug Mia@L:angry/angry Mom@R:shrug/worried | In this town, whoever is tallest is always right.
Living low BigBro@C:talk/smug** | Penguins are fish.
Living mcu Mia@C:angry/angry | They are not. But he's taller. So now they are.
Class ws Teacher@C:point/sad BigBro@R:cross_arms/smug | The school had to change all the books.
Bed mcu Mia@C:think/smug | So Mia started building.
Street ws Mia@C:walk/smug Noob@L:shock/shock | Boxes on her shoes. Then stairs on the boxes.
Living low MiaBig@C:cross_arms/smug | Guess who's tallest now. | crash
Living two MiaBig@l:talk/smug* BigBro@r:shock/shock | Penguins are birds. And you do the dishes. Forever.
Kitchen ms BigBro@C:sad/sad | He did the dishes.
Street ws MiaBig@C:cheer/laugh | Then she walked outside, feeling amazing.
Street ws Tall@C:idle/smile MiaBig@L:shock/shock | And met the giraffe man. | crash d=2.6
''', cast={'BigBro':look('Leo',height=1.08,shirt=[0.9,0.3,0.2],hair='curly'),'MiaBig':look('Mia',height=1.3),'Tall':P([1.0,0.8,0.35],[0.95,0.7,0.25],[0.7,0.45,0.15],hair='spiky',hair_color=[0.5,0.3,0.1],height=1.75)}, keys='tallest right Penguins building dishes giraffe')

story(35, "The Class Pet Is A Dragon 🐉", "Other classes have a hamster. Class 4B has a dragon. It was Sam's turn to feed it. 🔥", 'dragon school', '''
Class+drag ws Teacher@L:point/smile Sam@R:scared/scared | Other classes have a hamster. This class has a dragon.
Class+drag ins drag | His name is Gerald.
Class mcu Teacher@C:talk/smile** | Feed him at noon. Never at one minute past.
Class cu Sam@C:scared/worried | This week, it was Sam's turn.
Hall ws Sam@X>C:run/scared | He forgot. It was twelve oh four. | crash
Class ws Leo@C:run/scared Nia@L:scared/scared | Smoke. Everywhere. | fx=smoke@0.1
Class two Sam@l:scared/scared Teacher@r:cross_arms/angry | The homework was gone. All of it. Burnt.
Class ws Leo@C:cheer/laugh Nia@L:cheer/laugh Sam@R:shock/shock | The class went silent. Then they went crazy.
Hall low Sam@C:cross_arms/smug | They carried Sam around like a king.
Class mcu Teacher@C:cross_arms/smug** | I have copies.
Class+drag ins drag | Gerald had seconds. | d=2.4 push
''', things={'drag': [['block','#3aa84a',[1.7,2.6,1.6],[0,0.3,1.5]],['block','#3aa84a',[1.2,1.3,1.1],[0,-1.4,2.9]],['block','#4ac85a',[0.9,0.7,0.6],[0,-2.2,2.7]],['cone','#ffcf3a',0.2,0.6,[0.4,-1.1,3.7]],['cone','#ffcf3a',0.2,0.6,[-0.4,-1.1,3.7]],['ball','#1a1a1a',0.13,[0.35,-2.06,3.15]],['ball','#1a1a1a',0.13,[-0.35,-2.06,3.15]],
 ['block','#ff8a3a',[1.8,1.2,0.15],[1.5,0.5,2.8],{'tilt':[0,-35,0]}],['block','#ff8a3a',[1.8,1.2,0.15],[-1.5,0.5,2.8],{'tilt':[0,35,0]}],['block','#ffe08a',[1.1,0.1,1.0],[0,-1.03,1.4]],['tube','#2a8a3a',0.32,0.9,[0.55,-0.6,0.45]],['tube','#2a8a3a',0.32,0.9,[-0.55,-0.6,0.45]]]}, keys='dragon Gerald noon forgot Smoke homework king copies')

story(36, "The Babysitter Has One Rule 🕯️", "The new babysitter only has one rule: if you hear knocking from inside the closet, knock back. 😨", 'creepy babysitter', '''
Dark ws Sit@C:idle/smile Mia@L:idle/think Leo@R:idle/worried | The new babysitter only has one rule. | night
Bed+closet ins closet | If you hear knocking from the closet, knock back. | night
Bed two Mia@l:scared/worried Leo@r:shrug/smug | Leo laughed. Then it knocked. | night
Bed+closet ins closet | Knock. Knock. Knock. | night crash d=1.6
Bed mcu Mia@C:scared/scared | Mia knocked back. Three times. It went quiet. | night
Bed ms Leo@C:cross_arms/smug | The next night, Leo didn't. | night
Bed cu Leo@C:idle/worried | Knock. Knock. Knock. | night creep
Bed low Leo@C:shock/shock | The door opened. | night crash d=1.3
Bed+closet ms Kid@C:sad/worried** | Rude. I just wanted to say hi. | night
Bed ws Kid@C:cheer/laugh Mia@L:cheer/laugh Leo@R:cheer/laugh | It was a very lonely monster. Now they play cards. | night
Dark ecu Sit@C:idle/grin** | That's not the closet I meant. | night d=2.4 push
''', cast={'Sit': P([0.9,0.86,0.82],[0.2,0.15,0.25],[0.12,0.1,0.15],hair='long',hair_color=[0.08,0.06,0.1],sleeves='long'),'Kid': P([0.5,0.35,0.8],[0.6,0.45,0.9],[0.4,0.28,0.65],hair='spiky',hair_color=[0.3,0.9,0.7],height=0.7)},
 things={'closet': [['block','#7a5230',[3.6,1.6,6.0],[0,0.3,3.0]],['block','#8f6238',[1.65,0.15,5.4],[-0.86,-0.55,3.0]],['block','#8f6238',[1.65,0.15,5.4],[0.86,-0.55,3.0]],['ball','#ffcf5a',0.16,[-0.2,-0.7,3.0]],['ball','#ffcf5a',0.16,[0.2,-0.7,3.0]]]}, keys='rule closet Knock opened lonely cards meant', music=[[0,'suspense'],[0.55,'dark'],[0.78,'playful'],[0.92,'dark']])

story(37, "You Can Buy Weather At The Shop ☀️", "In this town, you buy your weather at the shop. Dad bought the cheap sunshine. 🌦️", 'weather shop', '''
Wshop ws Clerk@C:talk/smile Dad@L:think/smile Mom@R:point/smile | In this town, you buy your weather at the shop.
Wshop+sun ins sun | One jar of sunshine, twelve coins.
Wshop two Clerk@l:talk/smile* Dad@r:shock/shock | Twelve? Dad found one in the sale bin.
Wshop mcu Clerk@C:shrug/worried** | It's a little bit expired.
Yard ws Dad@C:cheer/laugh Mom@L:cheer/smile Mia@R:cheer/laugh | They opened it at Mia's birthday party. Sunshine!
Yard cu Dad@C:idle/smug | For six minutes.
Yard ms Dad@C:shock/shock | Then it snowed. | crash fx=drizzle@0.1
Yard low Mom@C:cross_arms/angry | Then it rained sideways. | fx=storm@0.1
Yard ws Dad@C:scared/scared | Then it did all of it. At once. | fx=bigstorm@0.1 crash
Yard mcu Mia@C:cheer/laugh | Best. Party. Ever.
Wshop ws Leo@C:cheer/grin Nia@L:cheer/grin Clerk@R:shock/smile | Now every kid wants the expired one. | d=2.5
''', rooms={'Wshop': dict(wall='#bfe4ff', lower='#ffffff', floor='tiles', light='panel', props=[['store_shelf',-9.5,6.6,0],['store_shelf',9.5,6.6,0,{'name':'s2'}],['counter',0,5.6,0,{'w':6}]])},
 things={'sun': T(['tube','#cfeaff',0.9,1.7,[0,0,0.85]],['ball','#ffd21a',0.65,[0,-0.45,0.9],{'glow':3}],['tube','#8a5a30',0.8,0.3,[0,0,1.85]],top=2.4)}, keys='weather sunshine Twelve expired snowed Party')

story(38, "Every Dad In Town Has A BBQ War 🍖", "Two dads. One fence. One summer. This is the great barbecue war. 🔥", 'bbq dads', '''
Yard ws Dad@L:cross_arms/smug Guy@R:cross_arms/smug | Two dads. One fence. Zero peace.
Yard+grill ins grill | It started with one sausage.
Yard mcu Dad@C:talk/smug** | Smells a bit burnt over there, Steve.
Yard low Guy@C:angry/angry | Steve bought a bigger grill. | crash
Yard ms Dad@C:cheer/grin | Dad bought a grill with wheels. And a radio.
Street ws Guy@C:cheer/laugh Cop@L:shock/shock | Steve's grill needed a parking permit.
Yard two Dad@l:point/angry Guy@r:point/angry | By August, you could see the smoke from space.
Yard ms Mom@C:cross_arms/angry | Then Mom came outside. | crash d=1.4
Yard mcu Mom@C:talk/angry** | Has anyone eaten?
Yard cu Dad@C:idle/shock | Nobody had eaten. Since June.
Yard ws Dad@C:eat/laugh Guy@L:eat/laugh Mom@R:facepalm/smile | They share one grill now. They argue about the salad. | d=2.6
''', cast={'Guy': P(BRN,[0.9,0.5,0.15],[0.35,0.3,0.25],hair='cap',cap_color=[0.7,0.15,0.15],hair_color=INK,extras=['apron'])},
 things={'grill': [['tube','#22242a',1.4,0.9,[0,0,2.6]],['tube','#ff5a1a',1.25,0.08,[0,0,3.06],{'glow':2}],['block','#8a3a1a',[0.35,1.5,0.35],[-0.5,0,3.25]],['block','#8a3a1a',[0.35,1.5,0.35],[0.1,0,3.25]],['block','#8a3a1a',[0.35,1.5,0.35],[0.7,0,3.25]],['tube','#5a5a64',0.1,2.2,[0.9,0,1.1]],['tube','#5a5a64',0.1,2.2,[-0.9,0,1.1]],['tube','#5a5a64',0.1,2.2,[0,0.9,1.1]]]}, keys='fence sausage burnt bigger space eaten June salad')

story(39, "Who Ate The Last Cookie? 🍪", "Someone ate the last cookie. Detective Nia has four suspects and one crumb. 🔍", 'detective cookie', '''
Kitchen+plate ins plate | Someone ate the last cookie.
Kitchen ms Det@C:cross_arms/smug | Detective Nia took the case. | crash
Kitchen ws Dad@L:scared/worried Leo@C:shrug/worried Grandpa@R:idle/smile | Three suspects. One crumb.
Living two Det@l:point/angry* Dad@r:scared/scared | Where were you at four o'clock?
Living cu Dad@C:talk/scared** | I was eating a different cookie!
Living mcu Leo@C:talk/worried* | Leo was at football. His alibi was solid.
Living two Det@l:think/think Grandpa@r:idle/smile | Grandpa was asleep. He's always asleep.
Kitchen cu Det@C:think/think | Then she looked at the crumb. Raisin. | creep
Kitchen mcu Det@C:shock/shock | Only one person in this house likes raisin.
Bath ms Det@C:shock/shock | She looked in the mirror. | crash
Bed ws Det@C:facepalm/sad | She sleepwalks. Case closed. | night d=2.4
''', cast={'Det': look('Nia',shirt=[0.7,0.55,0.35],pants=[0.35,0.28,0.2],hair='cap',cap_color=[0.6,0.45,0.28],sleeves='long')},
 things={'plate': T(['tube','#ffffff',1.1,0.12,[0,0,0.06]],['tube','#dfe6ee',0.8,0.06,[0,0,0.14]],['ball','#b0703a',0.13,[0.2,-0.1,0.2]],top=2.6)}, keys='last Detective crumb different asleep Raisin mirror sleepwalks')

story(40, "DO NOT PRESS THE BUTTON 🔴", "There's a big red button in the middle of town. The sign says do not press. It never says why. 🔴", 'button mystery', '''
City+btn ins btn | There is a big red button in the middle of town.
City ws Mom@L:scared/worried Cop@C:point/angry Sam@R:think/smug | The sign says: do not press. It never says why.
City mcu Cop@C:talk/angry* | Guards watch it all day and all night.
City two Sam@l:think/think Zoe@r:shrug/worried | Some say it ends the world.
City ms Grandpa@C:talk/worried* | Some say it turns off the sun.
City low Sam@C:run/scared | Then Sam's ball bounced. | crash d=1.5
City+btn ins btn | Click. | crash d=1.1
City ws Mom@L:scared/scared Cop@C:scared/scared Sam@R:scared/scared | Everyone hit the floor.
City cu Cop@C:scared/think | Nothing happened. Then they heard music.
City ws Chef@C:cheer/laugh Mom@L:shock/smile Sam@R:cheer/laugh | Every shop in town said: free pancakes!
City mcu Boss@C:facepalm/sad | The mayor had known for thirty years. He just hates sharing. | d=2.8
''', things={'btn': [['block','#ffcf1a',[3.0,3.0,1.8],[0,0,0.9]],['block','#1a1a1a',[3.04,3.04,0.3],[0,0,1.2]],['tube','#8a8a94',1.1,0.3,[0,0,1.95]],['tube','#ff1a1a',0.9,0.6,[0,0,2.3],{'glow':2}]]}, keys='button press why world Click Nothing pancakes sharing')

story(41, "Imaginary Friends Are Real Here 🫧", "In this town everybody can see your imaginary friend. Dad still has his. 🫧", 'imaginary friend', '''
Play ws Zoe@C:cheer/laugh Im@R:cheer/laugh Noob@L:wave/smile | In this town, everyone can see your imaginary friend.
Play mcu Im@C:wave/grin | This is Zoe's. His name is Blob.
Class ws Teacher@C:point/worried Im@L:cheer/laugh Im2@R:wave/smile | The classroom is very full.
Living two Zoe@l:talk/smile* Dad@r:idle/smug | Grown ups say they don't have one.
Kitchen mcu Zoe@C:think/think | But at night, Zoe heard talking in the kitchen. | night
Kitchen ws Dad@L:eat/smile Im3@R:eat/smile | It was Dad. And a very old knight. | night crash
Kitchen cu Dad@C:shock/shock** | You weren't supposed to see him. | night
Kitchen mcu Im3@C:talk/smile** | I have protected this man since he was four. | night
Kitchen ms Dad@C:sad/smile | He never left. He just got quiet. | night
Street ws Im3@C:cheer/laugh Im@L:cheer/laugh Zoe@R:cheer/laugh | Now the knight walks Zoe to school.
Street low Im@C:shock/scared | Blob is a bit scared of him. | d=2.4
''', cast={'Im':P([0.4,0.9,0.85],[0.4,0.9,0.85],[0.3,0.75,0.75],hair='bald',height=0.62),'Im2':P([1,0.5,0.8],[1,0.6,0.85],[0.9,0.4,0.7],hair='spiky',hair_color=[1,0.9,0.3],height=0.6),'Im3':P([0.8,0.82,0.88],[0.6,0.63,0.7],[0.45,0.47,0.55],hair='grey_old',hair_color=[0.7,0.72,0.8],sleeves='long',height=1.05)}, keys='imaginary Blob knight protected quiet scared', music=[[0,'playful'],[0.45,'warm'],[0.85,'playful']])

story(42, "Your Own Number Is Calling You 📞", "Max's phone rang at midnight. The caller was his own number. 📞", 'creepy phone', '''
Bed ws Max@C:idle/worried | At midnight, Max's phone rang. | night
Bed+phone ins phone | It was his own number. | night push
Bed cu Max@C:talk/scared** | Hello? | night d=1.2
Bed ecu Max@C:idle/scared | A voice said: don't go to the kitchen. | night creep
Bed mcu Max@C:think/worried | It was his voice. | night d=1.6
Hall2 ms Max@C:scared/scared | Then he heard the fridge open. | night crash
Hall2 low Max@X>C:walk/scared | He went anyway. Of course he did. | night
Kitchen ws Max2@C:eat/shock | Someone was eating his birthday cake. | night
Kitchen cu Max2@C:idle/shock | It was him. | night crash d=1.3
Kitchen two Max2@l:talk/worried** Max@r:shock/shock | I told you not to come. | night
Kitchen mcu Max2@C:talk/smug* | Tomorrow, you find the time machine. And you get hungry. | night d=2.8
''', cast={'Max2':look('Max',shirt=[0.95,0.4,0.2],extras=['glasses'])}, rooms={'Hall2':dict(wall='#4a5a78',lower='#2a3246',floor='wood',light='warm',props=[['picture',-5,7.9,0],['picture',5,7.9,0],['door',0,7.7,0,{'color':'#6a4a30'}],['plant',12,5,0]])},
 things={'phone': T(['block','#1a1a22',[1.1,2.0,0.18],[0,0,0.1]],['block','#5aff9a',[0.95,1.7,0.1],[0,0,0.18],{'glow':2}],['block','#ffffff',[0.7,0.2,0.1],[0,0.4,0.22]],['tube','#ff3a3a',0.16,0.1,[0.25,-0.5,0.24],{'glow':2}],['tube','#1ab04a',0.16,0.1,[-0.25,-0.5,0.24],{'glow':2}],top=2.4)}, keys='midnight own kitchen fridge him Tomorrow hungry', music=[[0,'suspense'],[0.5,'dark'],[0.85,'playful']])

story(43, "The Slowest Runner Wins 🐌", "At this school the slowest runner wins. Leo trained his whole life for this. 🐌", 'race sports', '''
Play ws Leo@C:cross_arms/smug Nia@L:cheer/smile Noob@R:cheer/smile | At this school, the slowest runner wins.
Play mcu Coach@C:point/angry | Ready. Steady. Go. | crash
Play ws Leo@C:idle/neutral Nia@L:idle/neutral Noob@R:idle/neutral | Nobody moved. | creep d=2
Play cu Nia@C:idle/worried | Nia blinked too hard. Disqualified.
Play mcu Noob@C:idle/scared | Day two. Noah's nose got itchy.
Play low Noob@C:shock/shock | He leaned forward. He was out. | crash
Play ms Leo@C:cross_arms/smug | Leo only had one rival left.
Play+snail ins snail | Gary.
Play two Coach@l:think/worried* Leo@r:idle/worried | Day nine. They were both still at the start.
Play cu Leo@C:shock/shock | Then Mom shouted: dinner! | crash
Play+snail ins snail | Congratulations, Gary. | d=2.2 push
''', cast={'Coach':P(BRN,[0.9,0.2,0.2],[0.15,0.15,0.2],hair='cap',cap_color=[0.9,0.2,0.2],hair_color=INK)}, things={'snail': T(['block','#d8b070',[0.8,2.0,0.45],[0,0,0.25]],['tube','#a85a2a',0.7,0.6,[0,0.25,0.95],{'axis':'X'}],['tube','#d88a4a',0.4,0.66,[0,0.25,0.95],{'axis':'X'}],['block','#d8b070',[0.6,0.6,0.7],[0,-0.9,0.7]],['tube','#d8b070',0.06,0.6,[0.18,-0.95,1.3]],['tube','#d8b070',0.06,0.6,[-0.18,-0.95,1.3]],['ball','#1a1a1a',0.13,[0.18,-0.95,1.65]],['ball','#1a1a1a',0.13,[-0.18,-0.95,1.65]],top=2.6)}, keys='slowest moved Disqualified itchy Gary dinner Congratulations')

story(44, "Sarcasm Comes True In This Town 🙄", "In this town, everything you say sarcastically comes true. Zoe found out at breakfast. 🙄", 'sarcasm family', '''
Kitchen ws Zoe@C:cross_arms/smug Mom@L:talk/smile Leo@R:eat/smile | In this town, everything sarcastic comes true.
Kitchen mcu Zoe@C:talk/smug** | Oh great, more porridge. I could eat this forever.
Kitchen low Zoe@C:shock/shock | Forty bowls appeared. | crash
Kitchen+bowls ins bowls | And they kept coming.
Hall two Leo@l:talk/smug** Zoe@r:shock/shock | Wow. Maths. My favorite.
Class ws Leo@C:shock/shock Teacher@L:cheer/laugh | He had maths for eleven hours. | crash
Living mcu Dad@C:facepalm/worried** | Sure, the car will just wash itself.
Street ms Dad@C:cheer/laugh | And it did. Dad was thrilled.
Living cu Zoe@C:think/smug | Then Zoe realised how to use it. | creep
Living mcu Zoe@C:talk/smug** | Oh no. A million coins. How terrible.
Living ws Zoe@C:cheer/laugh Leo@L:cheer/laugh Dad@R:cheer/laugh | They are suffering in their new swimming pool. | d=2.5
''', things={'bowls': T(*[['tube',c,0.55,0.4,[x,y,0.2+0.42*k]] for k in range(4) for x,y,c in ((-0.7,0.3,'#4a9ae8'),(0.7,0.3,'#ff8a5a'),(0,-0.4,'#ffffff'))],*[['tube','#f0e0b8',0.48,0.06,[x,y,1.72]] for x,y in ((-0.7,0.3),(0.7,0.3),(0,-0.4))],top=3.2)}, keys='sarcastic forever Forty favorite wash million terrible')

story(45, "The Clock Skips One Hour Every Day 🕓", "Every day at 4 PM, the clock jumps straight to 5. Sam wanted to know what happens in the missing hour. 🕓", 'creepy clock', '''
Street ws Sam@C:think/think Mom@L:idle/smile Guy@R:idle/smile | Every day at four, the clock jumps straight to five.
Hall mcu Sam@C:think/think | Nobody remembers the hour in between.
Living mcu Dad@C:shrug/smile | People just shrug. Lunch does that.
Hall cu Sam@C:think/smug | So Sam wrote a note on his arm. Stay awake.
Hall+clk ins clk | Four o'clock. | crash d=1.3
Street ws Mom@L:idle/blink Guy@R:idle/blink Sam@C:shock/shock | Everyone stopped. Eyes closed. | creep
Street low Sam@C:scared/scared | Then the doors opened. | crash
Street ws Dust@C:cheer/smile Dust2@R:wave/smile | And the cleaners came out.
Street mcu Dust@C:talk/smile** | Somebody has to tidy the town.
Street two Dust@l:talk/smile* Sam@r:cheer/smile | They fixed the road. They painted the sky.
Hall ws Sam@C:wave/smug | Now Sam helps on Tuesdays. That's why your room is still messy. | d=2.8
''', cast={'Dust':P([0.55,0.85,0.95],[0.95,0.95,1.0],[0.95,0.95,1.0],hair='cap',cap_color=[0.2,0.7,0.8],height=0.9),'Dust2':P([0.95,0.75,0.9],[0.95,0.95,1.0],[0.95,0.95,1.0],hair='cap',cap_color=[0.9,0.4,0.7],height=0.9)},
 things={'clk': [['tube','#5a3a22',1.6,0.5,[0,0,3.6],{'axis':'Y'}],['tube','#fff8e8',1.4,0.54,[0,-0.02,3.6],{'axis':'Y'}],['block','#1a1a1a',[0.14,0.1,1.1],[0,-0.33,4.1]],['block','#1a1a1a',[0.8,0.1,0.14],[0.33,-0.33,3.4],{'tilt':[0,30,0]}],['block','#5a3a22',[1.2,0.6,2.2],[0,0.05,1.1]]]}, keys='four five awake stopped doors cleaners Tuesdays', music=[[0,'suspense'],[0.5,'dark'],[0.68,'playful']])
