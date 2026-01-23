def feature_engineering(X):
    X = X.copy()

    X['TotalPages'] = (
        X['Administrative'] +
        X['Informational'] +
        X['ProductRelated']
    )

    X['TotalDuration'] = (
        X['Administrative_Duration'] +
        X['Informational_Duration'] +
        X['ProductRelated_Duration']
    )

    X['ProductFocusRatio'] = X['ProductRelated'] / (X['TotalPages'] + 1)
    X['ReturningVisitor'] = (X['VisitorType'] == 'Returning_Visitor').astype(int)
    X['LowEngagement'] = (
    (X['BounceRates'] > 0.2) &
    (X['ExitRates'] > 0.25)
).astype(int)

    X['Weekend_Returning'] = (
        (X['Weekend'] == True) & (X['ReturningVisitor'] == 1)
    ).astype(int)

    return X
