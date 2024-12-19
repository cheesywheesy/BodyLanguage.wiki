import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import colors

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
N_BINS = 32

EPSILON = 0.006

def gen_value(mean = 0, delta = 1, sharpness = 3, onesided = False, useNormalD = True):
    """
    Generate random output.
    """
    if delta == 0:
        return mean

    if not useNormalD:
        if onesided:
            return RNG.uniform(low=mean, high=mean+delta) if delta > 0 else RNG.uniform(low=mean+delta, high=mean)
        else:
            return RNG.uniform(low=mean-delta, high=mean+delta)

    # Uniform random numbers between -1 (inclusive) and 1 (exclusive)
    S = 1.0
    while S >= 1.0:
        u = RNG.random() * 2.0 - 1.0
        v = RNG.random() * 2.0 - 1.0

        S = u * u + v * v

    # Standard Normal Distribution
    std = u * np.sqrt(-2 * np.log(S) / S)

    delta_abs = np.abs(delta)
    sigma = delta_abs / sharpness
    output = np.clip(std * sigma + mean, mean - delta_abs, mean + delta_abs)
    if onesided:
        # onesided distribution
        output = np.sign(delta) * np.abs(output-mean) + mean
    
    return output


def plot_distribution(mean=0, delta=1, sharpness=3, onesided=False, normal=True):
    """
    Generate a plot of the distribution.

    See: https://matplotlib.org/stable/gallery/statistics/hist.html
    """
    iter = (gen_value(mean, delta, sharpness, onesided, useNormalD=normal) for _ in
            range(SIMULATION_ROUNDS))
    x = np.fromiter(iter, float, SIMULATION_ROUNDS)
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
    label = 'Mean = {}\nDelta = {}\nSharpness = {}'.format(mean, delta, sharpness)

    N, bins, patches = axs.hist(bins[:-1], bins, weights=counts / x.size, label=label)

    # We'll color code by height, but you could use any scalar
    fracs = N / N.max()

    # we need to normalize the data to 0..1 for the full range of the colormap
    norm = colors.Normalize(fracs.min(), fracs.max())
    # Now, we'll loop through our objects and set the color of each accordingly
    for thisfrac, thispatch in zip(fracs, patches):
        # Color map should be one that is readable at both ends of the spectrum
        # see: https://matplotlib.org/stable/gallery/color/colormap_reference.html
        color = plt.cm.copper(norm(thisfrac))
        thispatch.set_facecolor(color)

    # Format y-axis to display percentage
    axs.set_ylabel('Probability')
    axs.yaxis.set_ticks([])
    # axs.yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1.0))

    # Annotate delta as a range
    delta_color = 'xkcd:aqua blue'
    linewidth = 2
    axs.annotate('', xy=(mean, EPSILON), xytext=(mean + delta, EPSILON),
                 arrowprops={'arrowstyle': '|-|', 'color': delta_color, 'linewidth': linewidth,
                             'shrinkA': 0, 'shrinkB': 0})
    axs.annotate(text='delta = {}'.format(delta), color=delta_color, weight='bold',
                 xy=((mean + mean + delta) / 2, EPSILON),
                 xytext=(0, 10), textcoords='offset points',
                 ha='center', va='center')

    # Annotate mean
    mean_color = 'xkcd:raspberry'
    axs.annotate(text='mean = {}'.format(mean), xy=(mean, 0), xytext=(mean, EPSILON * 3),
                 color=mean_color, weight='bold', horizontalalignment='center',
                 arrowprops={'arrowstyle': '-|>', 'color': mean_color, 'linewidth': linewidth,
                             'connectionstyle': 'arc3,rad={}.3'.format('' if delta >= 0 else '-')})

    # Add legends box to figure
    axs.legend()

    plt.show()


plot_distribution(mean=100, delta=-30, sharpness=3, onesided=False, normal=True)
