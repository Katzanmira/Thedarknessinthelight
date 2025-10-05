define narrator = Character("Narrator", color="#c8c8c8")
define robin = Character("Commander Robin", color="#c8c8c8")
define soldier1 = Character("Soldier", color="#A0A0A0")
define soldier2 = Character("Wounded Soldier", color="#808080")
define soldier3 = Character("Young Soldier", color="#B0B0B0")

# Images
image bg_battlefield = "battlefield.png"
image bg_hero_fight = "hero_vs_demon.png" 
image bg_cell_dark = "dark_cell.png"
image black = "#000000"

# Sounds
"battle_ambient.ogg"
"demon_scream.ogg" 
"heartbeat.ogg"
"dripping_water.ogg"

label start:
    
    scene black
    with fade
    
    play music "battle_ambient.ogg" fadein 2.0
    scene bg_battlefield
    with dissolve

    narrator "A frozen moment... "
    extend " Time seemed to have stopped. "
    pause 1.5
    
    narrator "The battlefield was covered with thousands of corpses.\n"
    extend "The kingdom's white-gold armor was now blood red.\n"
    extend "The scent of iron and the silence of death filled the air. "
    
    pause 1.0
    
    soldier2 "*coughing* ...help... me... "
    
    narrator "The number of surviving soldiers... could be counted on one hand.\n"
    extend "Most were severely wounded.\n"
    extend "All high-ranking commanders were dead. "
    
    pause 1.0
    
    robin "Everyone still standing, to me! QUICKLY! "
    
    soldier1 "C-Commander... everyone's dead... only we remain... "
    
    robin "I know, soldier! But it's not over yet! "
    
    scene bg_hero_fight
    with dissolve
    
    narrator "At the front, He stood. "
    extend "The Hero. "
    extend "His moon-white hair was stained with the purple blood of demons. "
    extend "His 3-meter glaive in hand, fighting alone against the 5-meter tall darkness. "
    
    pause 1.0
    
    narrator "The Demon King... "
    extend "Black as the darkest night. "
    extend "2-meter wingspan. "
    extend "Pure hatred in his eyes. "
    
    play sound "sword_clash.ogg"
    
    narrator "Two powers collided. "
    extend "The ground shook. "
    extend "The Hero stood alone, but... "
    
    pause 1.0
    
    narrator "He was tired. "
    
    pause 1.5
    
    narrator "Behind... "
    
    soldier3 "Commander, you're just a company commander... you can't command... "
    
    robin "There's no one else left, young soldier! The Major is dead, the Colonel is dead, the General is dead! "
    robin "Right now I'm the highest-ranking officer in this army! "
    
    pause 0.5
    
    soldier1 "But... what can we do? We're only 7 people... "
    
    robin "... "
    
    narrator "Commander Robin looked at the Hero fighting ahead. "
    extend "Tired. Slowed down. Alone. "
    
    pause 1.0
    
    robin "We'll distract him. "
    
    soldier2 "*coughing* Wh... what did you say? "
    
    robin "We'll distract the Demon King! Give the Hero an opening! "
    
    soldier1 "But Commander, that's suicide! "
    
    robin "I know. "
    
    pause 1.5
    
    robin "But we have no other choice. If the Hero falls... we all die. "
    robin "At least this way we CREATE a CHANCE! "
    
    narrator "The soldiers looked at each other. "
    extend "Fear, exhaustion, hopelessness... "
    extend "But there was something else in their eyes. "
    extend "Duty. "
    
    soldier1 "...At your command, Commander. "
    
    soldier3 "Tell our families... that we died with honor... "
    
    robin "You will LIVE with honor, soldier. We will all live! "
    
    pause 1.0
    
    robin "READYYYYYYYYYYYYYYYYYYYYYYY! "
    
    play sound "army_charge.ogg"
    
    robin "CHAAAARGE! "
    
    narrator "7 soldiers charged forward with their last breath. "
    extend "Broken swords, chipped spears... "
    extend "But their hearts had never been this strong. "
    
    pause 1.0
    
    narrator "The Demon King turned his head. "
    extend "His eyes locked onto the charging soldiers. "
    extend "Just for one second. "
    
    pause 0.5
    
    narrator "But it was enough. "
    
    play sound "critical_hit.ogg"
    with hpunch
    
    narrator "SLAAAASH! "
    
    pause 0.5
    
    extend "The Hero's glaive tore through the air. "
    extend "Purple blood spurted. "
    extend "The Demon King's right arm was severed. "
    
    play sound "demon_scream.ogg"
    with vpunch
    
    narrator "AAAARRRGGGHHHH! "
    extend "A painful, terrible scream! "
    extend "The sky trembled. "
    extend "The ground cracked. "
    
    pause 1.0
    
    soldier1 "WE DID IT! HIT! "
    
    soldier3 "The Hero struck! HE STRUCK! "
    
    robin "Fall back! Give the Hero room! "
    
    narrator "The wounded Demon King, clutching his severed arm, spread his wings. "
    extend "He was trying to escape. "
    
    pause 0.5
    
    narrator "But the Hero wouldn't allow it. "
    extend "He immediately began chasing him. "
    
    pause 1.0
    
    robin "Hero! Wait! "
    
    narrator "But it was too late. "
    extend "Both were running toward the darkness. "
    extend "They disappeared from sight... "
    
    pause 1.5
    
    soldier1 "Commander... did we win? "
    
    robin "I don't know, soldier... I don't know. "
    
    pause 2.0
    
    narrator "Commander Robin looked at the Hero swallowed by darkness. "
    extend "He had a bad feeling inside. "
    extend "A very bad feeling... "
    
    pause 1.0
    
    robin "Everyone wait here. I'll go and—"
    
    narrator "And then... "
    
    pause 1.5
    
    extend "And then... "
    
    stop music fadeout 3.0
    scene black
    with dissolve
    
    pause 2.0
    
    play music "dark_ambience.ogg" fadein 3.0
    play sound "dripping_water.ogg" loop
    
    narrator "... "
    
    pause 2.0
    
    play sound "heartbeat.ogg" loop
    
    narrator "Thump... thump... thump... "
    
    pause 1.5
    
    scene bg_cell_dark
    with dissolve
    
    narrator "Cold. "
    extend "Dark. "
    extend "Damp. "
    
    pause 1.0
    
    robin "Ugh... "
    
    pause 0.5
    
    robin "My head... why does it hurt so much? "
    
    pause 1.0
    
    robin "Where... where is this? "
    
    narrator "Commander Robin slowly opened his eyes. "
    extend "He was surrounded by stone walls. "
    extend "Iron bars. "
    extend "The smell of mold. "
    
    pause 1.0
    
    robin "A... dungeon? "
    
    pause 0.5
    
    robin "But how... why? "
    
    narrator "The last thing he remembered... "
    extend "Soldiers charging the Demon King. "
    extend "The Hero's final strike. "
    extend "And then... darkness. "
    
    pause 1.5
    
    robin "We won the battle... didn't we? "
    robin "Then why am I here? "
    
    pause 1.0
    
    narrator "There were no answers. "
    extend "Only darkness, silence, and uncertainty. "
    
    pause 1.5
    
    robin "I need to get out of here. "
    robin "No matter what it takes... "
    
    stop sound fadeout 2.0
    play music "horror_ambience.ogg" fadein 2.0
    
    narrator "And so... "
    extend "Commander Robin's dungeon escape adventure began. "
    
    pause 2.0
    
    scene black
    with fade
    
    centered "{size=60}DUNGEON ESCAPE{/size}\n\n{size=30}Chapter 1: Awakening{/size}"
    
    pause 3.0
    
    jump floor_minus3_start

