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

# Physics Concepts
## Force and Torque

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
