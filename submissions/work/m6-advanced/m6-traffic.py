from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        order = list(Light)
        current_index = order.index(self)
        next_index = (current_index + 1) % len(order)
        return order[next_index]

    @property
    def seconds(self):
        durations = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return durations[self]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()