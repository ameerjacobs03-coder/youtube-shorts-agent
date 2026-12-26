story(1, "New Year's Resolutions Are The Law 📜", "In this town, your New Year's resolution becomes the law. Dad said he'd run every day. He did not mean it. 🏃",
 'newyear resolution', '''
Living ws Dad@C:cheer/grin* Mom@L:cheer/laugh Mia@R:cheer/laugh | In this town, your New Year's resolution becomes the law.
Living mcu Dad@C:talk/smug** | This year, I will run every single day!
Living cu Mia@R:idle/smug | He was joking.
Street low Cop@C:cross_arms/angry | The police were not. | crash
Street ws Dad@X>R:run/scared Cop@Y:point/angry | Day one. Five in the morning. Run, Dad.
Living two Mom@l:talk/grin* Mia@r:think/think | Mom had promised to say yes more.
Living mcu Mia@R:cheer/laugh | So Mia asked for a horse. And a second horse.
Yard+horse ins horse | Meet Kevin. | crash d=1.4
Yard ms Leo@C:cross_arms/smug | Leo's resolution? Do absolutely nothing.
Living low Leo@C:idle/smug Cop@R:wave/smile | He has been a perfect citizen since January.
Street mcu Dad@C:sad/sad* | Dad has one question. How long is a year? | d=2.4 creep
''', things={'horse': [['block','#8a5a30',[1.6,3.4,1.6],[0,0,2.6]],['block','#8a5a30',[0.9,1.0,1.9],[0,-1.9,3.9]],['block','#7a4a26',[0.9,1.7,0.9],[0,-2.4,4.8]],
 ['block','#2a1a10',[0.3,1.4,1.8],[0,-1.3,4.3]],['tube','#6a4020',0.28,1.9,[0.5,-1.2,0.95]],['tube','#6a4020',0.28,1.9,[-0.5,-1.2,0.95]],
 ['tube','#6a4020',0.28,1.9,[0.5,1.2,0.95]],['tube','#6a4020',0.28,1.9,[-0.5,1.2,0.95]]]}, keys='law joking run horse Kevin nothing year')

story(2, "Gravity Turns Off At 3 PM 🎈", "At this school, gravity turns off at exactly 3 PM for ten seconds. The new teacher didn't read the sign. 😱",
 'school gravity', '''
Class ws Leo@C:cheer/laugh Nia@L:scared/worried Noob@R:cheer/grin | At this school, gravity turns off at exactly three p m.
Class mcu Nia@C:think/think | Only for ten seconds. But ten seconds is a lot.
Class two Leo@l:cross_arms/smug Noob@r:shrug/smile | So at two fifty nine, everybody grabs a desk.
Class mcu Teacher@C:talk/smile* | Today there was a new teacher.
Hall+sign ins sign | She did not read the sign. | crash
Class ws Nia@C:point/scared* Leo@R:scared/shock | Miss! Hold on to something! | d=1.6
Class cu Teacher@C:talk/smug** | Children, sit down this instant.
Class low Teacher@C:shock/shock | Three o'clock. | crash d=1.3
Class ws Noob@C:cheer/laugh Leo@L:point/laugh Nia@R:cheer/laugh | She taught the rest of maths from the ceiling.
Class ms Teacher@C:facepalm/worried | Then the ten seconds ended.
Class mcu Teacher@C:cross_arms/smug | Now she wears a helmet. And she loves three o'clock. | d=2.4
''', things={'sign': [['block','#ffd23a',[3.4,0.3,2.2],[0,0,3.6]],['block','#d83a3a',[2.8,0.34,0.4],[0,0,4.1]],['block','#2a2a2a',[2.6,0.34,0.25],[0,0,3.5]],
 ['block','#2a2a2a',[2.0,0.34,0.25],[0,0,3.0]],['tube','#8a8a8a',0.15,2.6,[0,0,1.3]]]}, keys='gravity ten three sign ceiling helmet')

