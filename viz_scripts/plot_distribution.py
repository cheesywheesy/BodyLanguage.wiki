from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np

"""
Make plots of normal distribution using Monte Carlo simulation.

The algorithm to generate the random numbers is as close as possible to Body Language code,
though obviously not exactly the same since it's a different language.

This also means this code is not written for performance - it's written to mimic the behavior
of the code it's intended to visualize so errors are easier to spot.
"""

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

    def get_title(self):
        return '{} {} Distribution (Mean={},Delta={},Sharpness={})'.format(
            'Onesided' if self.onesided else '',
            'Normal' if self.normal else 'Uniform',
            self.mean, self.delta, self.sharpness).strip()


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


def plot_distribution(ds : list[Distribution]):
    """
    Generate a plot of the distribution.

    See: https://matplotlib.org/stable/gallery/statistics/hist.html
    """
    # Create figure so we can customize its appearance
    fig, axs = plt.subplots(1, len(ds))

    for i, d in enumerate(ds):
        gen_value_iter = (gen_value(d) for _ in range(SIMULATION_ROUNDS))
        x = np.fromiter(gen_value_iter, float, SIMULATION_ROUNDS)
        counts, bins = np.histogram(x, bins=N_BINS)

        # Get Axis from fig.axes which will still work with 1 row/column
        ax = fig.axes[i]

        # Change background color to something that doesn't burn eyes
        # https://matplotlib.org/stable/gallery/color/named_colors.html
        background_color = 'silver'
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor(background_color)

        # Normalize inputs by total number of samples
        # axs.stairs(counts/x.size, bins)
        # N is the count in each bin, bins is the lower-limit of the bin
        label = 'Mean = {}\nDelta = {}\nSharpness = {}'.format(d.mean, d.delta, d.sharpness)

        graph_color = 'xkcd:copper'
        ax.hist(bins[:-1], bins, histtype='step', weights=counts / x.size, label=label, color=graph_color)

        # Format y-axis to display percentage
        ax.set_ylabel('Probability')
        ax.yaxis.set_ticks([])
        # axs.yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1.0))

        # Annotate delta as a range
        delta_color = 'xkcd:orange'
        linewidth = 2
        ax.annotate('', xy=(d.mean, EPSILON), xytext=(d.mean + d.delta, EPSILON),
                     arrowprops={'arrowstyle': '|-|', 'color': delta_color, 'linewidth': linewidth,
                                 'shrinkA': 0, 'shrinkB': 0})
        ax.annotate(text='Delta', color=delta_color, weight='bold',
                     xy=((d.mean + d.mean + d.delta) / 2, EPSILON),
                     xytext=(0, 10), textcoords='offset points',
                     ha='center', va='center')

        # Annotate mean
        mean_color = 'xkcd:raspberry'
        ax.annotate(text='Mean', xy=(d.mean, 0), xytext=(d.mean, EPSILON * 3),
                     color=mean_color, weight='bold', horizontalalignment='center',
                     arrowprops={'arrowstyle': '-|>', 'color': mean_color, 'linewidth': linewidth,
                                 'connectionstyle': 'arc3,rad={}.3'.format('' if d.delta >= 0 else '-')})

        # Add legends box to figure
        ax.legend()

        # Add title to figure
        ax.set_title(d.get_title())

    plt.show()


plot_distribution(
    [Distribution(mean=100, delta=-30, sharpness=3, onesided=False, normal=True),])

plot_distribution(
    [Distribution(mean=100, delta=-30, sharpness=3, onesided=False, normal=True),
     Distribution(mean=100, delta=-30, sharpness=3, onesided=True, normal=True),
     Distribution(mean=100, delta=-30, sharpness=3, onesided=False, normal=False),
     Distribution(mean=100, delta=-30, sharpness=3, onesided=True, normal=False),
     ])
