# Overview
Added in BodyLanguage version 50.

*Important Note* Please use only one instance of PoseMe per scene!! Keep the ones in other BL instances untouched!
General pose features

# Features
This section covers the major systems and how they interact with one another at a conceptual level.

## Poses
Each pose stores the states of multiple actors (persons and toys) in the scene. Actors stored with the poses but not present in the scene will be ignored.
The position and orientation of other actors are stored relative to the (female) containing atom.

You can decide later on if you want the root to be restored (position and rotation in world space) or if the root of the containing atom should stay in place. Then all other actors will be aligned relative to that.

Poses restore the precise shape of the dildo to make sure it does what it is supposed to.

You can decide if the head rotation should be restored with the pose. This is useful if you use MacGruber Gaze and don't want the head to snap with the new pose, only to be driven back to you afterwards.

Poses can store and restore the current force settings from FMU.

> [!NOTE]
> You can change atom names while editing, but on load the atom names have to match the names in the pose.

<!--
Scene creation
On reload of the plugin the pose setup from the last loaded or saved scene json are restored.
Poses have a distinct order.
You can change the order on the fly.
Poses are stored within the scene json. You don't have to deal with loose files, but...
You can store poses to a personal library and load them later on in other scenes.
Each pose has an onPoseEnter and an onPoseExit trigger. While this whole Pose+Force system is meant to replace timeline for simple scenes, you can use this to e.g. start an idle animation if it's not a fucking pose. Just don't store the pose within timeline.
Scene progression (poses) can be driven by external triggers, but i highly recommend...
Automatic scene navigation UI
For each pose a 2D UI button is generated. No VR-support for now!
Buttons can either be plain grey or feature a screenshot of the pose.
Buttons are automatically laid out to a grid, which is highly configurable.
The grid dynamically adjusts to your window dimensions.
-->

