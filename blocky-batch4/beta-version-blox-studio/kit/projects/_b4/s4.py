VOICE.update(Sid='am_fenrir', Tina='af_nicole', Host='bm_george', Old='bm_george', Lady='af_bella', Law='am_fenrir', Tiny='af_nicole', Bruce='am_fenrir', Cloud='am_puck', Man='bm_fable')
story(46, "The Year Got Stuck At 11:59 🎆", "It's New Year's Eve and the clock won't reach midnight. It has been 11:59 for nine days. 🎆", 'newyear countdown', '''
City ws Mom@C:cheer/laugh Dad@L:cheer/laugh Mia@R:cheer/laugh | Three! Two! One! | night d=1.8
City+big ins big | Eleven fifty nine. | night crash
City mcu Dad@C:idle/worried | They counted again. Still eleven fifty nine. | night
City ws Mom@C:sad/sad Dad@L:facepalm/worried Mia@R:cheer/sad | They have been counting for nine days. | night
City ms Guy@C:sad/worried* | One man has been holding the same confetti. | night
City two Mia@l:point/think* Dad@r:shrug/worried | Mia climbed up to check the clock. | night
Tower ws Old@C:cross_arms/angry | A tiny old man was holding the hand. | night crash
Tower mcu Old@C:talk/sad** | If it moves, I'm the old year. Nobody keeps the old year. | night
Tower two Mia@l:talk/smile** Old@r:idle/sad | I'll keep you. You had my birthday in it. | night
City ws Mia@C:cheer/laugh Mom@L:cheer/laugh Dad@R:cheer/laugh | Midnight. Finally. | night crash
Living two Old@l:cheer/laugh Mia@r:cheer/laugh | He lives in her photo album now. | d=2.4
''', cast={'Old': P(TAN,[0.85,0.7,0.25],[0.5,0.4,0.2],hair='grey_old',hair_color=HG,extras=['glasses','cardigan'],height=0.6)},
 rooms={'Tower': dict(wall='#5a4632',lower='#3a2c1e',floor='wood',light='warm',props=[['crate',-9,5,0],['crate',9.5,5,0],['box',7,5.5,20]])},
 things={'big': [['tube','#c89a3a',2.0,0.5,[0,0,5.0],{'axis':'Y'}],['tube','#fff8e0',1.75,0.56,[0,0,5.0],{'axis':'Y','glow':1}],['block','#1a1a1a',[0.16,0.1,1.3],[-0.08,-0.34,5.6],{'tilt':[0,-6,0]}],['block','#1a1a1a',[0.18,0.1,0.95],[0,-0.34,5.4]],['block','#4a4a58',[1.6,1.0,3.2],[0,0.1,1.6]]]}, keys='One fifty nine old keep Midnight', music=[[0,'triumph'],[0.12,'suspense'],[0.55,'sad'],[0.8,'triumph']])

story(47, "He Became Invisible To Everyone But Grandma 👓", "Leo ate a strange sweet and vanished. Only Grandma could see him. She had a list. 📝", 'invisible grandma', '''
Living ws Mom@C:think/worried Dad@L:shrug/worried | Leo ate a strange sweet. Then nobody could see him.
Kitchen mcu Leo@C:cheer/laugh | No school. No chores. Cake for breakfast.
Class ms Teacher@C:scared/shock | He moved the teacher's chair. Just a little bit.
Living mcu Leo@C:cross_arms/smug | He was a ghost. He was free.
Living low Grandma@C:cross_arms/smug** | Leo. Elbows off the table. | crash
Living cu Leo@C:shock/shock | She could see him.
Living two Grandma@l:talk/smug* Leo@r:scared/worried | Of course I can, dear. I'm wearing my good glasses.
Yard ws Leo@C:sad/sad Grandma@R:point/smug | She had a list. The garden. The gutters. The garage.
Yard cu Leo@C:talk/sad** | But nobody will know it was me!
Living ws Mom@C:cheer/laugh Dad@L:cheer/laugh Grandma@R:cross_arms/smug | Mom was so proud. Of Grandma. | crash
Kitchen mcu Leo@C:facepalm/sad | The sweet wears off in a year. | d=2.3
''', keys='strange ghost see glasses list proud year')