default courage_buff = False
default frightened_state = False

image bg_cell = "dark_cell.png" 
image bg_corridor = "gothic_corridor.png" 
image bg_latin_wall = "latin_wall.png" 
image jumpscare = "jumpscare.png"

"cell_ambience.ogg" 
"metal_creak.ogg" 
"wind_breeze.ogg" 
"jumpscare_sound.ogg" 
"scream.ogg" 
"heartbeat_fast.ogg" 
"teeth_chattering.ogg" 
"courage_buff.ogg" 

label floor_minus3_start:
    
    scene black
    with fade
    
    play music "dark_ambience.ogg" fadein 2.0
    
    pause 2.0
    
    play sound "heartbeat_fast.ogg" loop
    
    narrator "Thump... thump... thump... "
    
    pause 1.5
    
    scene bg_cell
    with dissolve
    
    robin "Ugh... my head... "
    
    pause 1.0
    
    narrator "Commander Robin slowly opened his eyes. "
    extend "Dark. Cold. Humid. "
    
    pause 0.5
    
    robin "This... is this a cell? "
    
    narrator "He looked around. "
    extend "Stone walls. Iron bars. The smell of mold. "
    
    pause 1.0
    
    robin "How... how did I get here? "
    
    narrator "The last thing he remembered... "
    extend "Battle. Hero. Demon King. "
    extend "And then... darkness. "
    
    pause 1.5
    
    robin "I need to get out of here! "
    
    stop sound fadeout 1.0
    
    narrator "Commander Robin stood up. "
    extend "His legs were trembling. "
    extend "He approached the iron bars. "
    
    pause 1.0
    
    robin "Locked... but... "
    
    narrator "The bars were old. "
    extend "Rusted. Weakened. "
    
    pause 0.5
    
menu cell_choice:
    "Force the bars":
        jump cell_force
    
    "Investigate the surroundings more":
        jump cell_investigate

label cell_investigate:
    
    robin "Maybe I can find something... "
    
    narrator "Commander Robin examined the cell. "
    extend "In the corners there was only filth and bones. "
    extend "Nothing was useful. "
    
    pause 1.0
    
    robin "I wasted time. I should force the bars. "
    
    jump cell_force

label cell_force:
    
    play sound "metal_creak.ogg"
    
    narrator "Commander Robin pushed the bars with all his strength. "
    
    robin "Ngghhh! "
    
    play sound "metal_break.ogg"
    with hpunch
    
    narrator "CRACK! "
    extend "A gap formed between two bars. "
    extend "Narrow, but wide enough to pass through. "
    
    pause 1.0
    
    robin "I did it! "
    
    narrator "Commander Robin squeezed through the gap and got out. "
    
    scene bg_corridor
    with fade
    
    play sound "dripping_water.ogg" loop
    
    narrator "A long corridor stretched before him. "
    extend "Even its Gothic architecture was eerie in the darkness. "
    extend "Worn stones. Cracks. Cobwebs. "
    
    pause 1.5
    
    extend "And two different paths... "
    
    pause 1.0
    
    play sound "wind_breeze.ogg" fadein 1.0
    
    narrator "A slight breeze came from the left corridor. "
    extend "Cold. Fresh. "
    extend "As if it was coming from above... "
    
    pause 1.0
    
    robin "A breeze... maybe there's an exit? "
    
    narrator "The right corridor was completely silent. "
    extend "Dark. Still. "
    extend "It went inward. "
    
    pause 1.5
    
    extend "Commander Robin approached the wall. "
    extend "He saw something pale red... "
    
    scene bg_latin_wall
    with dissolve
    
    pause 1.0
    
    robin "This... is this blood? "
    
    narrator "Latin words were written on the wall. "
    extend "In blood... "
    
    pause 0.5
    
    extend "{i}MORS LIBERATIO EST{/i}"
    
    pause 1.0
    
    robin "Latin... my knowledge is very limited but... "
    
    narrator "Commander Robin tried to understand the words. "
    extend "{i}MORS{/i}... what does this mean? "
    extend "{i}LIBERATIO{/i}... wait, this sounds familiar... "
    extend "{i}EST{/i}... I have no idea. "
    
    pause 1.5
    
    robin "Liberatio... liberation? "
    robin "Yes, liberation! But the other words... "
    
    pause 1.0
    
    robin "I couldn't understand. But the word 'liberation' here... this must be a good sign. "
    
    narrator "The writing was at the entrance of the corridor where the breeze came from. "
    extend "Like a warning... or a clue. "
    
    pause 2.0
    
    scene bg_corridor
    with dissolve
    
    narrator "Commander Robin hesitated between the two paths. "
    extend "The left corridor where the breeze came from? "
    extend "Or the silent right corridor? "
    
menu path_choice:
    "Left corridor (Where the breeze comes from)":
        jump left_corridor_easy
    
    "Right corridor (The silent one)":
        jump right_corridor_medium

