# BodyLanguage

BodyLanguage plugin aims to simulate real life reactions to the things you do to your model. It will be highly configurable and provide lots of features that could be used to drive your scene with. You need Virt-a-Mate version [1.20.77.13](https://www.patreon.com/posts/1-20-77-13-75307222) or higher.

This is not intended to run alongside with VAMMoan or other bulgers for the belly. You can mix and match, but you have to decide which moans/sex slaps/bulging you want by disabling either one or the other.

BodyLanguage consists of the following modules (in order of more to less important to learn):

* [[PoseMe]]: Manages posing, dialogs, idle actions, and other things
* [[FillMeUp]]: Automates thrusting and provides penetration triggers like depth and speed
* [[ReadMyLips]]: Stimulation based features like expressions and orgasms
* [[TouchMe]]: Drives sounds and reactions to touches
* [[WatchMe]]: Provides triggers for bodyparts being watched by the player

## Getting Started

It's nice to have you on board! You in for a treat!
It all works out of the box; slap two or more people together and watch them go!
Add a dildo, it will just join in. Then you can add all sorts of triggers, make someone
scream as they come, dim the lights with arousal; there is no end to the possibilities.

Follow the steps below to get started. We recommend using [CheesyPluginSuite](#get-started-with-cheesypluginsuite-recommended),
but feel free to use the manual approach instead if you want to exclude CheesyPluginSuite for some reason.

### Installing BodyLanguage and Cheesy's plugins

#### CheesyPluginSuite (recommended)

> [!TIP]
> CheesyPluginSuite will install all necessary dependencies needed by BodyLanguage and ShakeIt,
> and will automatically keep your BodyLanguage packages up-to-date.

1. In Virt-a-Mate, install [CheesyPluginSuite](http://hub.virtamate.com/resources/cheesypluginsuite.39196/).
    * Alternatively, you can download it manually and put it in your `AddonPackages` folder.
    * If you downloaded the package manually, restart Virt-a-Mate.
2. Add `CheesyPluginSuite` to Session Preset and save it to your default Session Preset.

#### A-la-carte and manual installation

1. In Virt-a-Mate, install the following plugins, or download manually and put them into your `AddonPackages` folder:
    * [BodyLanguage](http://hub.virtamate.com/resources/cheesypluginsuite.39196/)
    * [BodyLanguage Resources](http://hub.virtamate.com/resources/cheesypluginsuite.39196/)
    * [FocusOnMe!](http://hub.virtamate.com/resources/cheesypluginsuite.39196/)
2. (Optional): Add `FocusOnMe` to Session Preset and (optionally) update the user default. This is needed to use the [[WatchMe]] module.

### Using BodyLanguage

#### Create your first pose in your scene

1. Add characters into your scene.
2. Add BodyLanguage on a female atom (**not** as a session plugin).
   * If you use `CheesyPluginSuite`, this is done for you automatically.
   * If you want to use [[WatchMe]], you also need `FocusOnMe` as a session plugin. This is also done for you if you use `CheesyPluginSuite`.
3. Pose the characters using your methods of choice.
4. Add a pose in [[PoseMe]]:
   1. Go to the female atom's Plugins menu.
   2. Click `Open Custom UI...` button for CheesyFX.PoseMe. This should open to the default `Pose` tab.
   3. Click `Add Pose`. Under default settings, this should create a thumbnail in the top right of your screen. Selecting that thumbnail will load that pose. Additionally, your characters should start to behave 'automatically': thrusting, idling, etc.
5. Repeat steps 3 and 4.

#### Adding 'life' to your models

So your atoms are moving. What next? Here are some ideas to explore:

##### Add Slaps and Caresses

   1. Move a hand near another atom's body part.  
   2. Go to the `Movement` tab and add a `Slap & Caress` action.
   3. The hand should now automatically caress the other atom's body part, with periodic slapping
   4. Add more if desired with other atoms or other body parts.
   5. Adjust parameters to change who is slapping/caressing, which hand is slapping/caressing, how often, etc, saved per pose.

> [!TIP]
> The following three are easiest to understand if you use an atom/person who is not involved in thrusting or
> other movement.

##### Add idle movements

   1. Navigate to the `Pose` tab.
   2. Click `Apply Idles (Global)` if unchecked (this is checked by default).
   3. Click `Apply Idles (This Pose)` if unchecked (this is unchecked by default).
   4. That's it. The model should now automatically have randomized, parameterized, 'idling' movements, saved per pose.

##### Add Gazes

   1. Navigate to the `Gaze` tab.
   2. Navigate to the `Clients` sub-tab
   3. Check the atoms you wish to have `Gaze` work on
   4. Your atoms should now be looking around the room.

##### Add some 'directed' Movements

   1. Select a body part which you'd want to move rhythmically (e.g. a hand).
   2. Move/adjust your pose to be in the 'middle' of the movement (e.g. move the hand to a 'waving' position)
   3. Navigate to the `Movement` tab and add a 'Movement'
   4. Click into the added Movement and select the desired atom and body part. (e.g. select your `Person` as relevant and `lHand` or `rHand` is relevant)
   5. Adjust cycle and circle forces (e.g. adjust the movement of the hand to try to make it wave).
   6. Add more if desired, saved per pose.

### More Info

* When starting out, we recommend you focus on [[PoseMe]] first. Other functions are either automated or more advanced. Check out any tutorials that have been created in each plugin on the side bar (in progress).

* I recently posted to a discussion on the hub on how to start with BL: <https://hub.virtamate.com/threads/can-anyone-make-a-tutorial-on-using-the-cheesyfxs-plug-in-poseme-thank-you.52103/#post-158294>
* The best source for in-depth knowledge are the [update posts on Vam Hub](https://hub.virtamate.com/resources/bodylanguage.38208/updates).