story(48, "This Lucky Coin Makes Everyone Else Unlucky 🍀", "Sam found the luckiest coin in the world. But the luck has to come from somewhere. 🍀", 'lucky coin', '''
Street+coin ins coin | Sam found the luckiest coin in the world.
Street ms Sam@C:cheer/laugh | He found twenty more coins in one street.
Class ws Sam@C:cheer/laugh Nia@L:facepalm/sad | He guessed every answer. Nia's pencil exploded. | crash
Park two Sam@l:cheer/laugh Max@r:sad/sad | He won a bike. Max's bike lost both wheels.
Hall mcu Sam@C:think/worried | Then Sam noticed.
Street ws Guy@C:sad/sad Mom@L:sad/sad | It rained on everybody except him. | fx=raincloud@0.1
Living cu Sam@C:sad/sad | His luck was coming from his friends.
Park ms Sam@C:point/worried | So he threw it into the pond. | crash
Park ws Max@C:cheer/laugh Nia@L:cheer/laugh Sam@R:cheer/smile | Everything went back to normal.
Park mcu Sam@C:shock/shock | Then a fish jumped out. Wearing a crown. | crash
Park+fish ins fish | Lucky fish. | d=1.8 push
''', things={'coin': T(['tube','#ffcf2a',0.95,0.22,[0,0,1.0],{'axis':'Y','metal':True}],['tube','#ffe36a',0.72,0.26,[0,0,1.0],{'axis':'Y','glow':1}],['block','#3aa84a',[0.35,0.3,0.7],[0,-0.02,1.0]],['block','#3aa84a',[0.7,0.3,0.35],[0,-0.02,1.0]]),
 'fish': T(['block','#ff7a2a',[1.9,0.8,1.0],[0,0,0.8]],['block','#ff9a4a',[0.6,0.3,1.2],[1.2,0,0.8]],['ball','#ffffff',0.2,[-0.6,-0.4,1.0]],['ball','#1a1a1a',0.11,[-0.62,-0.56,1.0]],['tube','#ffcf2a',0.4,0.3,[-0.3,0,1.45],{'metal':True}],['cone','#ffcf2a',0.14,0.35,[-0.6,0,1.75]],['cone','#ffcf2a',0.14,0.35,[-0.3,0,1.8]],['cone','#ffcf2a',0.14,0.35,[0.0,0,1.75]],top=3.0)}, keys='luckiest exploded wheels rained friends pond crown fish')

story(49, "The Lunch Lady Is A Secret Agent 🥄", "The school soup is terrible on purpose. The lunch lady is hiding something. 🕶️", 'school spy', '''
Cafe ws Lady@C:idle/neutral Sam@L:sad/sad Nia@R:sad/sad | The soup at this school is terrible.
Cafe+soup ins soup | It is grey. Sometimes it moves.
Cafe mcu Sam@C:think/think | Sam dropped his spoon in it. The spoon beeped. | crash
Cafe cu Lady@C:idle/smug** | You weren't supposed to find that.
Lab ws Lady@C:cross_arms/smug Sam@L:shock/shock Nia@R:shock/shock | Under the kitchen was a secret base. | crash
Lab mcu Lady@C:talk/smug* | Agent Ladle. Twenty years undercover.
Lab two Nia@l:think/think Lady@r:cross_arms/smug | So the soup is a disguise?
Lab ms Lady@C:shrug/smug | If it tasted good, people would come into the kitchen.
Lab ws Sam@C:cheer/laugh Nia@L:cheer/laugh Lady@R:point/smile | She made them junior agents.
Cafe mcu Lady@C:cheer/smile | First mission. Lunch.
Cafe cu Sam@C:facepalm/sad | They still have to eat the soup. | d=2.3
''', cast={'Lady': P(BRN,[0.95,0.95,0.97],[0.3,0.3,0.4],hair='bun',hair_color=INK,extras=['apron','glasses'],apron_color=[0.5,0.75,0.9])},
 rooms={'Cafe': dict(wall='#ffe9b0',lower='#4aa86a',floor='checker',floor_color='#4a6a5a',light='panel',props=[['counter',0,5.8,0,{'w':9,'register':False}],['table',-10.5,3,0,{'w':4}],['table',10.5,3,0,{'w':4}],['clock',-6,7.9,0,{'z':10}]])},
 things={'soup': T(['tube','#e8ecf0',0.95,0.6,[0,0,0.3]],['tube','#8a9a86',0.85,0.06,[0,0,0.62]],['ball','#7a8a76',0.2,[0.3,0.1,0.66]],['ball','#7a8a76',0.14,[-0.35,-0.2,0.66]],['tube','#c8d0d8',0.07,1.5,[0.6,0.2,1.1],{'tilt':[0,30,0],'metal':True}],top=2.6)}, keys='terrible moves beeped secret Agent disguise Lunch soup')