label left_corridor_easy:
    
    robin "The breeze is coming from above. I should choose this path. "
    
    narrator "Commander Robin entered the left corridor. "
    play sound "wind_breeze.ogg" fadein 1.0
    
    pause 1.0
    
    extend "The corridor was sloping upward. "
    extend "The walls were cleaner. "
    extend "The breeze was getting stronger. "
    
    pause 1.5
    
    extend "And then... a door. "
    
    scene black
    with fade
    
    narrator "A stone door. "
    extend "There were strange symbols on it. "
    
    pause 1.0
    
    extend "A writing in the center of the door:"
    
    centered "{size=40}I am silent but everywhere.{/size}\n{size=40}Light destroys me.{/size}\n{size=40}What am I?{/size}"
    
    pause 2.0

menu puzzle_easy:
    "Darkness":
        jump puzzle_easy_correct
    
    "Shadow":
        jump puzzle_easy_wrong
    
    "Silence":
        jump puzzle_easy_wrong

label puzzle_easy_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "CLICK! "
    extend "The door slowly opened. "
    
    pause 1.0
    
    robin "Darkness... of course! "
    
    narrator "Commander Robin felt courage from within. "
    extend "He had made the right choice. "
    
    play sound "courage_buff.ogg"
    
    $ courage_buff = True
    
    narrator "A warm feeling spread through his chest. "
    extend "His fears decreased. "
    extend "His confidence increased. "
    
    centered "{color=#00FF00}COURAGE BUFF GAINED!{/color}\n{size=30}You'll be less scared on the next floor.{/size}"
    
    pause 2.0
    
    jump floor_minus2_entrance

label puzzle_easy_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    play sound "teeth_chattering.ogg" loop
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "WHAT... WHAT HAPPENED?! "
    
    pause 1.5
    
    narrator "A horrifying face appeared. "
    extend "And then... it vanished. "
    extend "Commander Robin's entire body was shaking. "
    
    pause 1.0
    
    stop sound fadeout 1.0
    
    narrator "But the door still didn't open. "
    
    robin "trembling voice Wrong... wrong answer... "
    
    pause 1.0
    
    jump puzzle_easy

label right_corridor_medium:
    
    robin "The breeze might just be an air current. Let me try this way. "
    
    narrator "Commander Robin entered the right corridor. "
    stop sound fadeout 1.0
    
    pause 1.0
    
    narrator "Silence... "
    extend "Only his own footsteps could be heard. "
    extend "The corridor went straight ahead. "
    
    pause 1.5
    
    extend "And then... a room. "
    
    scene black
    with fade
    
    narrator "A large, empty room. "
    extend "A table in the middle. "
    extend "A book and candles on the table. "
    
    pause 1.0
    
    narrator "When he opened the book, he saw writing:"
    
    centered "{size=40}It has a head, no tail.{/size}\n{size=40}No body but has a face.{/size}\n{size=40}What am I?{/size}"
    
    pause 2.0

menu puzzle_medium:
    "Coin":
        jump puzzle_medium_correct
    
    "Mirror":
        jump puzzle_medium_wrong
    
    "Snake":
        jump puzzle_medium_wrong

label puzzle_medium_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The book glowed! "
    extend "A hidden door opened on the opposite side of the room. "
    
    pause 1.0
    
    robin "Coin... correct answer! "
    
    narrator "Commander Robin headed toward the door. "
    extend "But this door didn't go up, it went sideways. "
    
    pause 1.5
    
    narrator "Another long corridor... "
    extend "And finally... "
    
    pause 1.0
    
    narrator "A dead end. "
    
    robin "What?! This doesn't go anywhere! "
    
    pause 1.0
    
    robin "I need to go back. The path with the breeze was the right way... "
    
    narrator "Commander Robin went back. "
    extend "This time he would choose the left corridor. "
    
    jump left_corridor_easy

label puzzle_medium_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    play sound "teeth_chattering.ogg" loop
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "NO! "
    
    $ frightened_state = True
    
    pause 1.5
    
    narrator "A terrifying image! "
    extend "Commander Robin's heart was beating wildly. "
    extend "His hands were shaking uncontrollably. "
    extend "His teeth were chattering. "
    
    pause 1.0
    
    stop sound fadeout 2.0
    
    robin "panic and trembling This... this place is cursed! "
    robin "I need to get out of here! NOW! "
    
    narrator "Commander Robin ran back. "
    extend "The right corridor was a mistake. "
    extend "He should go to the left corridor! "
    
    centered "{color=#FF0000}ENTERED FRIGHTENED STATE!{/color}\n{size=30}You'll get scared faster on the next floor.{/size}"
    
    pause 2.0
    
    jump left_corridor_easy

default path1_closed = False

image bg_floor2_start = "three_paths.png" 
image bg_path1 = "demon_skeletons.png" 
image bg_path2 = "torch_corridor.png" 
image bg_path3 = "dark_stench.png" 
image jumpscare2 = "jumpscare.png" 

label floor_minus2_entrance:
    
    scene black
    with fade
    
    narrator "The stairs went upward. "
    extend "The stone steps were slippery and cold. "
    
    pause 1.5
    
    play music "floor2_ambience.ogg" fadein 2.0
    
    narrator "Commander Robin reached the new floor. "
    
    pause 1.0
    
    centered "{size=50}FLOOR -2{/size}"
    
    pause 2.0
    
    scene bg_floor2_start
    with dissolve
    
    narrator "Three different paths stretched before him. "
    extend "The Gothic architecture was more prominent here... "
    extend "Bones. Stones. Darkness. "
    
    pause 1.5
    
    narrator "The first path... "
    extend "Had demon skeletons on the ground. "
    extend "Horned skulls. "
    extend "As if a battle had occurred. "
    
    pause 1.0
    
    robin "These demons... how did they die? "
    
    pause 1.0
    
    narrator "The second path... "
    extend "Was quite orderly. "
    extend "A faint light came from ahead. "
    extend "In the distance, torches seemed to be burning on the walls. "
    
    pause 1.0
    
    robin "Light... maybe an exit? "
    
    pause 1.0
    
    narrator "The third path... "
    extend "Had nothing visible. "
    extend "But the smell... "
    
    play sound "disgust_sound.ogg"
    
    robin "Ugh! What is this disgusting smell?! "
    
    narrator "Rotting flesh. Blood. Mold. "
    extend "Nauseating. "
    
    pause 1.5
    
    narrator "Which path should Commander Robin choose? "

