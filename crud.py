def calculate_estimate(area):

    total_cost = area * 2200
    cement = area * 0.4
    steel = area * 4
    bricks = area * 8

    return {
        "cost": total_cost,
        "cement": cement,
        "steel": steel,
        "bricks": bricks
    }