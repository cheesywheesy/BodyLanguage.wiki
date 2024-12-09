# Overview
This page addresses and explains common concepts encountered in various modules in BodyLanguage. Though factory settings in BodyLanguage can already be quite good, a good understanding of the concepts is helpful for tweaking the results to your liking.

Concepts specific to a single module will be documented in that module instead of here. However, there may be backlinks from here for the sake of easy reference.

In the interest of mental organization, the concepts are divided into a number of categories. At the moment, the categories are:
* Physics: Concerns how physical entities work and interact in VaM. The concepts covered under this category are:
    * Force and Torque
    * Quickness
    * Period
* Statistical: Deals with how values are generated, and how likely certain values are to occur. The concepts under this category are:
    * Mean and Delta
    * Normal distribution 
    * One-sided distribution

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

# Physics Concepts
## Force and Torque
A Force applies movement in a straight line to a physics object. A Torque applies a rotation or twisting motion around an axis.

## Quickness
Well, that's kinda how physics work in general. If you have force acting on a body which rapidly changes direction it won't lead to much movement, because forcees lead to acceleration in the first place. And if the acceleration hasn't much time to act on the body cause the direction changes shortly after, there won't be much gain in speed.

This is even more so true in VaM, because forces build up "slowly". You can see that in timeline: Fast moving controllers lead to small amplitudes. Hence I don't like the speed parameter in timeline.

In BL you should not only increase the amplitude, but also the quickness. This determines how fast the forces build up and change direction. With high quickness you can have a high amplitude while having a low period (high frequency).

## Period 

Period is the time that is needed to fulfill a full cycle and quickness manages how quickly the force builds up in one direction. If period is low (high frequency) and quickness is low there will be just a tiny wiggle. If the quickness is high it will be a furious fucking.
If period is high (low frequency) there can be either huge strokes (high quickness) or slow fucking (low quickness).

# Statistics Concepts

# Mean, Delta & Distribution
Distribution sharpness makes the bell curve more narrow. In other words, it makes the values closer to the mean more likely, and makes values far away from the mean (extreme values) less likely to occur.

The offset doesn't effect the distribution. It let's you apply a constant force along the oscillating direction. It will build up depending on the offset quickness as soon as the orifice is triggered. Use this to make the actors actively close the gap if your controller setup would only allow for tip fucking. You can also have a higher amplitude this way without him constantly popping out.

## One-sided Distribution
One-sided simply cuts one side of the curve and adds it to the other side. Normally, if mean is 10 and delta is 3, you can have values from 7 to 13. If you tick one-sided only values from 10 to 13 are possible. If delta was -3 only values from 7 to 10. Sometimes you want either the min or the max to be the most likely, not the value in the middle. That's what this is for.

## Period Ratio
PeriodRatio divides the period into 2 halves (in and out). If it's let's say 0.75 the inward force will act 75% of the time, whereas the outward force will act only 25% of the total period time. This leads to a generally more inward position and the inward thrust is more pronounced than the outward one.

# References
* [Person Atom Basics](https://hub.virtamate.com/wiki/person_atom_basics/)
