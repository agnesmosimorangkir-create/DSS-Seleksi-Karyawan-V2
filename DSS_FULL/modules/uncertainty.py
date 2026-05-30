
def calculate_uncertainty(df):

    # Maximax

    df["Maximax"] = df[
        [
            "Payoff_S1",
            "Payoff_S2",
            "Payoff_S3"
        ]
    ].max(axis=1)

    # Maximin

    df["Maximin"] = df[
        [
            "Payoff_S1",
            "Payoff_S2",
            "Payoff_S3"
        ]
    ].min(axis=1)

    # Laplace

    df["Laplace"] = (
        df["Payoff_S1"]
        +
        df["Payoff_S2"]
        +
        df["Payoff_S3"]
    ) / 3

    # Hurwicz

    alpha = 0.6

    df["Hurwicz"] = (
        alpha * df["Maximax"]
        +
        (1 - alpha) * df["Maximin"]
    )

    return df
