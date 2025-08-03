# Overview
This page addresses and explains common concepts encountered in various modules in BodyLanguage. Though factory settings in BodyLanguage can already be quite good, a good understanding of the concepts is helpful for tweaking the results to your liking.

Concepts specific to a single module will be documented in that module instead of here. However, there may be backlinks from here for the sake of easy reference.

# Mesh & Control Rig

VaM Atoms, including `Person` atoms, are made of two distinct parts: The Atom Control and The Physics Object.

![17337653228144975639584792866554](https://github.com/user-attachments/assets/9208a58c-097b-40fe-b1b2-83268471ef38)

* The `Atom Control` (Green Square) is the node that you select and gives you access to all of the Atom’s control settings. You can directly move the control. This is also a `Controller`.
* The `Physics Object` (Circled In White) is the physical object that can interact with other physics objects in VaM. You cannot move the physics objects directly.

A `Person` atom contains many physics objects and controllers that influence each other. Together, the set of controllers for  a `Person` atom is called the `Control Rig`, and the set of physics objects is called the `Mesh Rig`.

* The `Control Rig` is the front facing UI that drives the `Person` atom. It is defined by the Green and Red joint controls as illustrated in these “joint Controls” images below.
![17337652518875090558011157155429](https://github.com/user-attachments/assets/bf2cfbd5-7bed-4f66-a09f-f77dbc09af42)
* The `Mesh Rig` is what drives the actual mesh of the person. The Mesh Rig is technically invisible in VaM, it can not be directly selected and posed. It can be influenced by the `Control Rig`, scripted plugins or pose morphs that influence the fingers, toes and genitals. It is illustrated below using the `Debug Joints` option in VaM.
![17337652755283926050228844302378](https://github.com/user-attachments/assets/5e3ff90b-1e24-4832-8de4-1f023a199f33)

You can read more about it in the VaM Wiki at [Atom Physics Control](https://hub.virtamate.com/wiki/atom_physics_control/) and [Person Atom Basics](https://hub.virtamate.com/wiki/person_atom_basics/).

BodyLanguage Forces and Torques generally only apply to parts of the `Mesh Rig`. The `Control Rig` is generally not affected by BodyLanguage.

# Force and Torque
A Force applies movement in a straight line to a physics object. A Torque applies a rotation or twisting motion around an axis.

Applying a Force to a physics object changes the object's velocity.
Similarly, applying a Torque to a physics object changes the object's angular velocity.
For the same force or torque strength, the amount of change produced is affected by the object's mass: double the mass,
amount of change is halved, triple the mass, amount of change is reduced to 1/3, etc.

In VaM, different body parts have different mass values (as you may expect), so the same amount of force will produce
different changes when applied to different body parts.

# Cyclical Force and Torque
Some Forces and Torques produced by BodyLanguage are *cyclical*, i.e. they are applied repeatedly in cycles.
Examples are thrust force produced by [[FillMeUp]] and movements in [[PoseMe]].

Each cyclical Force and Torque has the following properties:
* `Amplitude`: The desired strength of a Force (measured in `Newtons`) or Torque (measured in `Newton-meters`). 
* `Quickness`: How quickly (in fraction of `Period`) the actual force or torque applied on the physics object builds up to the desired `Amplitude`.
  * At `Quickness = 1`, the actual force or torque reaches the `Amplitude` value at the end of the `Period` duration,
  * At `Quickness = 2`, it reaches `Amplitude` value at half of the `Period` duration,
  * At `Quickness = 3`, it reaches `Amplitude` value at $1/3$ of the `Period` duration, and so on.
* `Period`: The time duration (measured in `seconds`) of a cycle. The actual force or torque will move closer to the 
`Amplitude` value over the course of the `Period` duration, so with the same value of `Quickness`, a shorter `Period` 
means the force or torque reaches the `Amplitude` more quickly.
  * It's worth noting that with a small enough quickness (values < 1), the `Amplitide` value may not be reached within a cycle.
  * Conversely, a high `Quickness` value may mean that the applied force stays mostly consistently at the `Amplitude` value.
* `Period Ratio`: The `Period` duration is divided the period into 2 phases ("in" and "out"). `PeriodRatio` is the duration
of the first phase (i.e. "going in" phase) divided by the entire `Period` duration. For example:
  * At `Period Ratio = 0.75`, the inward force will act 75% of the time; the outward force will act 25% of the total `Period` duration. This leads to a generally more inward position and the inward thrust is more pronounced than the outward one.

<!--
  A countdown timer is started when each cycle begins.
  When the timer reaches zero, a new cycle starts, with a potentially different `Period`.

  Period is the time that is needed to fulfill a full cycle and quickness manages how quickly the force builds up in one direction. If period is low (high frequency) and quickness is low there will be just a tiny wiggle. If the quickness is high it will be a furious fucking.
  If period is high (low frequency) there can be either huge strokes (high quickness) or slow fucking (low quickness).
  
  ## Quickness
  Well, that's kinda how physics work in general. If you have force acting on a body which rapidly changes direction it won't lead to much movement, because forcees lead to acceleration in the first place. And if the acceleration hasn't much time to act on the body cause the direction changes shortly after, there won't be much gain in speed.
  
  This is even more so true in VaM, because forces build up "slowly". You can see that in timeline: Fast moving controllers lead to small amplitudes. Hence I don't like the speed parameter in timeline.
  
  In BL you should not only increase the amplitude, but also the quickness. This determines how fast the forces build up and change direction. With high quickness you can have a high amplitude while having a low period (high frequency).
-->

All of the above properties are [randomizable](#Randomizable-Values), meaning they can be randomly selected
from a normal distribution, a one-sided normal distribution, or a uniform distribution.
The properties can change independently of each other.

In addition, Forces and Torques also have the following properties:
* Offset
* Apply On Return
* Constant Force

  [//]: # (* The offset doesn't affect the distribution. It lets you apply a constant force along the oscillating direction. It will build up depending on the offset quickness as soon as the orifice is triggered. Use this to make the actors actively close the gap if your controller setup would only allow for tip fucking. You can also have a higher amplitude this way without him constantly popping out.)

Each Force or Torque can also be synced to another Force or Torque.

# Randomizable Values
Often, numerical values in BodyLanguage are randomizable. Each randomizable value has the following properties:

* `Mean`: If not using `Onesided Distribution`, this is the average target value. If using `Onesided Distribution`, 
this is actually either the minimum or maximum value of the range. 
It's the minimum value if `Delta` > 0, and maximum value if `Delta` < 0.
* `Delta`: The maximum permitted variation from the `Mean` value. If `Delta = 0`, the value is not randomized
(its value will always be `Mean`). If `Delta` is non-zero, the range of possible values is as follows: 
  * If not using `Onesided Distribution`, possible values are within the range `[Mean - |Delta|, Mean + |Delta|]`.
  * If using `Onsided Distribution`, possible values are between `Mean` and `Mean + Delta`.
* `Sharpness`: Distribution sharpness makes the bell curve more narrow. In other words, it makes the values closer to
the mean even more likely, and makes values far away from the mean (extreme values) even less likely to occur. This
property is only relevant if `Use Normal Distribution` is set.
 * `Use Normal Distribution`: If set, values closer to `Mean` are [more likely](#normal-distribution) to be generated.
 If this is not set, all values inside the range of possible values are [equally likely](#uniform-distribution). 
* `Onesided Distribution`: If set, generated values will be between `Mean` and `Mean + Delta`. If not set, generated
values will be between `Mean - Delta` and `Mean + Delta`.

<!-- TBD
* `Transition Quickness Mean`
* `Transition Quickness Delta`
* `Randomize Time Mean`
* `Randomize Time Delta`
-->

## Normal Distribution

## One-sided Distribution
One-sided simply cuts one side of the curve and adds it to the other side. Normally, if mean is 10 and delta is 3, you can have values from 7 to 13. If you tick one-sided only values from 10 to 13 are possible. If delta was -3 only values from 7 to 10. Sometimes you want either the min or the max to be the most likely, not the value in the middle. That's what this is for.

## Uniform Distribution

# References
* [Person Atom Basics](https://hub.virtamate.com/wiki/person_atom_basics/)
