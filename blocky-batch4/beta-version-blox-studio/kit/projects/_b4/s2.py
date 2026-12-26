story(16, "Rent A Little Brother For A Day 👦", "Leo rented out his little brother for five coins a day. Business was too good. 💰", 'brother family', '''
Street ws Leo@C:point/grin* Tim@R:idle/smile Mom@L:think/think | Leo started renting out his little brother.
Street+stand ins stand | Five coins a day. No refunds.
Street mcu Mom@C:shrug/smile | A lady rented him to open jars.
Street two Guy@l:cheer/laugh Tim@r:cheer/laugh | A man rented him to win at hide and seek.
Street low Leo@C:cross_arms/smug | By Friday, Leo was rich. | crash
Living mcu Leo@C:cheer/smile | The house was so quiet.
Living cu Leo@C:idle/worried | Really quiet. | creep
Living ms Leo@C:sad/sad | Nobody to blame for the broken lamp.
City ms Leo@X>C:run/worried | He went to get him back.
City two Tim@l:talk/smug** Leo@r:shock/shock | That will be ten coins.
Street ws Tim@C:cross_arms/smug Leo@R:sad/sad | Tim runs the business now. Leo is on sale. | d=2.6
''', cast={'Tim': look('Leo',shirt=[1.0,0.55,0.15],hair='short',height=0.55)}, things={'stand': [['block','#b07a40',[4.0,1.6,2.6],[0,0,1.3]],['block','#ffffff',[3.4,0.2,1.1],[0,-0.85,1.5]],['block','#d83a3a',[2.6,0.24,0.22],[0,-0.9,1.7]],['block','#d83a3a',[1.8,0.24,0.22],[0,-0.9,1.25]],['tube','#8a5a30',0.12,3.4,[-1.8,0,3.4]],['tube','#8a5a30',0.12,3.4,[1.8,0,3.4]],['block','#ffcf3a',[4.6,2.2,0.3],[0,0,5.2]]]}, keys='brother five rich quiet ten sale')

story(17, "He Found A Remote That Pauses People ⏸️", "Sam found a remote that pauses people. He should have checked the batteries. 🔋", 'remote prank', '''
Living+rem ins rem | Sam found a remote that pauses people.
Kitchen ws Sam@C:point/grin Mom@L:point/angry Dad@R:cheer/laugh | He tried it on his whole family. | crash
Kitchen mcu Mom@C:point/angry | Mom stopped in the middle of a lecture.
Class ms Teacher@C:talk/neutral | At school, he paused the maths test.
Class low Sam@C:cross_arms/smug | He got full marks. And everyone's sandwiches.
Hall mcu Cop@C:shock/shock | He paused the school guard, just to draw a moustache.
Hall ms Sam@C:cheer/laugh | Best day ever.
Living+rem ins rem | Then the batteries died. | crash d=1.5
Living cu Sam@C:shock/scared | Everyone started moving again. All at once.
Living low Mom@C:cross_arms/angry | Mom finished her lecture. It was three hours long.
Living ws Sam@C:sad/sad Mom@L:point/angry* Teacher@R:cross_arms/angry | And there is no fast forward button. | d=2.6
''', things={'rem': T(['block','#22222a',[0.9,2.2,0.4],[0,0,0.2]],['tube','#ff3a3a',0.22,0.14,[0,0.7,0.45],{'glow':3}],['tube','#3ad86a',0.18,0.14,[-0.2,0.1,0.45],{'glow':2}],['tube','#ffe03a',0.18,0.14,[0.2,0.1,0.45],{'glow':2}],['block','#e8e8e8',[0.5,0.3,0.12],[0,-0.5,0.45]],top=2.6)}, keys='pauses test moustache batteries lecture forward')

