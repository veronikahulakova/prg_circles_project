from math import sqrt, isclose

def radius_sum(r1, r2):
    return r1 + r2


def euclid_distance(x1, y1, x2, y2):
    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def has_intersection(circle_1, circle_2):
    d = {"intersects": False, "intersections_count": 0}
    if radius_sum(circle_1['r'], circle_2['r']) == euclid_distance(circle_1['x'], circle_1['y'], circle_2['x'], circle_2['y']):
        d['intersects'] = True
        d['intersections_count'] = 1
    elif radius_sum(circle_1['r'], circle_2['r']) < euclid_distance(circle_1['x'], circle_1['y'], circle_2['x'], circle_2['y']):
        d['intersects'] = True
        d['intersections_count'] = 2
    return d







circle_1 = {"x": 0, "y": 0, "r": 2}
circle_2 = {"x": 3, "y": 0, "r": 1}
r_sum = radius_sum(circle_1['r'], circle_2['r'])
print(r_sum)
distance = euclid_distance(circle_1['x'], circle_1['y'], circle_2['x'], circle_2['y'])
print(distance)
print(has_intersection(circle_1, circle_2))