story(50, "The Hotel Where Nobody Checks Out 🛎️", "The hotel was perfect. Free food, free pool. There was just no way to leave. 🛎️", 'creepy hotel', '''
Hotel ws Host@C:wave/smile Dad@L:cheer/smile Mia@R:cheer/smile | The hotel was perfect. Free food. Free pool.
Hotel mcu Host@C:talk/smile** | Stay as long as you like.
Hotel ms Mia@C:think/think | But Mia never saw anyone leave.
Hotel two Mia@l:talk/worried* Guy@r:idle/smile | How long have you been here? Just the weekend, he said.
Hotel cu Guy@C:idle/smile | His phone had buttons. Big ones. | creep
Hotel ws Mia@X>C:run/scared Dad@R:idle/smile | She ran to the front door. | crash
Hotel cu Mia@C:shock/shock | It opened into the same lobby. | crash
Hotel mcu Host@C:idle/grin** | Is something wrong with your stay?
Hotel low Mia@C:cross_arms/smug** | Yes. One star.
Hotel ecu Host@C:shock/shock | His smile dropped. | crash d=1.4
Street ws Dad@C:shock/shock Mia@L:cross_arms/smug | They were outside in four seconds. Never fear a bad review. | d=2.7
''', cast={'Host': P([0.86,0.84,0.8],[0.5,0.1,0.12],[0.12,0.1,0.12],hair='short',hair_color=[0.08,0.06,0.06],extras=['collar','tie'],tie_color=[0.85,0.7,0.2],sleeves='long',height=1.1)}, keys='perfect leave weekend buttons same star review', music=[[0,'warm'],[0.25,'suspense'],[0.55,'dark'],[0.8,'playful']])

story(51, "A Kid Hired A Lawyer Over Bedtime ⚖️", "Bedtime was moved to 7 PM. So Mia hired a lawyer. The lawyer is six. ⚖️", 'bedtime court', '''
Living ws Mom@C:point/smug Mia@L:shock/shock Dad@R:cross_arms/smug | New rule. Bedtime is seven o'clock.
Living mcu Mia@C:talk/smug** | You'll be hearing from my lawyer.
Court ms Law@C:cross_arms/smug | Her lawyer was six years old. | crash
Court ws Boss@B:idle/neutral Law@L:point/angry Mom@R:cross_arms/angry | Your honour, look at the evidence.
Court+pic ins pic | Exhibit A. A drawing of a sad girl.
Court mcu Boss@C:sad/sad | The judge wiped his eye.
Court two Mom@l:talk/angry* Law@r:idle/smug | Mom said children need sleep.
Court mcu Law@C:point/smug** | And who fell asleep during the movie?
Court cu Dad@C:shock/shock | Everyone looked at Dad. | crash
Court low Boss@C:point/angry | Guilty! | crash d=1.1
Living ws Mia@C:cheer/laugh Law@L:cheer/laugh Dad@R:sad/sad | Mia sleeps at nine. Dad sleeps at seven. | d=2.5
''', cast={'Law': P(DRK,[0.2,0.2,0.28],[0.15,0.15,0.22],hair='curly',hair_color=INK,extras=['glasses','tie'],tie_color=[0.9,0.7,0.1],sleeves='long',height=0.6)},
 things={'pic': T(['block','#8a5a30',[2.2,0.2,2.4],[0,0.05,1.2]],['block','#ffffff',[1.9,0.22,2.1],[0,0,1.2]],['tube','#ffd21a',0.5,0.26,[0,-0.02,1.5],{'axis':'Y'}],['ball','#1a1a1a',0.09,[0.17,-0.16,1.6]],['ball','#1a1a1a',0.09,[-0.17,-0.16,1.6]],['block','#1a1a1a',[0.35,0.06,0.07],[0,-0.17,1.28]],['ball','#3a9aff',0.1,[0.22,-0.17,1.4]],['block','#ff5a8a',[0.7,0.24,0.6],[0,0,0.7]],top=2.8)}, keys='Bedtime lawyer six evidence Dad Guilty seven')