story(3, "Whoever Sits In Grandpa's Chair Becomes Grandpa 🪑", "Nobody sits in Grandpa's chair. Because whoever sits in it becomes Grandpa. Then Dad came home tired. 👴",
 'grandpa family', '''
Living+throne ws Grandpa@R:cross_arms/smug Mia@L:scared/worried | Nobody sits in Grandpa's chair.
Living+throne ins throne | Because whoever sits in it, becomes Grandpa.
Living mcu Leo@C:shrug/smug | Leo sat in it once. For one minute.
Living ms Old@C:angry/angry** | Back in my day, we had no pockets!
Living cu Mia@C:shock/shock | It took a week to wear off.
Living+throne ms Dad@L:sad/sad | Then Dad came home. Very tired.
Living ws Mia@C:point/scared* Leo@R:shock/shock | Dad! No! Not that chair! | d=1.5
Living low DadOld@C:cross_arms/smug | Too late. | crash d=1.2
Living two Grandpa@l:talk/angry** DadOld@r:talk/angry | Who touched the heater?
Living mcu Mom@C:facepalm/worried | Now Mom has two of them.
Living ws Mom@C:sad/worried Grandpa@L:angry/angry DadOld@R:angry/angry | They have been arguing about the heater since Tuesday. | d=2.6 creep
''', cast={'Old': look('Leo', hair='grey_old', hair_color=HG, extras=['glasses','cardigan'], shirt=[0.55,0.35,0.25]), 'DadOld': look('Dad', hair='grey_old', hair_color=HG, extras=['glasses','cardigan'], shirt=[0.45,0.4,0.3])},
 things={'throne': [['block','#6a8a4a',[2.6,2.2,1.6],[0,0,0.9]],['block','#5a7a3a',[2.6,0.6,3.6],[0,1.0,2.4]],['block','#4a6a2a',[0.6,2.2,2.3],[-1.4,0,1.2]],['block','#4a6a2a',[0.6,2.2,2.3],[1.4,0,1.2]]]}, keys='chair becomes Grandpa pockets heater two')

