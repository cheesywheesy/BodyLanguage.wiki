# Overview

Added in BodyLanguage version 30.

WatchMe keeps track of what you are looking at. Your interest in the various body regions will be tracked and can be used to trigger things.

* Let's you add triggers to any body region that fire based on the time you looked at that region. The system is identical to the one used for the touch triggers.
* Presets are not of use right now.
* There are plans to enhance this a lot, but first I'd like to see some basic usage from you guys!

The plugin now has FocusOnMe! as a dependency. You can run it without, but WatchMe requires it to scan the view. There are 3 scenarios possible:

1. You haven't FOM v13 downloaded yet: Do it manually or go to the WatchMe UI, press "Download FocusOnMe!". This will download the latest version from the hub (I'm especially proud of that feature :)). Let VaM do it's thing -> 2.
2. You have FOM v13 but not installed: Press "Install FocusOnMe!" in the WatchMe UI. This installs FOM as a session plugin. The UI changes and everything should work. I highly recommend pressing Numpad+ (and F8) to see what FOM is capable of, ideally in a scene without or bad lights. But this isn't necessary to make WatchMe work.
3. You already have FOM installed: Nothing to worry about, but it should be v13, otherwise the debug toggle won't work.

Why is this necessary, you ask? I can do all of that with native LookAtTriggers you say? No, you can't.
1. You'd need a HUGE amount of atoms to cover the full body.
2. Spheres aren't exactly precise. My triggers sit on the actual colliders the model is comprised of.
2. Native triggers are like x-rays, they do not take obstructions into account. With my system you cannot look at the tits from behind and you cannot look at the ass from the front. Other persons obstruct the view too.