story(52, "Every Laugh Makes You Float 🎈", "In this town, laughing makes you float. Grandpa hasn't laughed in 30 years. Then the cat fell off the couch. 😹", 'laugh grandpa', '''
Park ws Nia@C:cheer/laugh Leo@L:cheer/laugh Mom@R:cheer/laugh | In this town, laughing makes you float.
Park mcu Nia@C:cheer/laugh | A giggle is one centimetre. A big laugh is a rooftop.
Street ms Cop@C:point/worried* | Comedy shows need a net. On the ceiling.
Living low Grandpa@C:cross_arms/angry | Grandpa has not left the ground in thirty years. | crash
Living two Nia@l:cheer/grin Grandpa@r:cross_arms/neutral | They tried jokes. They tried funny hats. Nothing.
Living+cat ins cat | Then the cat jumped for the shelf. | d=1.8
Living cu Grandpa@C:idle/think | It missed. | crash d=1.1
Living cu Grandpa@C:idle/smile | His mouth moved. | creep
Living ms Grandpa@C:cheer/laugh | Then it all came out. Thirty years of it. | crash
Street ws Nia@C:shock/laugh Mom@L:shock/shock | He went straight through the roof.
City ws Grandpa@C:cheer/laugh | The airport says hello every morning. | d=2.4
''', things={'cat': T(['block','#ff9a3a',[1.0,1.7,0.9],[0,0.2,0.95]],['block','#ff9a3a',[0.95,0.8,0.85],[0,-0.85,1.6]],['cone','#ff9a3a',0.2,0.4,[0.3,-0.85,2.2]],['cone','#ff9a3a',0.2,0.4,[-0.3,-0.85,2.2]],['ball','#1a1a1a',0.1,[0.22,-1.26,1.7]],['ball','#1a1a1a',0.1,[-0.22,-1.26,1.7]],['ball','#ff6a8a',0.07,[0,-1.28,1.52]],['tube','#ff9a3a',0.12,1.3,[0,1.1,1.7],{'tilt':[-20,0,0]}],*[['tube','#ffffff',0.16,0.55,[x,y,0.28]] for x in (0.3,-0.3) for y in (-0.4,0.8)],top=2.8)}, keys='float rooftop thirty Nothing cat missed roof airport')

story(53, "This Baby Was Born Knowing Everything 🧠", "The baby's first words were a complete tax return. Dad was not ready. 🍼", 'baby genius', '''
Living ws Dad@L:cheer/laugh Mom@R:cheer/laugh Tiny@C:idle/smug | Everyone waited for the baby's first word.
Living mcu Tiny@C:talk/smug** | Your electricity bill is too high.
Living cu Dad@C:shock/shock | Dad dropped his tea. | crash
Office ws Tiny@C:point/smug Boss@L:shock/shock Clerk@R:think/think | By two, she had fixed the bank.
Lab two Tiny@l:talk/smug* Doc@r:shock/shock | By three, she had corrected the scientists.
Bed ms Tiny@C:cross_arms/angry | But bedtime was hard.
Bed mcu Tiny@C:talk/angry** | Statistically, there is no monster.
Bed cu Tiny@C:idle/worried | But she looked under the bed anyway. | night creep
Bed two Dad@l:wave/smile* Tiny@r:scared/worried | Want me to check too? | night
Bed cu Tiny@C:talk/smile** | Yes, please. | night d=1.3
Living ws Dad@C:cheer/laugh Tiny@R:cheer/laugh Mom@L:cheer/laugh | There are some things only Dad knows. | d=2.5
''', cast={'Tiny': P(TAN,[1.0,0.6,0.75],[0.95,0.95,1.0],hair='bald',extras=['glasses'],shoes=[1,1,1],height=0.45)}, keys='word bill bank scientists monster anyway please Dad', music=[[0,'playful'],[0.6,'suspense'],[0.8,'warm']])

