'''
9. Write expressions to convert:
150 minutes to hours and minutes (use // and %)
98.6°F to Celsius using the formula: C = (F - 32) * 5/9
'''
if __name__ == "__main__":
    # Convert 150 minutes to hours and minutes
    minutes = 150
    hours = minutes // 60
    remaining_minutes = minutes % 60
    print(f"{minutes} minutes = {hours} hours {remaining_minutes} minutes")

    # Convert 98.6°F to Celsius
    F = 98.6
    C = (F - 32) * 5 / 9
    print(f"{F}°F = {C:.1f}°C")