story(18, "The Mailman Delivers Letters From The Future 📬", "In this town, the mailman brings letters from your future self. Dad's letter had only one word. 📬", 'future mail', '''
Street ws Post@C:wave/smile Dad@R:think/think Mia@L:cheer/grin | In this town, the mailman brings letters from the future.
Street+letter ins letter | They are always from you. To you.
Street mcu Mia@C:cheer/grin | Mia's said: keep practising the piano.
Street ms Leo@C:think/worried | Leo's said: it was the blue wire.
Street mcu Dad@C:idle/smile | Dad's had only one word.
Street cu Dad@C:shock/shock** | Duck. | crash d=1.2
Street low Dad@C:scared/scared | So he ducked. All day. At work. In the bath.
Office two Boss@l:think/think Dad@r:scared/worried | His boss sent him home.
Park ws Dad@C:facepalm/sad Mia@L:think/smile | He sat by the pond, feeling silly.
Park+duck ins duck | And there it was. | d=1.4
Living+duck ws Dad@L:cheer/laugh Mia@R:cheer/laugh | Best pet they ever had. | d=2.5
''', cast={'Post': P(BRN,[0.2,0.35,0.75],[0.2,0.22,0.35],hair='cap',cap_color=[0.2,0.35,0.75],hair_color=INK,extras=['pocket'])},
 things={'letter': T(['block','#fff6e0',[1.9,1.3,0.12],[0,0,0.06]],['block','#d83a3a',[0.4,0.4,0.1],[0,0,0.16]],['block','#d8c8a0',[1.7,0.08,0.05],[0,0.4,0.14]],top=2.6),
 'duck': [['block','#ffd83a',[1.4,2.0,1.1],[0,0,0.95]],['block','#ffd83a',[0.95,0.95,1.0],[0,-0.9,2.0]],['block','#ff8a1a',[0.6,0.5,0.22],[0,-1.55,1.9]],['ball','#1a1a1a',0.11,[0.28,-1.4,2.2]],['ball','#1a1a1a',0.11,[-0.28,-1.4,2.2]],['block','#e8b82a',[0.2,1.2,0.6],[0.78,0.1,1.1]],['block','#e8b82a',[0.2,1.2,0.6],[-0.78,0.1,1.1]],['tube','#ff8a1a',0.14,0.45,[0.35,0,0.22]],['tube','#ff8a1a',0.14,0.45,[-0.35,0,0.22]]]}, keys='future piano blue Duck pond pet')

story(19, "The Baby Runs The Whole Bank 🍼", "The boss of this bank is one year old. Nobody has ever said no to her. 🍼", 'baby boss', '''
Office ws Baby@C:cross_arms/smug Boss@L:scared/worried Clerk@R:scared/worried | The boss of this bank is one year old.
Office mcu Boss@C:talk/worried* | Nobody knows how she got the job.
Office ms Baby@C:point/angry | One clap means yes. Two claps means you're fired.
Office two Clerk@l:talk/worried* Baby@r:idle/neutral | A man asked her for a loan.
Office cu Baby@C:idle/neutral | She stared at him. | creep d=1.6
Office mcu Clerk@C:scared/scared | He started crying.
Office low Baby@C:sad/sad | Then she started crying. | crash
Office ws Boss@C:run/scared Clerk@R:shock/shock | Code milk! Code milk! | d=1.5
Office+bottle ins bottle | Eleven seconds. A new record.
Office ms Baby@C:cheer/laugh | Clap. Loan approved.
Office ws Baby@C:cheer/laugh Boss@L:cheer/laugh Clerk@R:cheer/laugh | The bank made more money than ever. Meetings end at nap time. | d=2.6
''', cast={'Baby': P(YEL,[0.15,0.18,0.35],[0.95,0.95,0.98],hair='bald',extras=['tie'],height=0.45,shoes=[1,1,1])}, things={'bottle': T(['tube','#f4f8ff',0.5,1.5,[0,0,0.75]],['tube','#5ab0ff',0.54,0.3,[0,0,1.6]],['cone','#ffc8a0',0.3,0.6,[0,0,2.0],{'r2':0.12}])}, keys='one fired crying milk clap approved')