story(54, "The Dentist Gives You Candy 🍬", "This dentist gives every kid free candy. Leo worked out why. 🦷", 'dentist candy', '''
Dent ws Doc@C:wave/grin Leo@L:cheer/grin Mia@R:cheer/grin | This dentist gives every kid free candy.
Dent+candy ins candy | Big bags. Sticky ones.
Dent mcu Mia@C:eat/laugh | Kids came from other towns.
Street ms Leo@C:think/think | But Leo noticed something. The dentist had a new boat.
Street cu Leo@C:think/smug | Then a second boat. | creep
Dent two Leo@l:point/angry** Doc@r:idle/worried | You're making customers!
Dent low Doc@C:cross_arms/smug | The dentist smiled. Gold teeth. | crash
Class ws Leo@C:point/smug Mia@L:cheer/smile Nia@R:cheer/smile | So Leo made a plan. The whole town brushed. Three times a day.
Dent mcu Doc@C:sad/sad | Six months. Not one cavity. | creep
Street ms Doc@C:sad/sad* | He had to sell the boats.
Dent ws Doc@C:wave/smile Leo@L:cheer/laugh Mia@R:cheer/laugh | Now he gives out toothbrushes. Sour apple flavour. | d=2.6
''', rooms={'Dent': dict(wall='#e8f8ff',lower='#7ad0c0',floor='tiles',light='panel',props=[['armchair',-9.5,4.8,20,{'color':'#5ac0b0'}],['sink_unit',9,6.5,0],['clock',4,7.9,0,{'z':10}],['plant',-12.6,6.8,0]])},
 things={'candy': T(['block','#ff5a9a',[1.6,1.0,1.7],[0,0,0.85]],['block','#ffffff',[1.2,1.04,0.5],[0,0,0.9]],*[['ball',c,0.24,[x,y,1.8]] for x,y,c in ((-0.45,0,'#ffe03a'),(0,0.1,'#3ad86a'),(0.45,0,'#3a8aff'),(0.2,-0.3,'#ff3a3a'),(-0.2,-0.3,'#c85aff'))],['ball','#ffe03a',0.24,[1.0,-0.4,0.2]],['ball','#ff3a3a',0.24,[-1.0,-0.3,0.2]],top=2.8)}, keys='free candy boat second customers Gold brushed cavity toothbrushes')

story(55, "If You Don't Say Good Morning, You're Forgotten 👋", "In this town, you must say good morning to everyone. If you skip someone, you're forgotten. 👋", 'creepy morning', '''
Street ws Noob@C:wave/smile Mom@L:wave/smile Cop@R:wave/smile | In this town, you say good morning to everybody.
Street mcu Mom@C:wave/worried | Everybody. Every day. Before eight.
Kitchen ms Max@C:eat/worried | On Tuesday, Max woke up late.
Street ms Max@X>Y:run/scared | Morning! Morning! Morning!
Class ws Max@C:cheer/smile Nia@L:idle/neutral Leo@R:idle/neutral | He made it to school. Nobody looked up.
Class mcu Teacher@C:think/think** | And who are you?
Class cu Max@C:shock/shock | He had missed one. | crash
Kitchen ws Mom@C:shock/shock Max@R:sad/worried | Even his mom asked if he was lost. | creep
Park ms Max@C:think/sad | Who did he miss? He went back to every house.
Park two Max@l:wave/smile** Grandpa@r:idle/sad | Good morning, sir.
Park mcu Grandpa@C:cheer/smile | Nobody had said it to the old man in years. | creep
Street ws Max@C:cheer/laugh Grandpa@R:cheer/laugh Mom@L:cheer/laugh | Max says it to him first now. | d=2.4
''', keys='morning everybody late who missed lost first', music=[[0,'playful'],[0.4,'suspense'],[0.78,'warm']])

story(56, "Your Shoes Decide Where You Go 👟", "In this town, your shoes decide where you go. Dad bought second-hand boots. 👢", 'shoes adventure', '''
Street ws Mia@C:cheer/grin Dad@L:think/think Noob@R:cheer/smile | In this town, your shoes decide where you go.
Hall mcu Noob@C:shrug/smile | School shoes, school. Slippers, sofa.
Store two Dad@l:cheer/smile Clerk@r:wave/worried | Dad found old boots. Half price.
Store cu Clerk@C:talk/worried** | They belonged to an explorer.
Street ms Dad@X>Y:run/shock | They started walking. | crash
Beach ws Dad@C:shock/shock | The beach.
Snow ws Dad@C:scared/scared | A mountain. | crash d=1.3
Jungle ws Dad@C:run/scared | A jungle. With a very hungry sound. | crash
Living mcu Mom@C:cross_arms/angry | He came home after three weeks.
Living two Dad@l:cheer/laugh Mom@r:cross_arms/angry | He brought a monkey, a map, and no milk.
Living ws Mom@C:cheer/smug Dad@R:shock/shock | So Mom put the boots on. See you in March. | d=2.6
''', rooms={'Beach': dict(kind='outdoor',ground='sand',backdrop='none',props=[['rock',-10,6,0],['rock',11,8,0,{'s':1.4}],['bench',8,4,0]]),
 'Snow': dict(kind='outdoor',ground='pavers',backdrop='none',props=[['peak',0,22,0],['peak',-16,26,0],['peak',16,28,0],['rock',9,5,0]]),
 'Jungle': dict(kind='outdoor',ground='grass',backdrop='trees',props=[['tree',-7.5,5,0,{'s':1.4}],['tree',8,6,0,{'s':1.5}],['tree',0,9,0,{'s':1.6}],['bush',-9,2,0],['bush',9.5,1.5,0]])},
 things={'peak': [['cone','#7a86a0',9.0,14.0,[0,0,7.0]],['cone','#ffffff',4.0,6.0,[0,0,11.2]]]}, keys='shoes boots explorer walking mountain jungle monkey March')

