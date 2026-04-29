import time
from datetime import datetime, timedelta


def timer_decorator(base_fn):
    def enhanced_fn(*args, **kwargs):
        start_time = time.time()
        result = base_fn(*args, **kwargs)
        end_time = time.time()
        print(f"Task time: {end_time - start_time} seconds")
        return result
    return enhanced_fn

@timer_decorator
def brew_tea(tea_type, steep_time):
    print(f"Brewing {tea_type} tea...")
    time.sleep(steep_time)
    print("Tea is ready!")

@timer_decorator
def brew_matcha():
    print("Brewing Matcha...")
    time.sleep(1)
    print("Match Ready!")
    return f"Drink match by {datetime.now() + timedelta(minutes=30)}"

brew_tea("cylon", 1)
brew_tea(tea_type="green", steep_time=2)
print(brew_matcha())