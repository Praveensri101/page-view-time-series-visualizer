import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Import data
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    index_col="date",
    parse_dates=True
)

# Clean data
df = df[
    (df["value"] >= df["value"].quantile(0.025)) &
    (df["value"] <= df["value"].quantile(0.975))
]


def draw_line_plot():
    # Use a copy of the data
    line_df = df.copy()

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))

    # Draw line plot
    ax.plot(line_df.index, line_df["value"])

    # Labels and title
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Save and return
    fig.savefig("line_plot.png")

    return fig


def draw_bar_plot():
    # Use a copy of the data
    bar_df = df.copy()

    # Add year and month columns
    bar_df["year"] = bar_df.index.year
    bar_df["month"] = bar_df.index.month

    # Calculate average page views by year and month
    bar_df = (
        bar_df
        .groupby(["year", "month"])["value"]
        .mean()
        .unstack()
    )

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 8))

    # Draw bar chart
    bar_df.plot(kind="bar", ax=ax)

    # Labels
    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")

    # Month names
    ax.legend(
        title="Months",
        labels=[
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December"
        ]
    )

    # Save and return
    fig.savefig("bar_plot.png")

    return fig


def draw_box_plot():
    # Use a copy of the data
    box_df = df.copy()

    # Create year and month columns
    box_df["year"] = box_df.index.year
    box_df["month"] = box_df.index.strftime("%b")

    # Correct month order
    month_order = [
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec"
    ]

    box_df["month"] = pd.Categorical(
        box_df["month"],
        categories=month_order,
        ordered=True
    )

    # Create two plots side by side
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))

    # Year-wise box plot
    sns.boxplot(
        data=box_df,
        x="year",
        y="value",
        ax=axes[0]
    )

    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot
    sns.boxplot(
        data=box_df,
        x="month",
        y="value",
        ax=axes[1]
    )

    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    # Save and return
    fig.savefig("box_plot.png")

    return fig