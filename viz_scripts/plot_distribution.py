from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np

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
SIMULATION_ROUNDS = 100000

# Number of bins to use when plotting histogram.
# Very large number of bins lead to each bin being a very small percentage,
# which may not be as useful when explaining to users the likelihood of
# value ranges. A middling value is chosen as a compromise.
N_BINS = 128

EPSILON = 0.004

@dataclass
class Distribution:
    """Holds parameters for a distribution (could be normal, uniform, onesided)."""
    normal : bool = True
    onesided : bool = False
    mean : float = 0
    delta : float = 1
    sharpness : float = 3


def gen_value(d: Distribution):
    """
    Generate random output.
    """
    if d.delta == 0:
        return d.mean

    if not d.normal:
        if d.onesided:
            return RNG.uniform(low=d.mean, high=d.mean + d.delta) if d.delta > 0 \
                else RNG.uniform(low=d.mean + d.delta, high=d.mean)
        else:
            return RNG.uniform(low=d.mean - d.delta, high=d.mean + d.delta) if d.delta > 0 \
                else RNG.uniform(low=d.mean + d.delta, high=d.mean - d.delta)

    # Uniform random numbers between -1 (inclusive) and 1 (exclusive)
    S = 1.0
    while S >= 1.0:
        u = RNG.random() * 2.0 - 1.0
        v = RNG.random() * 2.0 - 1.0

        S = u * u + v * v

    # Standard Normal Distribution
    std = u * np.sqrt(-2 * np.log(S) / S)

    delta_abs = np.abs(d.delta)
    sigma = delta_abs / d.sharpness
    output = np.clip(std * sigma + d.mean, d.mean - delta_abs, d.mean + delta_abs)
    if d.onesided:
        # onesided distribution
        output = np.sign(d.delta) * np.abs(output - d.mean) + d.mean

    return output


def plot_distribution(d : Distribution):
    """
    Generate a plot of the distribution.

    See: https://matplotlib.org/stable/gallery/statistics/hist.html
    """
    gen_value_iter = (gen_value(d) for _ in range(SIMULATION_ROUNDS))
    x = np.fromiter(gen_value_iter, float, SIMULATION_ROUNDS)
    counts, bins = np.histogram(x, bins=N_BINS)

    # Create figure so we can customize its appearance
    fig, axs = plt.subplots(1, 1)

    # Change background color to something that doesn't burn eyes
    # https://matplotlib.org/stable/gallery/color/named_colors.html
    background_color = 'silver'
    fig.patch.set_facecolor(background_color)
    axs.set_facecolor(background_color)

    # Normalize inputs by total number of samples
    # axs.stairs(counts/x.size, bins)
    # N is the count in each bin, bins is the lower-limit of the bin
    label = 'Mean = {}\nDelta = {}\nSharpness = {}'.format(d.mean, d.delta, d.sharpness)

    graph_color = 'xkcd:copper'
    axs.hist(bins[:-1], bins, histtype='step', weights=counts / x.size, label=label, color=graph_color)

    # Format y-axis to display percentage
    axs.set_ylabel('Probability')
    axs.yaxis.set_ticks([])
    # axs.yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1.0))

    # Annotate delta as a range
    delta_color = 'xkcd:orange'
    linewidth = 2
    axs.annotate('', xy=(d.mean, EPSILON), xytext=(d.mean + d.delta, EPSILON),
                 arrowprops={'arrowstyle': '|-|', 'color': delta_color, 'linewidth': linewidth,
                             'shrinkA': 0, 'shrinkB': 0})
    axs.annotate(text='Delta', color=delta_color, weight='bold',
                 xy=((d.mean + d.mean + d.delta) / 2, EPSILON),
                 xytext=(0, 10), textcoords='offset points',
                 ha='center', va='center')

    # Annotate mean
    mean_color = 'xkcd:raspberry'
    axs.annotate(text='Mean', xy=(d.mean, 0), xytext=(d.mean, EPSILON * 3),
                 color=mean_color, weight='bold', horizontalalignment='center',
                 arrowprops={'arrowstyle': '-|>', 'color': mean_color, 'linewidth': linewidth,
                             'connectionstyle': 'arc3,rad={}.3'.format('' if d.delta >= 0 else '-')})

    # Add legends box to figure
    axs.legend()

    plt.show()


plot_distribution(Distribution(mean=100, delta=-30, sharpness=3, onesided=False, normal=True))
