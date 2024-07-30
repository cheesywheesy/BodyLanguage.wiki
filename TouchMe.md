# Overview

This module handles reactions and sounds to touches and penetration.

# Features

## Slapping sound
Full body slapping between the character and any object (sounds @ToumeiHitsuji, SlappStuff). But you can define which objects should not produce slaps on the character.

Pronounced sex slaps
Works with person <-> person if the pelvis/glutes/labia/thigh areas collide and with person <-> dildo if the sack collides with the respective areas
Works only if the the colliding atom actually penetrates the person containing the plugin. Otherwise a regular slap is played.

## Reactions
Subtile expressions powered by @ascorad and @AshAuryn! The morphs are repackaged to not permanently alter your expression if you already used their morphs.
Short version of the mechanics behind this:
The morphs are subdivided into joy and pain expressions. Each slap increases the "stimulation" depending how hard the hit was (stimulus). After that, the stimulation decreases rapidly with time. The stimulus of the hit is distributed among randomized morphs to change the expression.
There is a threshold you can set which defines how sensitive you model is. If the total stimulation (sum of all recent hits) is greater than this threshold, following stimuli will be distributed among the pain morphs instead. So if you hit her hard multiple times in a row her mood may change...

## Blinking

The model will occasionaly blink if you slap her. The harder you slap, the more likely she is to blink.

## Moans

The model can also react with moans powered by @hazmhox's VAMMoan. The sound are not repackaged. I get them directly from the var. So this is a soft dependency. If you don't have VAMMoan, you'll not be able to enable moanings.
The voice of the moans of this plugin should be always in sync with the voice you selected in VAMMoan, if it is present on the model. You can change the voice in either of two the plugin UI's.
For now, the moans are selected from level 1, but I may change that depending how hard the hit was.
Keep in mind that the moans can overlap if you have VAMMoan already running. If you have "Life"'s breathing running, my moans will most likely be overridden.

## Nipple stiffening
If you touch, rub or slap the nipples they get stimulated, leading to erection over time.
The effect bleeds to the other side to a configurable amount.
This also contributes to the general stimulation driving [[ReadMyLips]].

## Bulging

I know, this isn't exactly new, 
but my bulger is driven by the actual penetration depth and hence very smooth. It doesn't rely on any triggers. In fact, there are two different bulgers for the ass and the pussy, which are driven separately and accumulate if you have a dp happening. For the nerds: The morph values conform to a gauss curve that gets translated with the depth.
In this first version the focus lies on the anus. There's a sophisticated algorithm to simulate reactions to anal sex. The core are the measurements and a dedicated morph to open/relax the ass.
Anus stretch goes up while a penetration is happening. The thicker the penetrating object is, the higher it goes. If the penetration ends, the stretch will decrease (more or less) rapidly.
Relaxation is increased through stimuli, alas penetration depth, stretch and speed. If it is high, the stretch will build up faster while penetrating and it will decrease a lot slower afterwards, leading to an optional gape if you configure it that way (including randomized twinking).
Because stretch also applies it's gape morph during penetration, the anal sex will go a lot smoother, allowing for much larger dick sizes. But to have a high stretch you have to "prepare" the model first through stimuli, increasing the relaxation. Just like in real life. If you did your job well, she'll swallow a 1.8 scale dildo balls deep without problems :)
Keep in mind: If you don't like gaping I'd recommend putting "Gape Scale" to around 0.2. This way you only get a slight reaction after anal sex and you can still benefit from all the adjustments made while penetrating!

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/749a8863-7ed4-4c1b-96b2-a6afa42b6f79)

# User Interface
Cover user interface in details