label floor2_path_choice:
    
    if path1_closed:
        menu:
            "Second path (Lit path)":
                jump path2_lit
            
            "Third path (Disgusting smell)":
                jump path3_smell
    else:
        menu:
            "First path (Demon skeletons)":
                jump path1_skeleton
            
            "Second path (Lit path)":
                jump path2_lit
            
            "Third path (Disgusting smell)":
                jump path3_smell

label path1_skeleton:
    
    scene bg_path1
    with dissolve
    
    robin "These skeletons... might give a clue. "
    
    narrator "Commander Robin entered the first path. "
    extend "Bones were breaking under his feet. "
    
    play sound "bone_crack.ogg"
    
    pause 1.0
    
    narrator "The corridor was long and winding. "
    extend "The skeletons were gradually increasing. "
    
    pause 1.5
    
    extend "And then... a stone tablet. "
    
    scene black
    with fade
    
    narrator "A puzzle carved on the wall:"
    
    centered "{size=40}In the morning four-legged,{/size}\n{size=40}At noon two-legged,{/size}\n{size=40}In the evening three-legged.{/size}\n{size=40}What am I?{/size}"
    
    pause 2.0

menu puzzle_path1:
    "Human":
        jump path1_correct
    
    "Animal":
        jump path1_wrong
    
    "Monster":
        jump path1_wrong

label path1_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The stone tablet glowed! "
    extend "A door opened. "
    
    pause 1.0
    
    robin "Human... of course! "
    
    if frightened_state:
        stop sound fadeout 1.0
        play sound "relief_sound.ogg"
        
        $ frightened_state = False
        
        narrator "Commander Robin felt relieved. "
        extend "His trembling stopped. "
        extend "His fear passed. "
        
        centered "{color=#00FF00}FEAR EFFECT REMOVED!{/color}"
        
        pause 2.0
        
    elif courage_buff:
        play sound "courage_buff.ogg"
        
        narrator "Commander Robin felt even stronger. "
        extend "Since his courage was already at peak, nothing changed. "
        
        pause 1.5
        
    else:
        play sound "courage_buff.ogg"
        
        $ courage_buff = True
        
        narrator "Commander Robin felt power within! "
        extend "His courage increased! "
        
        centered "{color=#00FF00}COURAGE BUFF GAINED!{/color}"
        
        pause 2.0
    
    narrator "Commander Robin passed through the door. "
    extend "Another long corridor... "
    
    pause 1.5
    
    narrator "And... "
    extend "A dead end. "
    
    pause 1.0
    
    robin "Again?! This path doesn't go anywhere either! "
    
    pause 0.5
    
    robin "I need to go back... "
    
    $ path1_closed = True
    
    narrator "Commander Robin went back. "
    extend "He wouldn't be able to use this path again. "
    
    jump floor2_path_choice

label path1_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    if courage_buff:
        play sound "buff_lost.ogg"
        
        $ courage_buff = False
        
        narrator "A horrifying face! "
        extend "Commander Robin's courage was shaken. "
        extend "The feeling of power disappeared. "
        
        robin "What... what happened?! "
        
        centered "{color=#FF0000}COURAGE BUFF LOST!{/color}"
        
        pause 2.0
        
    elif frightened_state:
        play sound "teeth_chattering.ogg" loop
        play sound "heartbeat_fast.ogg" loop
        
        narrator "A terrifying image! "
        extend "Commander Robin's fear doubled! "
        extend "His heart was beating wildly! "
        extend "His teeth were chattering uncontrollably! "
        
        robin "*panic* NO! NO! NO! "
        
        pause 2.0
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}FEAR EFFECT INCREASED!{/color}\n{size=25}Sounds will come more intensely...{/size}"
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        
        $ frightened_state = True
        
        narrator "A horrifying face appeared! "
        extend "Commander Robin was seized with terror! "
        extend "His entire body was shaking. "
        
        robin "This... this can't be! "
        
        pause 1.5
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}ENTERED FRIGHTENED STATE!{/color}"
        
        pause 2.0
    
    narrator "And the puzzle door closed... "
    
    pause 1.0
    
    robin "Wrong answer... and this path is a dead end too! "
    
    $ path1_closed = True
    
    narrator "Commander Robin went back. "
    
    jump floor2_path_choice

label path2_lit:
    
    scene bg_path2
    with dissolve
    
    robin "Light is always good... isn't it? "
    
    narrator "Commander Robin entered the second path. "
    extend "The torches provided warmth. "
    extend "The walls were cleaner. "
    
    pause 1.0
    
    narrator "Light was coming from ahead... "
    
    pause 1.5
    
    extend "And a door. "
    
    scene black
    with fade
    
    narrator "A simple puzzle on the door:"
    
    centered "{size=40}I have hands but cannot clap.{/size}\n{size=40}I have a face but cannot see.{/size}\n{size=40}What am I?{/size}"
    
    pause 2.0

menu puzzle_path2:
    "Clock":
        jump path2_answer
    
    "Mirror":
        jump path2_answer
    
    "Statue":
        jump path2_answer

label path2_answer:
    
    play sound "door_unlock.ogg"
    
    narrator "The door opened. "
    
    pause 1.0
    
    narrator "Commander Robin entered. "
    extend "A lit room... "
    extend "Torches were burning. "
    
    pause 1.5
    
    narrator "But... "
    extend "There was nothing else. "
    
    pause 1.0
    
    robin "What? Just... an empty room? "
    
    narrator "He searched the walls. "
    extend "Checked the floor. "
    extend "Nothing. "
    
    pause 1.5
    
    robin "I don't understand... why is this place like this? "
    robin "Lights... but no exit. "
    
    play music "eerie_horror.ogg" fadein 2.0
    
    pause 1.0
    
    narrator "Commander Robin went back, confused. "
    extend "Was this path also a dead end? "
    
    extend "Just... an empty room. "
    
    pause 2.0
    
    jump floor2_path_choice

