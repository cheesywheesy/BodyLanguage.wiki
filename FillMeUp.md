# Overview
FillMeUp is used for automated handling of all your fun needs. It can handle vaginal and anal sex, blow jobs, hand jobs, boob jobs. It can also handle finger-sucking, some kissing, cunnilingus, and sex toys (essentially, you can replace the penis in the above sex acts with any physical collider, e.g. tongues and dildos). 

# Configuration
Right now it works on the following areas: 

## Preset
The first row is the preset settings. It's possible to save a preset per force or for FillMeUp as a whole. 
![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/3343aca3-c2da-425b-9784-0b14ebca8527)

## Body Areas
The second row is where you can configure the different areas that FillMeUp will work on.
Those are as follows:

* **Anus**
* **Vagina**
* **Throat** ( It's a technical way of saying that it's the throat that triggers the action. But it's a blowjob ) 
* **Left hand** ( Handjob )
* **Right hand** ( Handjob, is it possible with a handjob with 2 hands?? )
* **Cleavage** ( Is Cheesys way of saying Boobjob. Penis must be between boobs I think, that's why )

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/863677f1-ae8c-4de3-9b03-e3fea3d0c732)

## Body Area Configs
The third row is the different things that is configurable for each area. Read on for more details.

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/362dac09-9e59-44c4-aca4-267c6fec0e61)

### Triggers & Info

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/1fb72334-1843-46dc-ba04-b3d96ce866a2)

### Settings

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/d9af70cd-1dc0-41d4-bcea-e133302da1f9)

### Bulge

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/cd7f3d12-e154-4dcd-9bd7-c301696ea49d)

### Forces

This is where the magic happens

![image](https://github.com/cheesywheesy/BodyLanguage/assets/111362056/66eb0950-6a92-4ee4-aacb-31375e98d724)

### Debug

Debug mode (tab):
* Lets you inspect and change the scale of the proximity triggers (white bulbs)
* Lets you inspect and offset the enter triggers of the orifices (yellow dots).

Proximity triggers for each orifice. 
These let you trigger things if something enters the proximity of the orifice.

Option "Auto Toggle Penis Tip".  
This option automatically changes the tip controller states to "on" once the tip 
enters the proximity and sets it to "off" again once the penetration ends.
See vid below for an example. Hit me up if you have questions regarding the workflow.

This is needed for my animation workflow.
I animate the male hip and penis tip to allow for harder thrusting and more control.
I don't use divining rod anymore. But this invokes problems on transitions because
I want the tip to be off while not fucking.

I was told that some morphs like body scale misaligned them. 
With this you are able to make them fit again.
See the picture below for a reference how they're supposed to be aligned.

![BL17.FMU_Triggers1.png](images/BL17.FMU_EnterTriggers1.png)

# Usage Tips

Quick animation tip: If you parent the penis tip to the hip (not the controller) you don't really need DiviningRod to force it in and it yields very good results with my forces!
Aim is not the problem for me because of the magnetic feature. But the dick won't go in if it's of reasonable size and all penis controllers are off. So I put the tip to on. Most of the times I can put it off as soon as it's in, but it doesn't hurt if it stays on in my experience.
Now (with tip on and parented) you can either use the hip or the base to put the male hip into place.

---
Current state of the sync feature:
The forces are divided into sync-groups, e.g. crotch + throat, which handle the syncing between the forces inside.
You can choose the mode of the group. Options are Priority, First served, Randomized or Disabled
![](https://media.discordapp.net/attachments/1141810474032312500/1187503757928435812/image.png?ex=6647c90e&is=6646778e&hm=0d015d0545b91bbbf9adfe42d045a872a156112a6c7e8ef7f233cfbf4478083a&)
In priority mode you can set up priorities for each orifice's forces (female and male). Between all active forces the one with the lowest number (1) acts as the driver. You can also set the priority to 0 for a force, which means it is unmanaged. In this case it can't be the driver and it is driven independently.
In "First Served" mode the force first activated acts as the driver for all the ones to follow.
In "Randomized" mode the driver changes periodically on a randomized basis. You can set a mean and a delta for the randomization period.

![](https://media.discordapp.net/attachments/1141810474032312500/1187505407111999630/image.png?ex=6647ca97&is=66467917&hm=289f59c1e74265e1ec3076215473d98e7075d8c6aaef62affef7881cafaf3460&)
"Disabled" means all forces within are unmanaged.