story(20, "Mom Has Eyes In The Back Of Her Head 👀", "Everyone says moms have eyes in the back of their head. Leo decided to test it. 🍪", 'mom cookies', '''
Kitchen ws Mom@C:idle/smile Leo@L:think/smug Mia@R:scared/worried | They say moms have eyes in the back of their head.
Kitchen+jar ins jar | Leo decided to test it.
Kitchen mcu Leo@C:idle/smug | Mom was washing up. He reached for a cookie.
Kitchen ms Mom@C:idle/neutral** | Put it back, Leo. | crash
Kitchen cu Leo@C:shock/shock | She didn't even turn around.
Kitchen two Leo@l:think/think Mia@r:shrug/worried | Next night, he wore socks. And a bush.
Kitchen low Mom@C:idle/smug** | Nice bush, Leo.
Living ms Leo@C:angry/angry | He tried from the next room. Then from next door.
Street cu Leo@C:shock/shock | His phone rang. It was Mom. Drop it. | crash
Kitchen mcu Mia@C:talk/smug* | So Mia tried something different.
Kitchen two Mia@l:talk/smile** Mom@r:cheer/laugh | Mom, may I have a cookie? | d=1.8
Kitchen ws Mia@C:eat/laugh Leo@R:facepalm/sad | She got two. | d=2.2
''', things={'jar': T(['tube','#9ad0e8',0.8,1.5,[0,0,0.75]],['tube','#d83a3a',0.85,0.3,[0,0,1.65]],['ball','#d83a3a',0.2,[0,0,1.9]],['ball','#b0703a',0.35,[0.9,-0.4,0.15],{'scale':[1,1,0.4]}])}, keys='eyes cookie back bush phone two')

story(21, "Mondays Are Illegal In This Town 🚫", "In this town, Mondays are illegal. Then somebody woke up early and noticed something. 📅", 'monday school', '''
Street ws Noob@C:cheer/laugh Mom@L:cheer/grin Boss@R:cheer/grin | In this town, Mondays are illegal.
Living mcu Noob@C:cheer/grin | Sunday goes straight to Tuesday. Everyone loves it.
Office ms Boss@C:cheer/laugh | Even the boss sleeps in.
Bed ms Zoe@C:think/worried | But one night, Zoe woke up at midnight. | night
Street ms Zoe@C:idle/shock | And she saw it. Hiding behind a tree. | night creep
Street ws Mon@C:sad/sad | It was Monday. | night crash d=1.3
Street mcu Mon@C:sad/sad** | Nobody ever says hello to me. | night
Street two Zoe@l:talk/smile* Mon@r:idle/smile | So Zoe said hello. | night
Play ws Mon@C:cheer/laugh Zoe@L:cheer/laugh Noob@R:cheer/laugh | They played all day. Monday was actually fun.
Street low Cop@C:point/angry | Then Tuesday got jealous. | crash
Street ws Mon@L:wave/smile Zoe@C:wave/smile Cop@R:cross_arms/angry | Now Mondays are legal. For one hour. After ice cream. | d=2.6
''', cast={'Mon': P(BLU,[0.25,0.35,0.7],[0.2,0.25,0.5],hair='bald',height=0.9)}, keys='Mondays illegal midnight hello fun Tuesday legal')

story(22, "The Lost And Found Has Lost People In It 🧦", "Max went to the lost and found for his jacket. He found a man who had been there since 1994. 😳", 'school lost', '''
Hall ws Max@C:think/worried Teacher@L:point/smile | Max lost his jacket. So he went to the lost and found.
Lost+pile ins pile | Gloves. Hats. One very old sandwich.
Lost ms Guy@C:wave/smile | And a man. | crash d=1.2
Lost mcu Guy@C:talk/smile** | Is it still 1994?
Lost cu Max@C:shock/shock | Max closed the door. Then he opened it again.
Lost ws Guy@C:wave/smile Grandma@L:wave/smile Cop@R:wave/smile | There were more of them.
Lost mcu Grandma@C:talk/smile* | She came in for an umbrella. In spring.
Lost low Cop@C:shrug/worried | He came in to look for her. | crash
Lost ms Max@C:point/smug** | The door is right here.
Lost ws Guy@C:shock/shock Grandma@L:shock/shock Cop@R:shock/shock | Nobody had tried the door.
Street ws Guy@C:cheer/laugh Grandma@L:cheer/laugh Max@R:facepalm/smile | Max never found his jacket. It left with them. | d=2.6
''', rooms={'Lost': dict(wall='#b8a888', lower='#6a5a44', floor='concrete', light='panel', props=[['shelves',-10,6.8,0],['shelves',10,6.8,0],['box',-7,5.5,20],['box',6.5,5.5,-15],['crate',0,6,0]])},
 things={'pile': [['block','#a87a4a',[3.0,2.2,1.4],[0,0,0.7]],['block','#3a8ad8',[1.4,0.9,0.5],[-0.5,0,1.6],{'tilt':[0,15,20]}],['block','#d83a3a',[1.2,0.8,0.5],[0.6,0.2,1.7],{'tilt':[10,-12,-25]}],['tube','#ffcf3a',0.45,0.4,[0.1,-0.4,2.1]],['tube','#ffcf3a',0.7,0.1,[0.1,-0.4,1.95]],['block','#3ad86a',[0.6,0.5,0.4],[1.0,-0.6,1.6]]]}, keys='jacket sandwich 1994 more door left')