## Cameras
Each Camera represents a point of view in a [Pose](#Poses). Each Pose has at least one Camera, but may have more. If the Pose has multiple Cameras, the user can switch between them without affecting the Pose or interrupting the actions.

> [!NOTE]
> If you have a timeline clip selected, each Cam needs to reference the same clip for smooth transitions without interrupting the animation

Each Camera has an order that determines which Camera is next when the user cycles among available camera.

The user can select the transition mode to use when cycling Cameras.

## Triggers
The triggers are stored within the pose if you export it. Make sure you have the dependencies ready while loading it. It won't throw an error though if you haven't, so no need to create triggering and non triggering poses separately.

<!-- 
To-be documented:
- Idles
- Story
- Misc Movements
-->

## Gaze
Gaze was added in BodyLanguage version 61.

This feature drives eye and head movement by forces. It does not affect the head controller, so the head can be manually controlled or animated (via Timeline, for example).

Gaze can be enabled for any character in the scene by enabling them in the Clients tab. If you have mutliple BodyLanguages in the scene, make sure that each person is only enabled in one of them.

Native targets are Persons and Toys. Those re automatically registered when added to the scene. You can add as many custom targets as you want (native objects and CUAs). The saccades are "natural" and will focus on actual vertices of the meshes inside.

There's a dedicated environment slot. Specific random objects inside the environment will be targeted (and then some vertices within).

A character's base interest in objects is configurable. Actual interest is dynamic,  based on proximity and speed (and maybe arousal).

Gaze reacts to touches. Parameters are exposed to account for different moods.

The character will not look at occluded objects. They will look at objects they can see in a mirror. Mirrors are physically accurate, reflecting their size and the occlusion of the virtual targets.

User can choose a specific target and call an action to focus on this target now (like staring at a phone).

Changes in Gaze configurations are saved to the Pose immediately when they are made.

### Gaze UI
Gaze has sub-tabs to customize its behavior and performance:
![BL71.PM.Gaze.Tabs.png](images/BL71.PM.Gaze.Tabs.png)

#### Gaze Behavior UI
The `Behavior` sub-tab allows the user to customize how, and how long, the person turns to look at target.
The UI for this tab looks like this:

| ![BL70.PM.Gaze.png](images/BL70.PM.Gaze.png) |
|:--------------------------------------------:|
|  Gaze Behavior sub-tab in BodyLanguage v70   | 

The options in this sub-tab are:

| Setting / Button                                                                                           | Description                                                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ![BL71.PM.Gaze.Behavior.FocusTarget.png](images/BL71.PM.Gaze.Behavior.FocusTarget.png)                     | `Focus Target` manually select a target for the person to look at. When this is changed, the person will turn to look at it (if possible) for a few seconds.                                   |
| ![BL71.PM.Gaze.Behavior.FocusDuration.png](images/BL71.PM.Gaze.Behavior.FocusDuration.png)                 | `Focus Duration` is the duration (in seconds) that the person should look at a focus target.                                                                                                   |
| ![BL71.PM.Gaze.Behavior.GazeSpeedMean.png](images/BL71.PM.Gaze.Behavior.GazeSpeedMean.png)                 | `Gaze Speed Mean` is the average value (mean) of how quickly the maximum torque value in `Gaze Strength` is reached.                                                                           |
| ![BL71.PM.Gaze.Behavior.GazeSpeedDelta.png](images/BL71.PM.Gaze.Behavior.GazeSpeedDelta.png)               | `Gaze Speed Delta` is the maximum variation on how quickly the maximum torque value in `Gaze Strength` is reached.                                                                             |
| ![BL71.PM.Gaze.Behavior.TargetTimeMean.png](images/BL71.PM.Gaze.Behavior.TargetTimeMean.png)               | `Target Time Mean` is the average time (in seconds) to look at each target.                                                                                                                    |
| ![BL71.PM.Gaze.Behavior.TargetTimeDelta.png](images/BL71.PM.Gaze.Behavior.TargetTimeDelta.png)             | `Target Time Delta` is the maximum variation in the time (in seconds) to look at each target.                                                                                                  |
| ![BL71.PM.Gaze.Behavior.SubTargetTimeMean.png](images/BL71.PM.Gaze.Behavior.SubTargetTimeMean.png)         | `SubTarget Time Mean` is the average time (in seconds) to look at parts of a target.                                                                                                           |
| ![BL71.PM.Gaze.Behavior.SubTargetTimeDelta.png](images/BL71.PM.Gaze.Behavior.SubTargetTimeDelta.png)       | `SubTarget Time Delta` is the maximum variation in the time (in seconds) to look at parts of a target.                                                                                         |
| ![BL71.PM.Gaze.Behavior.SubTargetTimeOnesided.png](images/BL71.PM.Gaze.Behavior.SubTargetTimeOnesided.png) | `SubTarget Time Onesided` if set, use one-sided distribution to generate time to look at parts of a target.                                                                                    |
| ![BL71.PM.Gaze.Behavior.TargetTimeOnesided.png](images/BL71.PM.Gaze.Behavior.TargetTimeOnesided.png)       | `Target Time Onesided` if set, use one-sided distribution to generate time to look at targets.                                                                                                 |
| ![BL71.PM.Gaze.Behavior.GazeStrength.png](images/BL71.PM.Gaze.Behavior.GazeStrength.png)                   | `Gaze Strength` is the maximum torque that can be applied to a peron's atom's head and neck.                                                                                                   |
| ![BL71.PM.Gaze.Behavior.GazeStrengthBJ.png](images/BL71.PM.Gaze.Behavior.GazeStrengthBJ.png)               | `Gaze Strength During BJ` is an alternative maximum torque that is applied during blowjobs (the person's throat is penetrated).                                                                |
| ![BL71.PM.Gaze.Behavior.GazeAngle.png](images/BL71.PM.Gaze.Behavior.GazeAngle.png)                         | `Gaze Angle` is the maximum angle from the head's forward direction (in degrees) that it can turn to look at targets. Targets that would require the head to turn more would not be looked at. |
| ![BL71.PM.Gaze.Behavior.TouchReactionsEnabled.png](images/BL71.PM.Gaze.Behavior.TouchReactionsEnabled.png) | `Touch Reactions Enabled` if set, the person will look at the location where they are touched.                                                                                                 |
| ![BL71.PM.Gaze.Behavior.AutoSwitchTarget.png](images/BL71.PM.Gaze.Behavior.AutoSwitchTarget.png)           | `Auto Switch Target` if set, the person will automatically select a new target too look at when the timer expires on the previous object.                                                      |
| ![BL71.PM.Gaze.Behavior.SelectRandomTarget.png](images/BL71.PM.Gaze.Behavior.SelectRandomTarget.png)       | `Select Random Target` makes the person select a new target to look at immediately.                                                                                                            |
| ![BL71.PM.Gaze.Behavior.FocusNow.png](images/BL71.PM.Gaze.Behavior.FocusNow.png)                           | `Focus Now` makes the person look at the `Focus Target`. If no `Focus Target` is selected, the user will be prompted to select one.                                                            |

#### Gaze Targets UI
The `Targets` sub-tab allows the user to manually add targets for the person to look at.

| Setting / Button                                                                                   | Description                                                                                                                                     |
|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| ![BL71.PM.Gaze.Targets.AddObject.png](images/BL71.PM.Gaze.Targets.AddObject.png)                   | `Add Object` adds on objects to use as a gaze target.                                                                                           |
| ![BL71.PM.Gaze.Targets.Environment.png](images/BL71.PM.Gaze.Targets.Environment.png)               | `Environment` allows user to choose a CUA object to act as environment. Environment objects are gaze targets with a lower interest level (0.3). |
| ![BL71.PM.Gaze.Targets.EnvironmentEnabled.png](images/BL71.PM.Gaze.Targets.EnvironmentEnabled.png) | `Environment Enabled` if set, the object selected as the environment can be looked at.                                                          |

#### Gaze Interests UI
The `Interests` sub-tab allows the user to customize the level of interest the person shows in other
characters, and where they should look.

![BL71.PM.Gaze.Interests.png](images/BL71.PM.Gaze.Interests.png)

The options are:

| Setting / Button                                                                                 | Description              |
|--------------------------------------------------------------------------------------------------|--------------------------|
| ![BL71.PM.Gaze.Interests.Atom.png](images/BL71.PM.Gaze.Interests.Atom.png)                       | Atom Selector            |
| ![BL71.PM.Gaze.Interests.Interest.png](images/BL71.PM.Gaze.Interests.Interest.png)               | Interest level           |
| ![BL71.PM.Gaze.Interests.lHandInterest.png](images/BL71.PM.Gaze.Interests.lHandInterest.png)     | Interest in left hand    |
| ![BL71.PM.Gaze.Interests.rHandInterest.png](images/BL71.PM.Gaze.Interests.rHandInterest.png)     | Interest in right hand   |
| ![BL71.PM.Gaze.Interests.lBreastInterest.png](images/BL71.PM.Gaze.Interests.lBreastInterest.png) | Interest in left breast  |
| ![BL71.PM.Gaze.Interests.rBreastInterest.png](images/BL71.PM.Gaze.Interests.rBreastInterest.png) | Interest in right breast |
| ![BL71.PM.Gaze.Interests.lAssInterest.png](images/BL71.PM.Gaze.Interests.lAssInterest.png)       | Interest in left ass     |
| ![BL71.PM.Gaze.Interests.rAssInterest.png](images/BL71.PM.Gaze.Interests.rAssInterest.png)       | Interest in right ass    |
| ![BL71.PM.Gaze.Interests.PenisInterest.png](images/BL71.PM.Gaze.Interests.PenisInterest.png)     | Interest in penis        |
| ![BL71.PM.Gaze.Interests.PelvisInterest.png](images/BL71.PM.Gaze.Interests.PelvisInterest.png)   | Interest in pelvis       |
| ![BL71.PM.Gaze.Interests.FaceInterest.png](images/BL71.PM.Gaze.Interests.FaceInterest.png)       | Interest in face         |

#### Gaze Clients UI
![BL71.PM.Gaze.Clients.png](images/BL71.PM.Gaze.Clients.png)

#### Gaze Performance UI
The `Performance` sub-tab allows the user to enable or disable features that cost performance.

![BL71.PM.Gaze.Performance.png](images/BL71.PM.Gaze.Performance.png)

The options are

| Setting / Button                                                                                           | Description           |
|------------------------------------------------------------------------------------------------------------|-----------------------|
| ![BL71.PM.Gaze.Performance.UseMirrors.png](images/BL71.PM.Gaze.Performance.UseMirrors.png)                 | `Use Mirrors`         |
| ![BL71.PM.Gaze.Performance.TargetOcclusion.png](images/BL71.PM.Gaze.Performance.TargetOcclusion.png)       | `Target Occlusion`    |
| ![BL71.PM.Gaze.Performance.SubTargetOcclusion.png](images/BL71.PM.Gaze.Performance.SubTargetOcclusion.png) | `SubTarget Occlusion` |


## Dialogs

VaM comes with a built-in system to visually display a Person Atom's speech and thought using speech bubbles 💬 and thought bubbles 💭. The bubbles are accessible with VaM's triggers. However, the process of adding them can be [quite cumbersome](https://hub.virtamate.com/threads/how-to-add-speech-text-bubbles.420/).

The dialog system allows the user to easily specify speech and thought bubbles to be automatically displayed after a pose or cam is switched to.

![BL70.PM.Dialogs.png](images/BL70.PM.Dialogs.png)


# User Interface
This section shows the user interface and how the user can use it to interact with the above features at a nut-and-bolt level.

At the top of the PoseMe UI, you will see a row of tabs showing available PoseMe functions.
Click on each one to reveal the UI relevant to each one.
As BodyLanguage gets updated, the number and layout of these tabs can change.

| ![BL70.PM.Tabs.png](images/BL70.PM.Tabs.png)        |
|-----------------------------------------------------|
| *Tabs showing functions in BodyLanguage version 70* |

## Pose Tab
The `Pose` tab is the engine for BodyLanguage. Many settings in the other BodyLanguage plugins are saved when a pose is saved.

Saved poses are stored as an ordered list. Each pose can have its own list of multiple cams.

![BL70.PM.Pose.png](images/BL70.PM.Pose.png)

| Setting / Button                    | Description                                                                           |
|-------------------------------------|---------------------------------------------------------------------------------------|
| `Pose`                              | Drop down list which selects a pose                        |
| `Cam`                               | Drop down list which selects the cam for the current pose  |
| `Add Pose`                          | Saves the current pose as a new pose                       |
| `Add Cam`                           | Saves the current cam position for the current pose as a new cam      |
| `Update Pose`                       | Overwrites the current pose                                |
| `Update Cam`                        | Overwrites the current cam position for the current pose        |
| `Move Pose Up`                      | Moves the pose up (earlier) in the pose list sequence      |
| `Move Pose Down`                    | Moves the pose down (later) in the pose list sequence              |
| `Move Cam Up`                       | Moves the cam up (earlier) in the cam list sequence of the current pose     |
| `Move Cam Down`                     | Moves the can down (later) in the cam list sequence of the current pose     |
| `Delete Pose`                       | Deletes the current pose             |
| `Delete Cam`                        | Deletes the current cam of the current pose            |
| `Restore Root`                      | Checkbox which indicates if the root (position and rotation in world space) of the pose should be restored when selecting the pose. See tutorial section for details.|
| `Save Pose to Library`              | Saves the current pose's PoseMe settings to your local files. Allows import to another scene |
| `Import Pose from Library`          | Import a PoseMe pose settings to your scene. Note that atom names must match imported Pose's names during import|
| `Configure Idles`                   | Open the `Idles` sub-tab |
|`Apply Idles (Global)`               | Checkbox which toggles on/off all idle behaviour across all poses. |
|`Apply Idles (This Pose)`            | Checkbox which toggles on/off idle behaviour for the current pose. |
|`Stored actors:`                     | Information box noting which atoms are being controlled by BodyLanguage for the current pose |
| [List of atoms]                     | List of checkboxes and names of atoms to include when saving the current pose |
| [Preview photo]                     | Preview thumbnail of the current cam of the current pose |
| `Restore last deleted/updated pose` | Restores the last deleted/updated pose (only useable to restore a single pose). Pose is appended to the end of the pose list (check the last level). Note also the checkbox option under the general tab to backup any deleted poses. |

<!-- 
To-be clarified(?): untick 'restore root' for smooth timeline animation starts.
-->


## Actions Tab
![BL70.PM.Actions.png](images/BL70.PM.Actions.png)

## Movement Tab
The `Movement` tab allows you to add procedural, force-driven movements to a pose. These can be automated slapping & caressing, and periodic elliptical or cyclical movements. Movements are:
  * A `Movement` is a set of 3 forces and 3 torques acting on a rigidbody
  * It requires a target person and a target rigidbody
  * The forces and torques are periodical by default but can be set to constant
  * Highly configurable with lots of randomization options
  * Similar to VAM's native force atoms

A `Movement` is saved with the pose and will be exported as such.

![BL70.PM.Movement.png](images/BL70.PM.Movement.png)

| Setting / Button                    | Description                                                                           |
|-------------------------------------|---------------------------------------------------------------------------------------|
| `Add Slap & Caress`                 | Adds a 'Slap & Caress' movement/force. A new item will be created in a list on the same page below. The 'donor' atom will caress and periodically slap its parent atom.      |
| `Add Misc Movement` | Adds a movement/force. A new item will be created in a list on the same page below.'|
| `Copy Slaps` | Copies all `Slap & Caress`'s that have been created in the list to game's the clipboard.|
| `Paste Slaps` | Pastes all `Slap & Caress`'s from game's the clipboard to this pose's `Movement`, `Slap & Caress` list.|
| `Copy Movements` | Copies all `Movement`s that have been created in the list to game's the (contextual) clipboard.|
| `Paste Movements` | Pastes all `Movement`s from game's the (contextual) clipboard to this pose's `Movement`, `Misc Movement` list.|
| `Auto Parent Link Hand` | Checkbox indicating when creating a slap, if it will automatically parent-link the created `Slap & Caress` to the nearest body part of an opposing atom. |

<!--
To add screenshots including sample slaps/movements
-->



## Levels Tab
![BL70.PM.Levels.png](images/BL70.PM.Levels.png)

## Cinematic Tab
![BL70.PM.Cinematic.png](images/BL70.PM.Cinematic.png)

## Extract Tab
![BL70.PM.Extract.png](images/BL70.PM.Extract.png)

## General Tab
![BL70.PM.General.png](images/BL70.PM.General.png)

## Input Tab
![BL70.PM.Input.png](images/BL70.PM.Input.png)


# Tutorials
This section covers how to do common tasks, step-by-step.

## How to move a pose

One of the core features of poses is that you can select if you want the root to be restored, based on position and rotation. This allows poses to be moved. To move a pose to another location:

1. Untick "Restore Root".
   * This makes the pose happen where the main controller of the female atom.
   * Every other atom stored with the pose is stored relative to this controller. If you move or rotate it and reload the pose, everything will move and rotate with it.
2. Move and rotate the female atom into a suitable new location and rotation.
3. Update the pose and check restore root. 
   * Now you can safely set up other poses in other places by moving the controllers.
   * The updated pose will restore to the new position.

# Gotchas, Known Issues & Work-arounds

## Interaction with Timeline
### Problem
[](https://discord.com/channels/1141808417795743744/1168360876819091557/1221843093871923260)

I remember make a Scene.
Pose1 without TL.
Pose2 Male TL Animation added both Hands as Targets simple Wanking Loop right Hand.
On Pose Enter Play Anim 1
On Pose Exit Stop if Playing.
Then create Pose 3 without TL.
Then create Pose 4 with TL again Both Hands right Hand shoving down her throat, Set Triggers as before.
Create Pose5 simple Doggystyle.

After that switching between Poses Hand Positions are wrong in Pose 2 and Pose 4 but only If switching from P2 to 3 and to 4.
From 1 to 2 its still right.

Could it be that the Targets in TL are still active while Posing.
Maybe I forgot to uncheck them.

I see no issues here. You don't even have to stop timeline. But it will snap the controllers back and destroy the BL pose.

You seem to have misunderstood how timeline works though. As soon as you have a section with targets it will update the key frames as you move the targeted controllers. So if you have a timeline animation set up (not running) and want to do another BL pose, you'll overwrite the key frames of that animation. The same thing happens if you load a BL pose, because this changes the controller positions -> key frames of the selected TL animation are changed.

### Solution
Use this to lock timeline from updating things on the fly. (More -> Options)
![Timeline more options page](https://media.discordapp.net/attachments/1168360876819091557/1221843093649621182/image.png?ex=664b6c0e&is=664a1a8e&hm=f0981ead9f7bb37992aa030e304040ed0d20094a6db37c7efa80167d1631bcf2&)

### Explanation
Whenever you move a TL target the current key of the selected animation is overridden. The thing is, that without BL you added a new animation in TL for the next pose. Hence you're overriding this, instead of the previous one.
So yeah, either add a new TL animation before setting up a new BL pose and trigger this animation on pose load or try making use of the above toggle.

While playing or BL posing the toggle needs to be on.

If you want to add an animation to a pose set it up in timeline first while already in that pose, then uncheck the toggle and animate. When done check the toggle.
