import numpy as np 
import matplotlib.pyplot as plt 
from scipy.stats import norm 
import statistics 

"""
Make plots of normal distribution using Monte Carlo simulation.

The algorithm to generate the random numbers is as close as possible to Body Language code,
though obviously not exactly the same since it's a different language.

This alsoo means this code is not written for performance - it's written to mimic the behavior
of the code it's intended to visualize so errors are easier to spot.
"""

# Original C# code:
#
# public static float GetValue(float mean = 0.0f, float delta = 1.0f, float sharpness = 3f, bool onesided = false, bool useNormalD = true)
# {
# 	if (delta == 0f) return mean;
# 	if(!useNormalD)
# 	{
# 		// Don't use normal distribution --> if one-sided
# 		return onesided ? Random.Range(mean, mean+delta) : Random.Range(mean-delta, mean+delta);
# 	}
# 	float u, v, S;
# 	if (delta == 0f)
# 	{
# 		return mean;
# 	}

# 	// Normalize a uniform distribution (u) to a normal distribution using the Marsaglia polar method
# 	do
# 	{
# 		// both u and v are random numbers between -1 (inclusive) and 1 (inclusive)
# 		u = 2.0f * UnityEngine.Random.value - 1.0f;
# 		v = 2.0f * UnityEngine.Random.value - 1.0f;
# 		S = u * u + v * v;
# 	}
# 	while (S >= 1.0f);

# 	// Standard Normal Distribution
# 	// std is a random variable that is normally distributed
# 	float std = u * Mathf.Sqrt(-2.0f * Mathf.Log(S) / S);

# 	// Normal Distribution centered between the min and max value
# 	// and clamped following the "three-sigma rule"
# 	//float mean = (minValue + maxValue) / 2.0f;
# 	float delta_abs = Mathf.Abs(delta);
# 	float sigma = delta_abs / sharpness;
# 	float output = Mathf.Clamp(std * sigma + mean, mean - delta_abs, mean + delta_abs);
# 	if (onesided) {
# 		// onesided distribution
# 		output = Mathf.Sign(delta)*Mathf.Abs(output-mean) + mean;
# 	}
# 	return output;
# }

# Default random number generator
RNG = np.random.default_rng()

# Number of simulations rounds to run for Monte-Carlo
SIMULATION_ROUNDS = 1000000

def gen_value(mean = 0, delta = 1, sharpness = 3, onesided = False, useNormalD = True):
    """
    Generate random output.
    """
    if delta == 0:
        return mean

    # Uniform random numbers between -1 (inclusive) and 1 (exclusive)
    S = 1.0
    while S >= 1.0:
        u = RNG.random() * 2.0 - 1.0
        v = RNG.random() * 2.0 - 1.0

        S = u * u + v * v

    # Standard Normal Distribution
    std = u * np.sqrt(-2 * np.log(S) / S)

    delta_abs = np.abs(delta);
    sigma = delta_abs / sharpness;
    output = np.clip(std * sigma + mean, mean - delta_abs, mean + delta_abs);
    if onesided:
        # onesided distribution
        output = np.sign(delta) * np.abs(output-mean) + mean;
    
    return output

iter = (gen_value(mean=100, delta=30, sharpness=3, onesided=False, useNormalD=True) for _ in range(SIMULATION_ROUNDS)) 

x = np.fromiter(iter, float, SIMULATION_ROUNDS)

counts, bins = np.histogram(x, bins=512)
plt.stairs(counts, bins)
    

# # Plot between -10 and 10 with .001 steps. 
# x_axis = np.arange(-20, 20, 0.01) 
  
# # Calculating mean and standard deviation 
# mean = statistics.mean(x_axis) 
# sd = statistics.stdev(x_axis) 
  
# plt.plot(x_axis, norm.pdf(x_axis, mean, sd)) 
plt.show() 