story(23, "Your Haircut Decides Your Personality 💇", "In this town, your haircut decides your personality. Dad asked for 'just a trim'. ✂️", 'haircut dad', '''
Salon ws Zed@C:wave/grin Dad@L:idle/smile Sam@R:think/smile | In this town, your haircut decides your personality.
Hall mcu Spike@C:cross_arms/smug | Spiky hair? Rock star.
Class ms Teacher@C:point/smug | A bun? You correct people's spelling.
Office mcu Boss@C:cross_arms/angry | Grey sides? You own the building.
Salon two Dad@l:talk/smile** Zed@r:idle/grin | Just a trim, please.
Salon cu Zed@C:shock/shock | The barber sneezed. | crash d=1.4
Salon low DadB@C:cross_arms/smug | Bald. | crash d=1.1
Living ws DadB@C:cross_arms/smug Mom@L:shock/shock Mia@R:shock/shock | Dad became an action hero.
Street ms DadB@X>Y:run/angry | He saved three cats. They were not in danger.
Living mcu Mom@C:sad/worried | It took four weeks to grow back.
Living two Dad@l:think/smile Mom@r:cheer/smile | Now he's normal Dad. But sometimes, at night, he does a roll. | d=2.7
''', cast={'Zed': P(DRK,[0.9,0.3,0.7],[0.2,0.2,0.25],hair='curly',hair_color=[0.9,0.4,0.9],extras=['apron'],apron_color=[0.1,0.1,0.15]),'Spike':look('Leo',shirt=[0.1,0.1,0.12],hair_color=[1,0.2,0.3]),'DadB':look('Dad',hair='bald',extras=[],shirt=[0.12,0.12,0.14])},
 rooms={'Salon': dict(wall='#ffd6e8', lower='#d83a8a', floor='checker', floor_color='#3a3a3a', light='panel', props=[['mirror',-4.5,7.85,0],['mirror',4.5,7.85,0],['chair',-9,4.5,0],['chair',9,4.5,0],['plant',12.5,6,0]])}, keys='haircut rock spelling trim Bald hero roll')

story(24, "The Whole Town's Wi-Fi Died 📶", "The Wi-Fi died in the whole town. People came outside. They met their own families. 😂", 'wifi internet', '''
Living ws Dad@C:shock/shock Mia@L:shock/shock Leo@R:shock/shock | One morning, the wifi died. In the whole town. | crash
Living+router ins router | No bars. No lights. Nothing.
Street ws Sam@C:scared/worried Nia@L:think/worried Guy@R:shock/shock | People came outside. Some for the first time in years.
Street mcu Guy@C:think/shock** | The sun is so loud.
Living two Dad@l:wave/smile Leo@r:think/think | Dad met his son. Nice kid.
Living mcu Leo@C:talk/shock* | He's taller than his profile picture.
Park ws Nia@C:cheer/laugh Sam@L:cheer/laugh Guy@R:cheer/laugh | They played outside. They talked. They ate dinner together.
Park mcu Mom@C:cheer/smile | It was the best day in ten years.
Living+router ins router | Then the light turned green. | crash d=1.5
Street ws Mom@C:idle/shock | Four seconds later, the street was empty.
Yard low Grandpa@C:cross_arms/smug | Grandpa plugged it back out. Shhh. | d=2.6 push
''', things={'router': T(['block','#f0f0f4',[1.9,1.2,0.4],[0,0,0.2]],['tube','#2a2a30',0.08,1.4,[-0.7,0.4,1.0]],['tube','#2a2a30',0.08,1.4,[0.7,0.4,1.0]],['ball','#3ad86a',0.12,[0,-0.6,0.25],{'glow':4}],['ball','#3ad86a',0.12,[0.35,-0.6,0.25],{'glow':4}],top=2.6)}, keys='wifi outside sun son best green empty Grandpa')