label path3_smell:
    
    scene bg_path3
    with dissolve
    
    robin "*cough* This smell... unbearable! "
    
    narrator "Commander Robin entered the third path. "
    extend "The smell was getting worse. "
    
    play sound "disgust_ambience.ogg" loop
    
    pause 1.0
    
    narrator "Dark, damp, disgusting... "
    extend "But there was something. "
    extend "The smell was coming from somewhere. "
    
    pause 1.5
    
    narrator "And a stone door. "
    
    scene black
    with fade
    
    narrator "A puzzle on the door:"
    
    centered "{size=40}The more you feed me,{/size}\n{size=40}the more I grow.{/size}\n{size=40}But if you give me water, I die.{/size}\n{size=40}What am I?{/size}"
    
    pause 2.0

menu puzzle_path3:
    "Fire":
        jump path3_correct
    
    "Plant":
        jump path3_wrong
    
    "Shadow":
        jump path3_wrong

label path3_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The door opened! "
    
    pause 0.5
    
    robin "Fire... correct! "
    
    pause 0.5
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "WHAT?! I got it right but still—"
    
    pause 1.0
    
    stop sound fadeout 1.0
    
    narrator "The jumpscare passed... "
    extend "But because he gave the right answer, his confidence wasn't shaken. "
    
    if courage_buff:
        robin "*deep breath* I'm on the right path. I won't be afraid. "
        narrator "His courage protected him. "
    elif frightened_state:
        robin "*trembling* I-I answered correctly... I must continue... "
        narrator "His fear was still there but he didn't give up. "
    else:
        robin "Strange... but I knew the right answer. "
    
    pause 1.5
    
    narrator "Behind the door were stairs. "
    extend "They went upward. "
    
    robin "Finally! The upper floor! "
    
    narrator "Commander Robin headed toward the stairs with confident steps. "
    
    pause 2.0
    
    jump floor_minus1_entrance

label path3_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    if courage_buff:
        play sound "buff_lost.ogg"
        $ courage_buff = False
        
        narrator "A horrifying face! "
        extend "Commander Robin's courage was shaken. "
        
        robin "*in shock* Wrong... wrong answer... "
        
        centered "{color=#FF0000}COURAGE BUFF LOST!{/color}"
        
        pause 2.0
        
    elif frightened_state:
        play sound "teeth_chattering.ogg" loop
        play sound "heartbeat_fast.ogg" loop
        
        narrator "Commander Robin's fear increased! "
        
        robin "*panic* NO! I got it wrong! "
        
        pause 2.0
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}FEAR EFFECT INCREASED!{/color}"
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        $ frightened_state = True
        
        narrator "Commander Robin was seized with fear! "
        
        robin "*trembling* This... this is horrible! "
        
        pause 1.5
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}ENTERED FRIGHTENED STATE!{/color}"
        
        pause 2.0
    
    narrator "But after the jumpscare... "
    extend "The door opened. "
    
    pause 1.0
    
    robin "*fearfully* The door... opened? "
    
    narrator "Behind it were stairs. "
    extend "Going to the upper floor. "
    
    pause 1.0
    
    robin "*hesitantly* Should I continue? "
    
    narrator "Commander Robin, scared but compelled, headed toward the stairs. "
    
    pause 2.0
    
    jump floor_minus1_entrance


default hero_courage = False
default has_key = False
default path3_completed = False
default courage_counter = 0  # Counts how many times courage was gained

image bg_floor1_start = "four_paths_corpses.png" # 4 paths, corpses
image bg_path1 = "corpse_path1.png" # Corpse path 1
image bg_path2_door = "white_light_door.png" # White light door
image bg_path2_room = "demon_lords_torture.png" # Lords room
image bg_path3_latin = "latin_purple_blood.png" # Purple blood writings
image bg_path4 = "rushed_massacre.png" # Rushed massacre

"sword_clash_distant.ogg"
"relief_music.ogg"
"tension_music.ogg"
"key_pickup.ogg"

label floor_minus1_entrance:
    
    scene black
    with fade
    
    narrator "The stairs went upward... "
    extend "Each step brought Commander Robin closer to the exit. "
    
    pause 2.0
    
    play sound "sword_clash_distant.ogg" loop fadein 2.0
    
    pause 1.0
    
    narrator "And then... he heard a sound. "
    
    pause 0.5
    
    narrator "CLANG! CLANG! CLANG! "
    
    pause 1.0
    
    robin "This... are those sword sounds? "
    
    narrator "It was coming from above. "
    extend "Battle sounds. "
    extend "Metal clashing. "
    
    pause 1.5
    
    robin "There's a battle on the upper floor! "
    robin "I'm so close to the exit! "
    
    play music "relief_music.ogg" fadein 2.0
    
    narrator "Commander Robin felt hope within. "
    extend "The final floor... "
    extend "He was sure now. "
    
    pause 2.0
    
    centered "{size=50}FLOOR -1{/size}\n{size=30}Final Floor...{/size}"
    
    pause 2.0
    
    scene bg_floor1_start
    with dissolve
    
    narrator "Commander Robin reached the final floor. "
    
    pause 1.0
    
    narrator "And what he saw... "
    extend "Was horrifying. "
    
    pause 1.5
    
    narrator "Everywhere was filled with corpses. "
    extend "Human corpses. "
    extend "Demon corpses. "
    extend "Animal corpses. "
    
    pause 1.0
    
    narrator "As if a terrible battle had occurred here. "
    extend "Blood covered everything. "
    
    pause 1.5
    
    robin "What happened here? "
    
    narrator "Torches dimly lit the corridors. "
    extend "Shadows danced. "
    
    pause 2.0
    
    robin "Final floor... one last effort. "
    robin "I can do this. The exit is so close! "
    
    if courage_buff:
        $ courage_counter += 1
    
    if courage_buff and not frightened_state:
        play sound "epic_buff.ogg"
        
        $ hero_courage = True
        
        narrator "Commander Robin felt a powerful energy within! "
        extend "This dungeon couldn't break him. "
        extend "His courage was at its peak! "
        
        centered "{color=#FFD700}SECRET BUFF: HERO'S COURAGE!{/color}\n{size=30}If you get a weapon, you'll be able to attack enemies without fear!{/size}"
        
        pause 3.0
        
        robin "Nothing can stop me! "
    
    pause 2.0
    
    narrator "Four different paths stretched before him. "
    extend "Each covered with corpses. "
    extend "Which one led to the exit? "

