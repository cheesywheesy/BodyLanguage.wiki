# Overview
This drives expressions.
The main variable is the stimulation, which is increased by stimuli (slaps, sex slaps, penetrations, random bursts). 
Based on these stimuli expressions are played and altered, VAMMoan sounds are played and an orgasm system is driven.
Expressions scale with stimulation.
If the stimulation is above the pain threshold another set of expressions is used.

# Features
Cover the main features at a high level

## Orgasm System
If the stimulation reaches 1 (default) the model orgasms. This means the following:
- The orgasm lasts 30s
- During the first 10s VAMMoan orgasm sounds are played
- For the next 20s the stim regression increases drastically and the pain threshold is internally set to match the stim value => displease expression if you continue going hard. Give her some time to relax!
- The orgasms are counted and with each of them the stim regression is increased internally, so that it gets procedurally harder to reach the next one.
- The model can "recover" from an orgasm (count reduces by 1) after 120s (default) to regain sensitivity.

The whole system is meant to be very dynamic. Each pace of action will lead to a certain amount of stimulation, and it will only eventually lead to an orgasm. Time is rather irrelevant. It's not like "have sex => orgasm". You have to reach the pleasure level needed, and this gets increasingly harder with each orgasm reached. But as said above, she'll recover from these. So give her some time and you can eventually reach the next one with her! Have fun doing so ;)

Question: Would you like to be informed about the total orgasm count without the ones recovered from? Maybe with a "time needed" value too, to achieve some nice "high scores". Like a mini game, would be fun, huh? Tell me in the discussion or reviews!

## Expression System

The expression system use 2 morphs pools to change the female atom's expressions: "Joy" morphs and "Displease" morphs.

As of version 71, the Joy pool has the following morphs:
<details>
<summary>Built-in Joy morphs - click to expand</summary>

- Desire
- Excitement
- Flirting
- Flirting Feminine Left
- Flirting Feminine Right
- Flirting Masculine Left
- Flirting Masculine Right
- Frown
- Mouth Frown
- Sad
- Scream
- Shock
- Smile Full Face
- Snarl Left
- Snarl Right
- Surprise
- Brow Down
- Brow Down Left
- Brow Down Right
- Brow Inner Down
- Brow Inner Down Left
- Brow Inner Down Right
- Brow Inner Up Left
- Brow Inner Up Right
- Brow Outer Down Left
- Brow Outer Down Right
- Brow Outer Up
- Brow Outer Up Left
- Brow Outer Up Right
- Brow Up
- Brow Up Left
- Brow Up Right
- Brow Squeeze
- Eyes Closed
- Eyes Squint
- Eyes Squint Left
- Eyes Squint Right
- Mouth Side-Side Left
- Mouth Side-Side Right
- Mouth Smile
- Mouth Smile Open
- Mouth Smile Simple
- Mouth Smile Simple Left
- Mouth Smile Simple Right
- Lip Bottom Down
- Lip Bottom Out
- Lip Bottom In
- Lip Bottom In Left
- Lip Bottom Out Right
- Lip Bottom Up
- Lip Bottom Up Left
- Lip Bottom Up Right
- Lip Top Up Left
- Lip Top Up Right
- Lips Close
- Lips Part
- Lips Pucker
- Lips Pucker Wide
</details>


In addition, the Job pool also contains morphs packaged under the path `Custom/Atom/Person/Morphs/female/CheesyFX/BodyLanguage/Expressions/Joy` in the [BodyLanguage Resources pack](https://hub.virtamate.com/resources/bodylanguage_resources.46247/).

As of version 71, the Displease pool has the following built-in morphs:
- Nose Wrinkle
- Snarl Left
- Snarl Right

In addition the Displease pool also contains morphs packaged under the path `Custom/Atom/Person/Morphs/female/CheesyFX/BodyLanguage/Expressions/Displease` in the [BodyLanguage Resources pack](https://hub.virtamate.com/resources/bodylanguage_resources.46247/). This list may change with future updates of the Resources pack, but as of the latest version (circa August 2025), the morphs are below.

<details>
<summary>Additional Displease morphs - click to expand</summary>

- BL_2022 Anger 1 Redone
- BL_2022 Anger 2 Redone
- BL_2022 Disagree
- BL_2022 Worried
- BL_AA Anger 5
- BL_AA Anger 6
- BL_AA Brat 1
- BL_AA Concentrate
- BL_AA Crying 1
- BL_AA Crying 2
- BL_AA Disgust 2
- BL_AA Fear 5
- BL_AA Pain 1 Redone
- BL_AA Pain 2 Redone
- BL_AA Pain 2
- BL_AA Pain 3 Redone
- BL_AA Pain 5
- BL_AA Pain 6
- BL_AA Pain 7
- BL_AA Pout 1
- BL_AA Pout 2
- BL_AA Sad 3
- BL_AA Shock 3
- BL_AA Shock 4
- BL_AA Suspicious
- BL_AA Unhappy 3
- BL_AA Unhappy 4
- BL_AAG9 Eyes Compressed L
- BL_AAG9 Eyes Compressed R
- BL_AAG9 Eyes Compressed
- BL_AAG9 Mouth Funnel
- BL_AAG9 Mouth Press
- BL_AAG9 Mouth Stretch
- BL_AAG9 Nose Sneer
- BL_asco - Disbelief B
- BL_asco - Evil Sneer
- BL_asco - Not A Chance
- BL_asco - Ugh
- BL_asco - Wrong Hole A
- BL_asco - Wrong Hole B
- BL_asco_-_Mistrust
- BL_AshAuryn_Pain1
- BL_AshAuryn_sad1
- BL_AshAuryn_Sad2
- BL_BJ DX Grimace 1
- BL_BJ DX Grimace 2
- BL_BJ DX Grimace 3
- BL_BJ DX Grimace 4
- BL_Curious1
- BL_Curious2
- BL_Disbelief1
- BL_Shock1
- BL_Shock2
- BL_Terrified1
- BL_Terrified2
- BL_[BJ DX] Squint 1
- BL_[BJ DX] Squint 2
</details>


# User Interface
Cover interfaces at a nut-and-bolt level

---

Got a Question Read my Lips the Threshold from the Displeased Settings at Low and High Stimuli I dont get it in my Brain.
Playing with the Sliders I noticed no visible Change😞.
The very old Setting with the one Threshold from Joy to Pain was simple and intuitiv could we bring the old Option back?

They set how "resistant" she is from getting displeased by stimuli on the 2 ends of the stimulation range. At low stim shes more sensitive and on high stim she likes it a little rougher.
No, I won't change this back.

---

![BL71.RML.Stimulation.png](images/BL71.RML.Stimulation.png)
![BL71.RML.Orgasm.png](images/BL71.RML.Orgasm.png)
![BL71.RML.Ahegao.png](images/BL71.RML.Ahegao.png)
![BL71.RML.Expressions.png](images/BL71.RML.Expressions.png)
![BL71.RML.Voice.png](images/BL71.RML.Voice.png)
![BL71.RML.PreBlowjob.png](images/BL71.RML.PreBlowjob.png)
![BL71.RML.MalesAltFuta.png](images/BL71.RML.MalesAltFuta.png)
![BL71.RML.Dildos.png](images/BL71.RML.Dildos.png)