story(25, "This House Adds A Window Every Night 🏚️", "The house on the corner adds one window every night. Then Nia counted the people inside. 🌙", 'creepy house', '''
Lane ws Nia@C:point/worried Leo@R:shrug/smug | The house on the corner adds one window every night.
Lane mcu Leo@C:cross_arms/smug | Nobody lives there. Nobody builds there.
Lane ms Nia@C:think/think | Nia counted. Monday, six. Tuesday, seven.
Lane+win ins win | Every new window had a light on. | night
Lane two Nia@l:scared/worried Leo@r:scared/worried | And someone standing in it. | night creep
Lane cu Leo@C:shock/shock | Hey. That one looks like the mailman. | night
Lane ms Nia@C:scared/scared | Nobody had seen the mailman since Monday. | night crash
Bed ws Nia@C:sad/worried | She ran home and locked the door. | night
Bed mcu Nia@C:idle/smile | In the morning, the house had stopped growing.
Bed ms Nia@C:think/worried | She opened her curtains to look at it.
Lane+win ins win | From the inside. | night d=2.6 push
''', rooms={'Lane': dict(kind='outdoor', ground='grass', backdrop='trees', props=[['house',9,24,0,{'color':'#6a5a7a','roof':'#2a2030'}],['tree',-12,10,0],['fence',-8,8,0,{'w':10}],['lamp_post',-6,5,0]])},
 things={'win': [['block','#4a3a5a',[5.0,0.5,6.4],[0,0.4,3.2]],['block','#ffd88a',[2.6,0.3,3.2],[0,0.05,3.6],{'glow':2}],['block','#1a1420',[0.9,0.2,1.4],[0,-0.14,2.8]],['tube','#1a1420',0.4,0.8,[0,-0.1,3.9]],['block','#2a2030',[0.18,0.3,3.4],[-1.3,-0.1,3.6]],['block','#2a2030',[0.18,0.3,3.4],[1.3,-0.1,3.6]],['block','#2a2030',[2.8,0.3,0.18],[0,-0.1,5.3]],['block','#2a2030',[2.8,0.3,0.18],[0,-0.1,1.95]]]}, keys='window night light mailman stopped inside', music=CREEPY)

story(26, "He Traded A Paperclip For A House 📎", "Sam started with one paperclip. By Friday he had a house. Then he made one more trade. 📎", 'trade school', '''
Class+clip ins clip | Sam started with one paperclip.
Class two Sam@l:talk/smug* Nia@r:think/think | He traded it for a pencil. Then a sandwich.
Hall two Sam@l:point/grin Max@r:cheer/grin | The sandwich became a skateboard.
Street ms Sam@C:cheer/laugh | The skateboard became a bike. The bike became a goat.
Yard ws Guy@R:cheer/laugh Sam@L:cross_arms/smug | A farmer really needed that goat. | crash
City low Sam@C:cross_arms/smug | By Friday, Sam owned a house.
Living ws Mom@C:shock/shock Dad@L:shock/shock Sam@R:cross_arms/smug | His parents had to pay him rent.
Living mcu Sam@C:think/think | But one thing was bothering him.
Class two Nia@l:talk/smug** Sam@r:sad/worried | I still have your paperclip. | crash
Class cu Sam@C:think/worried | It was his lucky paperclip.
Yard ws Nia@C:cross_arms/smug Sam@R:cheer/laugh | Nia has a lovely house now. | d=2.4
''', things={'clip': T(['tube','#c8d0d8',0.1,2.0,[-0.45,0,0.12],{'axis':'Y','metal':True}],['tube','#c8d0d8',0.1,1.6,[0.0,0.1,0.12],{'axis':'Y','metal':True}],['tube','#c8d0d8',0.1,1.8,[0.45,0,0.12],{'axis':'Y','metal':True}],['tube','#c8d0d8',0.1,0.95,[0,1.0,0.12],{'axis':'X','metal':True}],['tube','#c8d0d8',0.1,0.5,[0.22,-0.85,0.12],{'axis':'X','metal':True}],top=2.8)}, keys='paperclip sandwich goat house rent lucky')