label floor1_path_choice:
    
    menu floor1_menu:
        "First path (Ordinary corpse path)" if not path3_completed:
            jump path1_ordinary
        
        "Second path (White light door)":
            jump path2_light_door
        
        "Third path (Latin writings)" if not path3_completed:
            jump path3_latin
        
        "Fourth path (Rushed massacre)":
            jump path4_rushed

label path1_ordinary:
    
    scene bg_path1
    with dissolve
    
    robin "This path doesn't look different from the others... "
    
    narrator "Commander Robin entered the first path. "
    extend "Corpses. Blood. Darkness. "
    extend "Nothing special. "
    
    pause 1.5
    
    narrator "A long corridor... "
    extend "And a stone door. "
    
    scene black
    with fade
    
    narrator "A complex puzzle on the door:"
    
    centered "{size=35}I come in the morning but I am not night.{/size}\n{size=35}I am everywhere but I am nowhere.{/size}\n{size=35}You can see me but cannot touch me.{/size}\n{size=35}What am I?{/size}"
    
    pause 2.5

menu puzzle_path1_f1:
    "Light":
        jump path1_f1_correct
    
    "Wind":
        jump path1_f1_wrong
    
    "Spirit":
        jump path1_f1_wrong

label path1_f1_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The door opened! "
    
    pause 1.0
    
    robin "Light... of course! "
    
    narrator "Commander Robin entered. "
    extend "Another long corridor... "
    
    pause 1.5
    
    narrator "And... "
    extend "A wall. "
    
    pause 1.0
    
    robin "A dead end again! "
    robin "This path doesn't lead to the exit either! "
    
    pause 1.0
    
    narrator "Commander Robin went back. "
    extend "He had to choose another path. "
    
    jump floor1_path_choice

label path1_f1_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    if courage_buff or hero_courage:
        play sound "buff_lost.ogg"
        $ courage_buff = False
        
        narrator "A horrifying image! "
        extend "Commander Robin's courage was shaken. "
        
        if hero_courage:
            $ hero_courage = False
            centered "{color=#FF0000}HERO'S COURAGE LOST!{/color}"
        else:
            centered "{color=#FF0000}COURAGE BUFF LOST!{/color}"
        
        pause 2.0
        
    elif frightened_state:
        play sound "teeth_chattering.ogg" loop
        play sound "heartbeat_fast.ogg" loop
        
        narrator "His fear increased further! "
        
        pause 2.0
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}FEAR EFFECT INCREASED!{/color}"
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        $ frightened_state = True
        
        narrator "Commander Robin was seized with fear! "
        
        pause 1.5
        
        stop sound fadeout 1.0
        
        centered "{color=#FF0000}ENTERED FRIGHTENED STATE!{/color}"
        
        pause 2.0
    
    narrator "He went back... "
    
    jump floor1_path_choice

label path2_light_door:
    
    scene bg_path2_door
    with dissolve
    
    narrator "Commander Robin entered the second path. "
    extend "After going a bit further... "
    
    pause 1.0
    
    narrator "He saw a door. "
    extend "Bright white light came from under the door. "
    
    pause 1.5
    
    robin "This light... so bright! "
    
    if has_key:
        jump path2_with_key
    else:
        jump path2_without_key

label path2_without_key:
    
    narrator "Commander Robin tried to open the door. "
    
    play sound "door_locked.ogg"
    
    narrator "It was locked. "
    
    robin "Damn! Need a key! "
    
    pause 1.0
    
    narrator "He tried to force it open... "
    
    play sound "door_bang.ogg"
    with hpunch
    
    pause 0.5
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "WHAT HAPPENED?! "
    
    if courage_buff or hero_courage:
        play sound "buff_lost.ogg"
        $ courage_buff = False
        
        if hero_courage:
            $ hero_courage = False
        
        narrator "His courage was shaken! "
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        $ frightened_state = True
        
        narrator "He was seized with fear! "
        
        pause 1.5
        
        stop sound fadeout 1.0
    
    narrator "Commander Robin retreated. "
    extend "He had to find the key first... "
    
    jump floor1_path_choice

label path2_with_key:
    
    play sound "key_unlock.ogg"
    
    narrator "Commander Robin inserted the key into the door. "
    extend "CLICK! "
    
    pause 1.0
    
    robin "It opened! "
    
    narrator "The door slowly opened... "
    extend "White light filled the room. "
    
    pause 1.5
    
    scene bg_path2_room
    with dissolve
    
    stop music fadeout 1.0
    play music "tension_music.ogg" fadein 2.0
    
    narrator "And Commander Robin saw... "
    
    pause 2.0
    
    narrator "Demon lords lay on the ground. "
    extend "All covered with a bright white liquid. "
    narrator "Their bodies were torn apart. "
    extend "Torture. "
    extend "They had been brutally killed. "
    
    pause 2.0
    
    robin "This... what is this?! "
    
    narrator "Commander Robin felt nauseous. "
    extend "He had seen much in battles but... "
    extend "This was different. "
    
    pause 1.5
    
    robin "Who... who did this? "
    
    narrator "Commander Robin was shaken. "
    extend "His hands were trembling. "
    
    pause 2.0
    
    narrator "He couldn't stay any longer. "
    extend "He went back... "
    
    play music "relief_music.ogg" fadein 2.0
    
    jump floor1_path_choice

label path3_latin:
    
    scene bg_path3_latin
    with dissolve
    
    narrator "Commander Robin entered the third path. "
    
    pause 1.0
    
    narrator "And he saw on the walls... "
    extend "Latin writings in blood. "
    
    pause 1.5
    
    narrator "But this time the light was sufficient. "
    extend "The color of the blood was clear. "
    extend "Purple. "
    
    pause 1.0
    
    robin "Purple blood... demon blood! "
    
    narrator "The demons had written something before dying. "
    
    pause 1.5
    
    narrator "{i}LUCEM DAEMONIS LIBERATIO MORS EST{/i}"
    
    pause 2.0
    
    robin "Latin... again... "
    
    narrator "Commander Robin tried to understand the words. "
    narrator "{i}LUCEM{/i}... light? "
    narrator "{i}DAEMONIS{/i}... demon? "
    narrator "{i}LIBERATIO{/i}... liberation! "
    narrator "{i}MORS{/i}... ? "
    narrator "{i}EST{/i}... ? "
    
    pause 2.0
    
    robin "I can understand the words light... and liberation. "
    robin "But what's the full meaning? "
    
    narrator "\"Liberation from the demon of light is death\""
    extend "But Commander Robin couldn't know this. "
    
    pause 2.0
    
    narrator "He continued down the path... "
    
    pause 1.5
    
    narrator "And found a stone tablet. "
    
    scene black
    with fade
    
    narrator "A puzzle on it:"
    
    centered "{size=35}You cannot see me but you feel me.{/size}\n{size=35}You cannot hear me but you know me.{/size}\n{size=35}I'm always with you but never beside you.{/size}\n{size=35}What am I?{/size}"
    
    pause 2.5

