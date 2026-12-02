class shape:
    def calc_area():
        pass
    def calc_peri():
        pass

class circle(shape):
    def __init__(self,radius):
        self.radius = radius

    def calc_area(self):
        return 3.14 * self.radius * self.radius

    def calc_peri(self):
        return 2 * 3.14 * self.radius