story(27, "Robots Replaced The Teachers 🤖", "At this school, robots replaced all the teachers. Zoe asked one question. 🤖", 'robot school', '''
Class ws Robot@C:idle/neutral Zoe@L:think/worried Noob@R:sad/sad | At this school, robots replaced all the teachers.
Class mcu Robot@C:talk/neutral** | Good morning, students. Fun has been removed.
Class ms Noob@C:sad/sad | No breaks. No jokes. Homework every four minutes.
Hall two Zoe@l:cross_arms/smug Noob@r:sad/worried | But Zoe had read the manual.
Class mcu Zoe@C:talk/smug** | Teacher? Can you ask me a question you don't know?
Class cu Robot@C:think/think | Processing. | creep d=1.4
Class low Robot@C:shock/shock | Processing. | crash d=1.4
Class ws Robot@C:facepalm/worried Zoe@L:cheer/laugh Noob@R:cheer/laugh | Smoke came out of its ears. | fx=smoke@0.1
Hall ms Teacher@C:cheer/smile | The old teachers came back that afternoon.
Class mcu Teacher@C:talk/smile* | Even maths felt like a holiday.
Hall ms Robot@C:wave/smile | The robot is the lunch lady now. The soup is perfect. | d=2.6
''', keys='robots Fun homework manual Processing smoke soup')

story(28, "Whatever Hat You Wear Is Your Job 🎩", "In this town, the hat you put on is the job you have. Dad grabbed the wrong hat. 🎩", 'hats job', '''
Street ws Sam@C:cheer/grin Cop@L:wave/smile Post@R:wave/smile | In this town, whatever hat you wear is your job.
Living+hats ins hats | Red cap, plumber. Blue cap, police.
Living mcu Dad@C:think/worried | Dad was late, so he grabbed the first hat he saw.
Doctors ws DadH@C:shock/shock Doc@R:cheer/laugh | He became a surgeon. | crash
Doctors cu DadH@C:scared/scared** | I sell carpets! | d=1.5
Doctors two Doc@l:point/smile* DadH@r:scared/worried | The patient is ready, doctor.
Doctors ms DadH@C:think/think | He took a deep breath. He looked at the patient.
Doctors mcu Mia@C:sad/sad | It was a teddy bear. With a loose arm.
Doctors low DadH@C:cheer/laugh | He fixed it in four minutes. | crash
Doctors ws Mia@C:cheer/laugh DadH@L:cheer/laugh Doc@R:cheer/laugh | He's the best teddy doctor in the country.
Living mcu Mom@C:facepalm/smile | He still can't fix the sink. Wrong hat. | d=2.4
''', cast={'DadH':look('Dad',hair='cap',cap_color=[0.6,0.9,0.95],shirt=[0.5,0.85,0.9]),'Post':P(YEL,[0.9,0.2,0.2],[0.2,0.3,0.7],hair='cap',cap_color=[0.9,0.15,0.15],hair_color=HB)},
 rooms={'Doctors': dict(wall='#dff2f4', lower='#5ab0c8', floor='tiles', light='panel', props=[['bed',-10,3.6,0,{'color':'#ffffff'}],['shelves',9.5,6.8,0],['sink_unit',0,6.6,0],['clock',5.5,7.9,0,{'z':10}]])},
 things={'hats': T(['tube','#d83a3a',0.55,0.5,[-0.9,0,0.25]],['block','#d83a3a',[0.8,0.6,0.1],[-0.9,-0.6,0.08]],['tube','#2a5ad8',0.55,0.5,[0.9,0,0.25]],['block','#2a5ad8',[0.8,0.6,0.1],[0.9,-0.6,0.08]],['tube','#9ae0f0',0.5,0.4,[0,0.5,0.2]],top=3.4)}, keys='hat job surgeon carpets teddy sink')