menu puzzle_path3_f1:
    "Time":
        jump path3_f1_correct
    
    "Wind":
        jump path3_f1_wrong
    
    "Death":
        jump path3_f1_wrong

label path3_f1_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The stone tablet glowed! "
    
    pause 1.0
    
    robin "Time... correct! "
    
    narrator "A small compartment opened behind the tablet. "
    extend "Inside was a shining key. "
    
    play sound "key_pickup.ogg"
    
    $ has_key = True
    $ path3_completed = True
    
    narrator "Commander Robin took the key. "
    
    robin "This... must be the key to the white light door! "
    
    centered "{color=#00FF00}KEY OBTAINED!{/color}"
    
    pause 2.0
    
    narrator "He went back... "
    
    jump floor1_path_choice

label path3_f1_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "NO! "
    
    if courage_buff or hero_courage:
        play sound "buff_lost.ogg"
        $ courage_buff = False
        
        if hero_courage:
            $ hero_courage = False
        
        narrator "His courage was shaken! "
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        $ frightened_state = True
        
        narrator "He was seized with fear! "
        
        pause 1.5
        
        stop sound fadeout 1.0
    
    narrator "Commander Robin fled in fear! "
    extend "He couldn't return to this path... "
    
    $ path3_completed = True
    
    pause 2.0
    
    jump floor1_path_choice

label path4_rushed:
    
    scene bg_path4
    with dissolve
    
    narrator "Commander Robin entered the fourth path. "
    
    pause 1.0
    
    narrator "This path was different... "
    extend "There were corpses again but... "
    
    pause 1.5
    
    robin "As if... it was rushed. "
    
    narrator "Mostly demons. "
    extend "Humans. "
    extend "Animals. "
    narrator "All had died from blood loss. "
    
    pause 1.0
    
    narrator "There was no torture. "
    extend "No brutality. "
    extend "Just... speed. "
    
    pause 1.5
    
    robin "What happened here? Who could kill this fast? "
    
    narrator "Long corridor... "
    extend "And a final door. "
    
    scene black
    with fade
    
    narrator "The last puzzle on the door:"
    
    centered "{size=35}We are thousands but we are one.{/size}\n{size=35}We are silent but we are loud.{/size}\n{size=35}We are invisible but we are everywhere.{/size}\n{size=35}What are we?{/size}"
    
    pause 2.5

menu puzzle_path4_f1:
    "Soldier/Army":
        jump path4_f1_correct
    
    "Spirit":
        jump path4_f1_wrong
    
    "Star":
        jump path4_f1_wrong

label path4_f1_correct:
    
    play sound "door_unlock.ogg"
    
    narrator "The door opened! "
    
    pause 1.0
    
    robin "Soldiers... army... of course! "
    
    narrator "Commander Robin passed through the door. "
    extend "There were stairs. "
    extend "They went upward. "
    
    pause 1.5
    
    robin "Finally! I'm going up to the ground floor! "
    
    narrator "Commander Robin headed toward the stairs with confident steps. "
    extend "The sword sounds were getting closer. "
    
    pause 2.0
    
    jump ground_floor_entrance

label path4_f1_wrong:
    
    play sound "jumpscare_sound.ogg"
    scene jumpscare2
    with hpunch
    
    play sound "scream.ogg"
    
    pause 0.1
    
    scene black
    with fade
    
    narrator "AAAAAHHHHH! "
    
    robin "WRONG! "
    
    if courage_buff or hero_courage:
        play sound "buff_lost.ogg"
        $ courage_buff = False
        
        if hero_courage:
            $ hero_courage = False
        
        narrator "His courage was shaken! "
        
        pause 2.0
        
    else:
        play sound "teeth_chattering.ogg" loop
        $ frightened_state = True
        
        narrator "He was seized with fear! "
        
        pause 1.5
        
        stop sound fadeout 1.0
    
    narrator "But after the jumpscare... "
    extend "The door still opened. "
    
    pause 1.0
    
    robin "*fearfully* It opened... but how? "
    
    narrator "Stairs went upward. "
    extend "Commander Robin, scared, headed toward the stairs with trembling steps. "
    
    pause 2.0
    
    jump ground_floor_entrance


image bg_entrance_massacre = "entrance_massacre.png"
image hero_laughing = "hero_evil_laugh.png" 
image hero_drinking_blood = "hero_blood_skull.png"
image demon_king_terrified = "demon_king_kneel.png" 
image hero_glaive_attack = "hero_glaive.png" 
image x_split = "x_death.png"

"massacre_ambience.ogg"
"evil_laughter.ogg"
"drinking_sound.ogg"
"desperate_music.ogg"
"sword_pickup.ogg"
"glaive_slash.ogg"
"body_split.ogg"
"death_music.ogg"

