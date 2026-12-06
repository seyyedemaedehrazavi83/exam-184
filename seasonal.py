"""Seasonal prices."""


def seasonal_discount(total, month):
    return total * 0.9 if month == 12 else total