story(4, "Never Press Button 13 In This Elevator 🛗", "This building has twelve floors. The elevator has thirteen buttons. Sam pressed it. 😨", 'creepy elevator', '''
Lift ws Sam@C:think/think Nia@L:scared/worried | This building has twelve floors. The elevator has thirteen buttons.
Lift+panel ins panel | Nobody talks about button thirteen.
Lift cu Sam@C:idle/smug | So of course, Sam pressed it. | crash
Lift ms Nia@C:scared/scared | The elevator went down. For four minutes.
Hotel ws Sam@C:idle/worried Nia@R:scared/scared | The doors opened. It looked like their own hallway.
Hotel mcu Nia@C:think/worried | But every clock was going backwards.
Hotel ms Creep@B:wave/smile | And a man waved. Like he knew them. | creep
Hotel ecu Creep@B:idle/grin** | Back so soon?
Lift low Sam@C:scared/scared | Sam hit every button at once. | crash
Hall two Sam@l:cheer/smile Nia@r:cheer/smile | They made it home. Everything was normal.
Lift+panel2 ins panel2 | Except the elevator. It has fourteen buttons now. | d=2.6 creep
''', rooms={'Lift': dict(wall='#8a94a0', lower='#4a525c', floor='tiles', light='panel', props=[['door',0,7.7,0,{'color':'#b8c0c8'}]])},
 things=(lambda p: {'panel': p, 'panel2': p + [['tube','#ff2a2a',0.28,0.24,[0,-0.2,1.35],{'axis':'Y','glow':4}]]})([['block','#c8ccd0',[2.2,0.3,4.4],[0,0,3.4]]]+[['tube','#ffcf5a',0.2,0.2,[(-0.5 if i%2 else 0.5),-0.2,1.8+0.55*(i//2)],{'axis':'Y','glow':2}] for i in range(12)]+[['tube','#ff2a2a',0.28,0.24,[0,-0.2,5.2],{'axis':'Y','glow':4}]]),
 keys='thirteen pressed backwards waved fourteen', music=CREEPY)

story(5, "In This Shop You Pay With Jokes 😂", "In this shop you don't pay with money. You pay with jokes. Dad walked in with 400 dad jokes. 🛒", 'jokes dad', '''
Store ws Clerk@C:talk/smile* Mia@L:cheer/grin Sam@R:think/think | In this shop, you don't pay with money. You pay with jokes.
Store mcu Clerk@C:cross_arms/smug | Small laugh, one apple. Big laugh, whole trolley.
Store ms Sam@C:talk/worried* | Sam told one about a chicken.
Store cu Clerk@C:idle/neutral | Nothing. | d=1.2
Store low Sam@C:sad/sad | He got half a grape.
Store ws Dad@X>C:walk/smug Clerk@R:idle/worried | Then Dad walked in. | crash
Store mcu Dad@C:talk/grin** | What do you call a fake noodle? An impasta!
Store ms Clerk@C:facepalm/laugh | The clerk tried so hard not to laugh.
Store ws Dad@C:cheer/laugh Clerk@R:cheer/laugh Mia@L:facepalm/worried | Dad left with four trolleys and a fridge.
Store mcu Clerk@C:sad/sad | The shop closed down the next day.
Street low Dad@C:cross_arms/smug | Dad is now banned in nine towns. | d=2.4 creep
''', keys='jokes laugh grape impasta fridge banned')

story(6, "Every Friday The Floor Is Lava 🌋", "Every Friday at noon, the floor is lava. For real. Grandma has been training for years. 🔥", 'lava floorislava', '''
Living ws Leo@C:cheer/shock* Mia@L:scared/scared Dad@R:shock/shock | Every Friday at noon, the floor is lava. For real.
Living+lava ins lava | Not pretend lava. Actual lava.
Living two Mia@l:point/smug Leo@r:cheer/grin | Kids are fine. They trained for this their whole lives.
Office low Boss@C:scared/scared | Grown ups are not fine. | crash
Office ms Boss@C:shrug/worried | The boss lives on his desk until Saturday.
Street mcu Cop@C:scared/worried | The police stand on their cars and hope.
Kitchen ws Grandma@X>Y:run/smug | But Grandma? Fridge. Table. Lamp. Window.
Kitchen low Grandma@C:cross_arms/smug | She has not touched a floor since 1987. | crash
Living mcu Dad@C:talk/worried** | How do I get down?
Living two Grandma@l:talk/smug* Dad@r:scared/scared | You don't, dear. Not until you eat your lunch.
Living ws Grandma@C:cheer/laugh Leo@L:cheer/laugh Mia@R:cheer/laugh | She teaches a class now. Mondays. Bring a cushion. | d=2.5
''', things={'lava': [['block','#3a1a10',[5.0,3.4,0.3],[0,0,0.15]],['block','#ff4a0a',[4.4,2.8,0.4],[0,0,0.22],{'glow':0.8}],['ball','#ffb02e',0.5,[1.0,0.4,0.45],{'glow':1}],['ball','#ffb02e',0.35,[-1.2,-0.5,0.45],{'glow':1}],['block','#8a5a30',[1.0,0.8,0.5],[-0.3,0.6,0.7]]]}, keys='lava Friday real Grandma 1987 cushion')

story(7, "Our Dog Can Talk For One Hour 🐶", "Once a year, every pet can talk for one hour. Our dog had a list of complaints. 🐕", 'dog pets', '''
Living+dog ws Mia@L:cheer/laugh Dad@R:cheer/grin | Once a year, every pet can talk for one hour.
Living mcu Mia@C:cheer/grin | Mia waited all year. What would Biscuit say?
Living+dog ins dog | I have a list. | crash
Living two Dad@l:shock/shock Mia@r:idle/shock | A list?
Living+dog ins dog | Number one. Who is a good boy? You keep asking. Nobody answers.
Living cu Dad@C:sad/worried | Fair.
Living+dog ins dog | Number two. You threw the ball. I brought it back. You threw it again.
Living ms Dad@C:facepalm/sad | Dad had no defence.
Living+dog ins dog | Number three. The postman is a very nice man. I just like yelling.
Living mcu Mia@C:think/smile | Then the clock hit one. Ten seconds left.
Living+dog ins dog | I love you. Also, I ate the remote. | d=2.8 creep
''', things={'dog': [['block','#c8873c',[1.3,2.3,1.2],[0,0.2,1.6]],['block','#d89a50',[1.3,1.2,1.2],[0,-1.3,2.7]],['block','#f0d0a0',[0.7,0.5,0.5],[0,-2.0,2.45]],['ball','#1a1a1a',0.15,[0,-2.28,2.6]],
 ['ball','#1a1a1a',0.13,[0.35,-1.92,2.95]],['ball','#1a1a1a',0.13,[-0.35,-1.92,2.95]],['block','#8a5520',[0.25,0.7,0.8],[0.75,-1.2,2.8]],['block','#8a5520',[0.25,0.7,0.8],[-0.75,-1.2,2.8]],['block','#d83a3a',[1.4,0.3,0.3],[0,-0.75,2.05]],
 ['tube','#c8873c',0.22,1.0,[0.4,-0.6,0.5]],['tube','#c8873c',0.22,1.0,[-0.4,-0.6,0.5]],['tube','#c8873c',0.22,1.0,[0.4,1.0,0.5]],['tube','#c8873c',0.22,1.0,[-0.4,1.0,0.5]],['tube','#c8873c',0.14,1.1,[0,1.5,2.5],{'tilt':[-35,0,0]}]]}, keys='talk list good ball yelling love remote')

story(8, "The Principal Is Eight Years Old 👔", "At this school, the principal is eight years old. She runs a very tight ship. Then the teacher was late. 📋", 'school principal', '''
Hall ws Prin@C:cross_arms/smug Teacher@L:scared/worried Boss@R:scared/worried | At this school, the principal is eight years old.
Office mcu Prin@C:talk/smug* | Her name is Miss Penelope. She does not play.
Hall ms Prin@C:point/angry | Rule one. No running. Unless you are being chased.
Hall two Prin@l:point/angry Teacher@r:sad/sad | Rule two. Teachers must finish their vegetables.
Hall ws Teacher@X>C:run/scared Prin@R:cross_arms/angry | Then one morning, a teacher was late.
Office mcu Teacher@C:sad/worried** | My cat ate my car keys.
Office cu Prin@C:idle/smug** | Your cat. | d=1.3
Office low Prin@C:cross_arms/angry | Silence. Eleven seconds of silence. | crash
Office ms Teacher@C:scared/scared | He confessed. There was no cat.
Class ws Teacher@C:sad/sad Leo@L:cheer/laugh Nia@R:cheer/laugh | He wrote sorry on the board a hundred times.
Office mcu Prin@C:cheer/laugh | Then she had to leave early. It was past her nap time. | d=2.6
''', cast={'Prin': P(YEL,[0.15,0.18,0.35],[0.15,0.15,0.25],hair='bun',hair_color=HB,extras=['glasses','collar','tie'],sleeves='long',height=0.68),'Teacher': look('Dad',shirt=[0.4,0.6,0.4],extras=['glasses','tie'])}, keys='eight Penelope late cat silence confessed nap')

story(9, "Kids Can Return Their Parents With A Receipt 🧾", "In this town, you can return your parents if you still have the receipt. Leo found his. 🧾", 'parents family', '''
Shop ws Clerk@C:wave/smile Leo@L:cross_arms/smug Dad@R:shock/shock | In this town, you can return your parents. If you kept the receipt.
Shop+slip ins slip | And Leo had just found his.
Shop mcu Clerk@C:talk/smile** | And what is wrong with this one?
Shop cu Leo@C:talk/angry* | He sings in the car. He says no to pizza.
Shop two Dad@l:sad/sad Leo@r:cross_arms/smug | Any damage? Yes. His knees make a noise.
Shop low Clerk@C:point/grin | So they gave Leo a brand new dad. | crash
Living ms Robot@C:idle/smile** | Hello, son. Bedtime is five p m.
Living cu Leo@C:shock/shock | Five? | d=1.2
Living ws Robot@C:point/neutral Leo@R:sad/sad | Dinner is plain rice. Fun is on Thursdays.
Shop ws Leo@X>C:run/scared Clerk@R:shrug/smile | Leo ran back so fast he lost a shoe.
Street two Dad@l:cheer/laugh Leo@r:cheer/laugh | Dad sang the whole way home. | d=2.4
''', rooms={'Shop': dict(wall='#ffe2b0', lower='#d8562a', floor='tiles', light='panel', props=[['counter',0,5.6,0,{'w':8}],['store_shelf',-10,6.6,0],['store_shelf',10,6.6,0,{'name':'sh2'}]])},
 things={'slip': T(['block','#ffffff',[1.0,0.1,2.0],[0,0,1.05]],*[['block','#3a3a3a',[0.7,0.12,0.09],[0,0,1.75-0.25*i]] for i in range(6)],['block','#d83a3a',[0.8,0.13,0.2],[0,0,0.25]])}, keys='return receipt pizza knees new five rice sang')

story(10, "The Statue In The Park Moves At Night 🗿", "Every night, the statue in the park moves one step. Zoe worked out where it was going. 🌙", 'creepy statue', '''
Park ws Zoe@L:point/worried Max@R:shrug/smug Statue@B:idle/neutral | Every night, the statue in the park moves one step.
Park mcu Max@C:cross_arms/smug | Max said statues don't walk.
Street two Zoe@l:talk/worried* Max@r:idle/smug | So Zoe drew chalk around its feet.
Park ms Statue@C:idle/neutral | Next morning, the chalk was empty. | crash
Bed mcu Zoe@C:think/think | She put every step on a map. | night
Bed cu Zoe@C:shock/shock | It was one straight line. | night
Street ws Statue@C:idle/neutral | The statue was going to her house. | night creep
Bed low Zoe@C:scared/scared | Last night, she heard stone on the stairs. | night
Bed ms Statue@B:point/neutral | It was standing at her door. Holding something. | night push
Bed+ball2 ins ball2 | Her ball. She lost it in the park last summer.
Park ws Zoe@l:wave/laugh Statue@r:wave/smile | It just wanted to give it back. | d=2.6 creep
''', cast={'Statue': P([0.55,0.57,0.6],[0.5,0.52,0.55],[0.45,0.47,0.5],hair='short',hair_color=[0.5,0.52,0.55],shoes=[0.42,0.44,0.47],sleeves='long',height=1.15)},
 things={'ball2': T(['ball','#ff4a4a',0.8,[0,0,0.8]],['tube','#ffffff',0.82,0.25,[0,0,0.8]])}, keys='statue moves chalk empty line house stairs ball', music=[[0,'suspense'],[0.5,'dark'],[0.85,'warm']])

story(11, "The Vending Machine Gives What You Need 🥤", "This vending machine doesn't give you what you want. It gives you what you need. 👀", 'school vending', '''
Hall+vend ws Sam@L:point/grin Nia@R:think/think | This vending machine never gives you what you want.
Hall+vend ins vend | It gives you what you need.
Hall mcu Sam@C:cheer/grin | Sam pressed chips.
Hall cu Sam@C:idle/worried | He got a toothbrush. | crash d=1.4
Hall ms Nia@C:think/smile | Nia pressed cola. She got an umbrella.
Street ms Nia@C:cheer/laugh | Two minutes later, it poured. | fx=raincloud@0.1
Hall ws Sam@L:cheer/shock Nia@C:cheer/laugh Max@R:cheer/grin | Now the whole school was in line.
Hall mcu Teacher@C:talk/smug* | The teacher pressed coffee.
Hall ms Teacher@C:idle/shock | She got a plane ticket. To a beach. | crash
Hall two Max@l:point/grin Sam@r:idle/smile | Then Max pressed chocolate.
Hall cu Max@C:shock/scared | He got a helmet. Why did he get a helmet? | d=2.6 push
''', things={'vend': [['block','#d83a3a',[3.4,2.2,6.4],[0,0,3.2]],['block','#1a2a3a',[2.2,0.2,4.2],[-0.4,-1.1,3.9]]]+[['block',c,[0.4,0.3,0.6],[-1.1+0.7*(i%3),-1.25,2.6+1.2*(i//3)],{'glow':1}] for i,c in enumerate(['#ffcf3a','#3ad86a','#3a8ad8','#ff8a3a','#c83ad8','#3ad8d8','#ffffff','#ffe03a','#ff5a8a'])]+[['block','#ffcf5a',[0.5,0.2,1.2],[1.2,-1.1,4.2],{'glow':3}],['block','#1a1a1a',[2.4,0.25,0.7],[-0.2,-1.1,1.0]]]}, keys='want need toothbrush umbrella beach helmet')

story(12, "Dad's 'Five Minutes' Is Actually Five Hours ⏰", "Dad said he'd be ready in five minutes. In this house, that's a legal measurement. 😂", 'dad family', '''
Living ws Dad@C:wave/smile** Mia@L:facepalm/worried Mom@R:cross_arms/angry | Five more minutes!
Living mcu Mia@C:facepalm/worried | In this house, that means five hours.
Lab ms Doc@C:point/think | Scientists came to study it.
Lab two Doc@l:talk/think* Mom@r:cross_arms/smug | One dad minute equals sixty normal minutes.
Living ms Dad@C:think/smug | He can stretch it further. Just checking one thing.
Living low Mom@C:cross_arms/angry | That one cost us a wedding. | crash
Living cu Mia@C:think/smug | But Mia had an idea.
Living two Mia@l:talk/smug** Dad@r:idle/smile | Dad, dinner is ready in five minutes.
Kitchen ws Dad@X>C:run/grin | He was at the table in one second. | crash
Kitchen mcu Dad@C:sad/sad | He waited five hours.
Kitchen two Mia@l:cross_arms/smug Mom@r:cheer/laugh | Lesson learned. For about five minutes. | d=2.5
''', keys='five minutes hours scientists wedding dinner lesson')

story(13, "Smiling Costs One Coin In This Town 😐", "In this town there is a tax on smiling. Then a baby moved in. 👶", 'smile tax', '''
City ws Cop@C:point/angry Guy@L:idle/neutral Mom@R:idle/neutral | In this town, every smile costs one coin.
City mcu Guy@C:idle/neutral | So nobody smiles. Weddings are terrible.
City two Mom@l:idle/neutral Guy@r:idle/neutral | Birthday parties sound like the dentist.
City low Boss@C:cross_arms/smug | The mayor was getting very rich. | crash
Street ws Baby@C:cheer/laugh Mom@L:shock/shock | Then a baby moved in.
Street mcu Baby@C:cheer/laugh | She smiled at everyone. All day. For free.
Street ms Cop@C:point/worried* | Ma'am, your baby owes nine thousand coins.
Street cu Baby@C:cheer/laugh | Then she smiled at him. | push
Street mcu Cop@C:idle/smile | Oh no. | d=1.2
City ws Cop@C:cheer/laugh Guy@L:cheer/laugh Mom@R:cheer/laugh | It spread through the whole town in an hour.
City low Boss@C:facepalm/sad | The mayor got the bill. He is still paying. | d=2.5
''', cast={'Baby': P(BRN,[1.0,0.8,0.3],[1.0,0.95,0.9],hair='bald',height=0.42,shoes=[1,1,1])}, keys='smile coin baby free nine spread bill')

story(14, "Grandma Is The Best Gamer In The World 🎮", "Leo got destroyed online by a player called Cupcake49. Then he heard the laugh. 🎮", 'gaming grandma', '''
Bed ws Leo@C:angry/angry Sam@R:shock/shock | Leo lost to the same player forty times in a row.
Bed+screen ins screen | The name was Cupcake forty nine.
Bed mcu Leo@C:angry/angry** | Nobody is that good!
Bed two Sam@l:shrug/worried Leo@r:facepalm/sad | Fast. Silent. Never misses.
Bed cu Leo@C:think/think | Then he heard a laugh. Through the wall. | creep
Living ms Grandma@C:cheer/laugh | He opened the door. | crash
Living low Grandma@C:cross_arms/smug** | Hello, dear. Want some more?
Living mcu Leo@C:shock/shock | She had three screens and a gold trophy.
Living two Grandma@l:point/smug Leo@r:idle/worried | She trained him for a month. No snacks. No mercy.
City ws Grandma@C:cheer/laugh Leo@R:cheer/laugh | Together they won the world finals.
Living mcu Grandma@C:talk/smug* | She spent the prize on wool. All of it. | d=2.5
''', things={'screen': T(['block','#1a1a22',[2.6,0.3,1.7],[0,0,1.2]],['block','#3a6aff',[2.3,0.32,1.4],[0,0,1.2],{'glow':2}],['block','#ff5ab0',[0.8,0.36,0.6],[0,0,1.1],{'glow':2}],['block','#ffe03a',[0.9,0.36,0.25],[0,0,1.5],{'glow':2}],top=3.0)}, keys='forty Cupcake laugh trained finals wool')

story(15, "Everyone Gets One Do-Over A Day 🔁", "In this town, everyone gets one do-over a day. Max used his at breakfast. Big mistake. 🔁", 'school doover', '''
Street ws Max@C:cheer/grin Zoe@L:cheer/smile Noob@R:cheer/smile | In this town, everyone gets one do over a day.
Kitchen mcu Max@C:eat/smile | Max burned his tongue at breakfast. Do over! | crash
Kitchen ms Max@C:cross_arms/smug | Perfect toast. Totally worth it.
Hall ws Max@X>C:walk/smug Zoe@R:wave/smile | Then at school, he waved at Zoe.
Hall cu Zoe@C:idle/think | She was waving at someone behind him.
Hall mcu Max@C:shock/shock | Do over? Used it. | crash d=1.5
Class ms Max@C:sad/worried | He called the teacher mom.
Class ws Max@C:facepalm/sad Noob@L:cheer/laugh Leo@R:point/laugh | No do over.
Hall low Max@X>C:run/scared | Then he tripped. Into the trophy cabinet.
Hall two Zoe@l:talk/smile** Max@r:sad/sad | Hey. I still have mine.
Hall ws Max@C:cheer/laugh Zoe@L:cheer/laugh | She used it on him. Now they eat toast together. | d=2.6
''', keys='do-over over toast waved mom trophy mine')
