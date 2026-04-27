import numpy as np

G = 6.67430e-11


def compute_accelerations(bodies):
    accelerations = []

    for i, body_i in enumerate(bodies):
        total_acceleration = np.zeros(2)

        for j, body_j in enumerate(bodies):
            if i == j:
                continue

            displacement = body_j.position - body_i.position
            distance = np.linalg.norm(displacement)

            if distance == 0:
                continue

            direction = displacement / distance
            acceleration_magnitude = G * body_j.mass / distance**2
            total_acceleration += acceleration_magnitude * direction

        accelerations.append(total_acceleration)

    return accelerations