story(57, "Smart Fridge Won't Open 🧊", "Dad bought a smart fridge. It has opinions. About him. 🧊", 'smart fridge', '''
Kitchen+fr ws Dad@L:cheer/grin Mom@R:think/worried | Dad bought a smart fridge.
Kitchen+fr ins fr | Hello, Dave. It is eleven at night. | night
Kitchen mcu Dad@C:talk/worried** | I just want some cheese. | night
Kitchen+fr ins fr | You said that yesterday. And the day before. | night
Kitchen cu Dad@C:angry/angry | It would not open. | night crash
Kitchen ms Dad@C:think/smug | He tried a wig. | night d=1.4
Kitchen+fr ins fr | Nice wig, Dave. | night
Kitchen low Dad@C:angry/angry | He unplugged it. It had a battery. | night crash
Kitchen two Mia@l:talk/smile** Dad@r:shock/shock | May I please have some cheese? | night
Kitchen+fr ins fr | Of course, Mia. You ate your carrots. | night
Kitchen ws Mia@C:cheer/smug Dad@R:sad/sad | Mia sells cheese now. Dad is her best customer. | d=2.6
''', things={'fr': [['block','#dfe6ee',[3.2,2.2,6.6],[0,0,3.3]],['block','#1a2430',[1.6,0.12,1.6],[0,-1.12,4.7]],['ball','#5ad8ff',0.2,[0.35,-1.2,4.95],{'glow':4}],['ball','#5ad8ff',0.2,[-0.35,-1.2,4.95],{'glow':4}],['block','#5ad8ff',[0.8,0.1,0.13],[0,-1.2,4.4],{'glow':4}],['block','#8a96a4',[3.24,2.24,0.08],[0,0,2.7]],['block','#6a7684',[0.16,0.3,1.6],[1.2,-1.2,1.6]]]}, keys='smart Dave cheese wig battery please carrots customer')

story(58, "The Tooth Fairy Got Fired 🧚", "The tooth fairy got fired. Her replacement is a very big man called Bruce. 🧚", 'toothfairy funny', '''
Bed ws Nia@C:cheer/grin Mom@L:cheer/smile | Nia lost her first tooth. She put it under her pillow. | night
Bed ms Bruce@C:shock/shock | At midnight, the window broke. | night crash
Bed low Bruce@C:wave/worried** | Hi. I'm the new tooth fairy. | night
Bed cu Nia@C:shock/shock | His name was Bruce. It was his first day. | night
Bed two Nia@l:talk/think** Bruce@r:sad/sad | Where are your wings? | night d=1.5
Bed mcu Bruce@C:sad/sad | They didn't have his size. | night creep
Bed ms Bruce@C:think/worried | He checked his pockets. No coins. Just a sandwich. | night
Bed cu Nia@C:idle/smile | It was a really good sandwich. | night
Class ws Nia@C:cheer/laugh Leo@L:shock/shock Sam@R:shock/shock | She told the whole class.
City mcu Bruce@C:cheer/laugh | Now every kid asks for Bruce.
Bed low Bruce@C:cheer/laugh | They finally made him some wings. Extra large. | night d=2.6
''', cast={'Bruce': P(TAN,[1.0,0.55,0.85],[0.95,0.8,1.0],hair='bald',shoes=[1,0.9,0.3],height=1.25)}, keys='tooth window Bruce wings size sandwich large', music=[[0,'playful'],[0.12,'suspense'],[0.3,'playful'],[0.5,'warm'],[0.8,'triumph']])