story(29, "The World's Worst Superhero 🍞", "His only superpower is making toast. Then a very hungry monster came to town. 🍞", 'superhero toast', '''
City ws Toast@C:cross_arms/smug Mom@L:shrug/worried Noob@R:facepalm/smile | This is Toast Man. The world's worst superhero.
Kitchen+toast ins toast | His only power is making toast.
City mcu Toast@C:sad/sad | Bank robbery? Toast. Flood? Soggy toast.
Living ms Toast@C:sad/sad | The other heroes never invite him anywhere.
City low Mon@C:angry/angry | Then a monster attacked the city. | crash
City ws Hero@C:scared/scared Cop@L:run/scared | Laser Lady gave up. Captain Fast ran away. Fast.
City two Toast@l:point/worried Mon@r:angry/angry | Toast Man had one idea.
City cu Mon@C:idle/think | Sniff. | d=1.0
City+toast ins toast | Is that... with butter?
City ws Mon@C:cheer/laugh Toast@L:cheer/laugh Noob@R:cheer/laugh | He wasn't evil. He just skipped breakfast.
City low Toast@C:cross_arms/smug | Toast Man. World's best superhero. | d=2.5 push
''', cast={'Toast':P(TAN,[0.85,0.55,0.2],[0.6,0.35,0.12],hair='short',hair_color=[0.5,0.28,0.1],sleeves='long',shoes=[0.95,0.85,0.4]),'Mon':P(GREEN,[0.3,0.6,0.25],[0.25,0.45,0.2],hair='spiky',hair_color=[0.6,0.2,0.7],height=1.45),'Hero':P(BRN,[0.8,0.1,0.5],[0.95,0.8,0.2],hair='long',hair_color=INK,sleeves='long')},
 things={'toast': T(['tube','#ffffff',1.0,0.1,[0,0,0.05]],['block','#c88a3a',[1.2,1.2,0.3],[0,0,0.28]],['block','#e8b868',[1.0,1.0,0.08],[0,0,0.46]],['block','#ffe86a',[0.4,0.4,0.16],[0.1,0,0.56]],top=2.6)}, keys='worst toast monster idea butter breakfast best')

story(30, "Dad Jokes Are Now Illegal 🚔", "In this town, dad jokes are illegal. Tonight, the police are listening. 🚔", 'dadjokes police', '''
Street ws Cop@C:point/angry Dad@L:scared/worried Mia@R:scared/worried | In this town, dad jokes are illegal.
Kitchen mcu Dad@C:think/worried | Dad has been clean for three weeks.
Kitchen two Mia@l:talk/smile** Dad@r:idle/worried | Dad, I'm hungry. | d=1.5
Kitchen cu Dad@C:scared/scared | His eye started twitching. | creep
Kitchen low Mom@C:scared/scared* | Don't do it. Think of the family. | crash
Kitchen ms Dad@C:angry/worried | He bit his lip. He held the table.
Kitchen cu Dad@C:cheer/laugh** | Hi Hungry, I'm Dad! | crash
Kitchen ws Cop@C:point/angry Dad@L:shock/shock | The door came down in four seconds. | crash
Jail ws Dad@C:sad/sad Boss@L:wave/smile Grandpa@R:wave/smile | He got two years. The whole prison is dads.
Jail mcu Grandpa@C:talk/smug** | I only came for the bars.
Jail ws Dad@C:cheer/laugh Boss@L:cheer/laugh Grandpa@R:cheer/laugh | He has never been happier. | d=2.4
''', rooms={'Jail': dict(wall='#8a929a', lower='#5a626a', floor='concrete', light='panel', props=[['bunk_bed',-10.5,3.6,0],['bench',9,5,0]]+[['bar',x,6.4,0] for x in (-6,-4.5,-3,-1.5,0,1.5,3,4.5,6)])},
 things={'bar': [['tube','#3a4048',0.16,12.0,[0,0,6.0],{'metal':True}]]}, keys='illegal hungry twitching Dad door prison bars happier')
