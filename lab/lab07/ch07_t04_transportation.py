def hotel_cost(nights: int) -> int:
    return 140 * nights

def rental_car_cost(days: int) -> int:
    cost = 40 * days
    if days >= 7:
        cost -= 50
    elif days >= 3:
        cost -= 20
    return cost

def trip_cost(city: str, days: int, spending_money: int = 0) -> int:
    return rental_car_cost(days) + hotel_cost(days - 1) + plane_ride_cost(city) + spending_money