label ground_floor_entrance:
    
    scene black
    with fade
    
    stop sound fadeout 1.0
    play sound "massacre_ambience.ogg" loop
    
    narrator "The stairs went upward... "
    extend "Each step brought Commander Robin closer to the truth. "
    
    pause 2.0
    
    narrator "The final step... "
    
    pause 1.5
    
    centered "{size=60}GROUND FLOOR{/size}\n{size=30}Entrance Floor{/size}"
    
    pause 2.0
    
    scene bg_entrance_massacre
    with dissolve
    
    narrator "Commander Robin reached the entrance floor. "
    
    pause 1.0
    
    narrator "And what he saw... "
    
    pause 2.0
    
    narrator "WAS UNBELIEVABLE. "
    
    pause 2.0
    
    narrator "Everywhere was filled with corpses. "
    narrator "Humans. "
    narrator "Demons. "
    narrator "Animals. "
    
    pause 1.5
    
    narrator "But these hadn't died in battle... "
    narrator "These... "
    
    pause 1.0
    
    extend "Had been massacred. "
    
    pause 2.0
    
    narrator "And in the center... "
    narrator "The Hero stood. "
    
    scene hero_laughing
    with dissolve
    
    play sound "evil_laughter.ogg"
    
    narrator "HAHAHAHAHAHA! "
    
    pause 2.0
    
    narrator "The Hero stood over the corpses. "
    narrator "Covered in blood. "
    narrator "But on his face... "
    narrator "There was pleasure. "
    
    pause 2.0
    
    robin "What... what's happening?! "
    
    scene hero_drinking_blood
    with dissolve
    
    play sound "drinking_sound.ogg"
    
    narrator "The Hero lifted a skull. "
    narrator "Drank the blood inside. "
    narrator "With pleasure. "
    
    pause 2.0
    
    narrator "HAHAHAHA! More! "
    
    pause 1.5
    
    robin "This... this can't be! "
    robin "What is the Hero doing?! "
    
    scene demon_king_terrified
    with dissolve
    
    narrator "Commander Robin noticed something in the corner. "
    narrator "The Demon King... "
    
    pause 1.5
    
    narrator "Was kneeling. "
    narrator "Not moving. "
    narrator "Frozen with fear. "
    
    pause 2.0
    
    narrator "The 5-meter tall, powerful Demon King... "
    narrator "Was now waiting for death. "
    
    pause 2.0
    
    robin "The Demon King... is he afraid? "
    
    pause 2.0
    
    narrator "And Commander Robin understood... "
    
    pause 1.5
    
    narrator "All the corpses in the dungeon. "
    narrator "All the massacre. "
    narrator "All the brutality. "
    
    pause 1.0
    
    narrator "The Hero had done it. "
    
    pause 2.0
    
    robin "No... NO! "
    
    stop music fadeout 2.0
    play music "desperate_music.ogg" fadein 2.0
    
    pause 2.0
    
    narrator "The Hero turned his head. "
    narrator "Saw Commander Robin. "
    
    pause 1.5
    
    narrator "\"Ah... one more.\""
    
    pause 1.0
    
    narrator "The Hero slowly approached. "
    narrator "His 3-meter glaive was in his hand. "
    narrator "Blood dripped. "
    
    pause 2.0
    
    if hero_courage:
        jump final_defense
    else:
        jump instant_death


label final_defense:
    
    narrator "Something inside Commander Robin activated. "
    narrator "His courage. "
    narrator "Survival instinct. "
    
    pause 1.5
    
    robin "NO! THIS WON'T END LIKE THIS! "
    
    narrator "Commander Robin grabbed a sword from a corpse on the ground. "
    
    play sound "sword_pickup.ogg"
    
    pause 1.0
    
    narrator "His hands were trembling. "
    narrator "But he wouldn't give up. "
    
    pause 1.5
    
    narrator "The Hero stopped. "
    narrator "Smiled. "
    
    pause 1.0
    
    narrator "\"This will be fun.\""
    
    pause 2.0
    
    scene hero_glaive_attack
    with dissolve
    
    narrator "Commander Robin attacked! "
    
    play sound "sword_attack.ogg"
    
    narrator "CLANG! "
    
    pause 1.0
    
    narrator "The Hero raised his glaive. "
    narrator "Deflected it with a single movement. "
    
    pause 1.5
    
    narrator "Commander Robin attacked again! "
    narrator "And again! "
    narrator "And again! "
    
    play sound "sword_clash.ogg"
    
    pause 2.0
    
    narrator "But the Hero was just having fun. "
    narrator "Playing. "
    narrator "With his prey. "
    
    pause 2.0
    
    robin "*out of breath* Damn... it... "
    
    narrator "Commander Robin was exhausted. "
    narrator "He still had courage but... "
    narrator "No strength. "
    
    pause 2.0
    
    narrator "The Hero got bored. "
    
    pause 1.0
    
    narrator "\"It's over now.\""
    
    play sound "glaive_slash.ogg"
    with hpunch
    
    scene black
    with fade
    
    narrator "The 3-meter glaive tore through the air. "
    
    pause 1.0
    
    play sound "body_split.ogg"
    
    narrator "SLAAAASH! "
    
    pause 2.0
    
    narrator "Commander Robin... "
    narrator "Was split in two. "
    
    pause 3.0
    
    jump final_ending

label instant_death:
    
    narrator "Commander Robin couldn't move. "
    narrator "He was frozen with fear. "
    narrator "He had no courage. "
    
    pause 2.0
    
    robin "I... I... "
    
    narrator "The Hero approached. "
    
    pause 1.5
    
    narrator "\"Too weak.\""
    
    pause 1.0
    
    play sound "glaive_slash.ogg"
    with hpunch
    
    scene black
    with fade
    
    narrator "One strike was enough. "
    
    pause 1.0
    
    play sound "body_split.ogg"
    
    narrator "SLAAAASH! "
    
    pause 2.0
    
    narrator "Commander Robin... "
    narrator "Died. "
    
    pause 3.0
    
    jump final_ending

label final_ending:
    
    scene black
    
    stop music fadeout 2.0
    stop sound fadeout 2.0
    play music "death_music.ogg" fadein 3.0
    
    pause 3.0
    
    narrator "Darkness... "
    
    pause 2.0
    
    narrator "Silence... "
    
    pause 2.0
    
    narrator "Death... "
    
    pause 3.0
    
    narrator "Commander Robin's adventure ended here. "
    narrator "The person he knew as the Hero... "
    narrator "Was a monster. "
    
    pause 3.0
    
    narrator "All the corpses in the dungeon... "
    narrator "Were his doing. "
    
    pause 2.0
    
    narrator "And Commander Robin... "
    narrator "Was just another victim. "
    
    pause 4.0
    
    centered "{size=60}THE END{/size}\n\n{size=40}Dungeon Escape{/size}\n\n{size=25}Sometimes courage is not enough...{/size}"
    
    pause 5.0
    
    return