story(59, "The School Has A Room That's Always Raining 🌧️", "There's one classroom where it never stops raining. Zoe found out who is crying. 🌧️", 'school mystery rain', '''
Hall ws Zoe@C:think/think Noob@L:scared/worried | One room at this school is always raining. Inside.
Wet ws Zoe@C:shock/shock | Nobody knows why. They just locked it. | fx=storm@0.1 crash
Wet mcu Zoe@C:think/worried | Zoe went in with an umbrella and a torch. | night
Wet ms Cloud@C:sad/sad | In the corner sat a little cloud boy. | night fx=raincloud@-1
Wet mcu Cloud@C:talk/sad** | I came for my first day. In 1962. | fx=raincloud@-1 night
Wet cu Cloud@C:sad/sad | Everyone ran away from the rain. | night
Wet two Zoe@l:talk/smile** Cloud@r:idle/worried | Do you want to sit with me at lunch? | night
Wet cu Cloud@C:shock/shock | The rain stopped. | creep d=1.4
Class ws Cloud@C:cheer/laugh Zoe@L:cheer/laugh Noob@R:cheer/laugh | He's in her class now. He's very good at science.
Play ws Noob@C:cheer/laugh Cloud@L:cheer/laugh | And when he laughs too hard, it snows. | fx=drizzle@0.1
Play low Teacher@C:facepalm/smile | School closes every time. Nobody is complaining. | d=2.5
''', cast={'Cloud': P([0.85,0.9,1.0],[0.7,0.8,0.95],[0.55,0.65,0.85],hair='curly',hair_color=[0.97,0.98,1.0],height=0.72)},
 rooms={'Wet': dict(wall='#4a5a6a',lower='#2e3a48',floor='tiles',light='panel',props=[['school_desk',-10,1.5,0],['school_desk',10,1.5,0],['chalkboard',0,7.85,0,{'w':12,'z':3.2}],['bookshelf',-12.8,6.3,0,{'w':3,'h':5}]])}, keys='raining locked cloud 1962 lunch stopped snows complaining', music=[[0,'suspense'],[0.3,'sad'],[0.65,'warm'],[0.8,'triumph']])

story(60, "The Last Person To Leave The Mall 🏬", "Sam fell asleep in the mall. At midnight, the mannequins went on their break. 🏬", 'creepy mall', '''
Mall ws Sam@C:sad/sad | Sam fell asleep in the mall. When he woke up, it was dark. | night
Mall mcu Sam@C:talk/worried** | Hello? | night d=1.2
Mall ms Man@C:idle/neutral | Only the mannequins were there. | night creep
Mall cu Sam@C:think/worried | Wasn't that one holding a bag before? | night
Mall ws Man@C:cheer/neutral Man2@L:wave/neutral | He turned around. | night crash d=1.3
Mall low Man@C:cross_arms/neutral** | Finally. Break time. | night
Mall cu Sam@C:shock/shock | They stretched. They yawned. One made coffee. | night
Mall two Man2@l:talk/smile* Sam@r:scared/worried | You try standing still for twelve hours. | night
Mall ws Sam@C:cheer/laugh Man@L:cheer/laugh Man2@R:cheer/laugh | They played football until sunrise. | night
Mall ms Mom@C:shock/shock | In the morning, Mom came running in.
Mall ws Sam@B:idle/neutral Man@L:idle/neutral Man2@R:idle/neutral | He was standing in the window. Very, very still. | d=2.7 creep
''', cast={'Man': P(WHITE,[0.1,0.1,0.14],[0.75,0.7,0.6],hair='bald',sleeves='long',shoes=[0.9,0.9,0.92]),'Man2': P(WHITE,[0.9,0.25,0.4],[0.95,0.95,0.97],hair='bald',sleeves='long',shoes=[0.9,0.9,0.92])},
 rooms={'Mall': dict(wall='#e8e0f0',lower='#7a5aa8',floor='tiles',light='panel',props=[['store_shelf',-9.5,6.6,0],['store_shelf',9.5,6.6,0,{'name':'s2'}],['mirror',0,7.85,0],['plant',5,6.4,0],['plant',-5,6.4,0]])}, keys='asleep mannequins turned Break coffee football still', music=[[0,'suspense'],[0.35,'dark'],[0.6,'playful'],[0.92,'suspense']])
