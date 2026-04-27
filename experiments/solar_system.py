import sys
from pathlib import Path

# Allow imports from simulator/
sys.path.append(str(Path(__file__).resolve().parents[1]))

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from simulator.body import Body
from simulator.physics import compute_accelerations
from simulator.integrators import euler_step


# Constants
AU = 1.496e11
DAY = 24 * 60 * 60


def main():
    # Create bodies
    sun = Body(
        name="Sun",
        mass=1.989e30,
        position=[0, 0],
        velocity=[0, 0],
        color="orange",
    )

    earth = Body(
        name="Earth",
        mass=5.972e24,
        position=[AU, 0],
        velocity=[0, 29_780],
        color="blue",
    )

    bodies = [sun, earth]

    # Store trails
    trails = {body.name: [] for body in bodies}

    # Setup plot
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_facecolor("black")
    ax.set_aspect("equal")
    ax.set_xlim(-1.6 * AU, 1.6 * AU)
    ax.set_ylim(-1.6 * AU, 1.6 * AU)
    ax.set_title("Sun-Earth Orbital Simulation")

    # Points (planets)
    points = {
        body.name: ax.plot([], [], "o", color=body.color, label=body.name)[0]
        for body in bodies
    }

    # Trails
    trail_lines = {
        body.name: ax.plot([], [], "-", color=body.color, alpha=0.5)[0]
        for body in bodies
    }

    ax.legend()

    # Animation update function
    def update(frame):
        # Move simulation forward
        euler_step(bodies, DAY, compute_accelerations)

        for body in bodies:
            # Save position for trail
            trails[body.name].append(body.position.copy())

            if len(trails[body.name]) > 365:
                trails[body.name].pop(0)

            # Update point
            points[body.name].set_data(
                [body.position[0]], [body.position[1]]
            )

            # Update trail
            trail_x = [pos[0] for pos in trails[body.name]]
            trail_y = [pos[1] for pos in trails[body.name]]
            trail_lines[body.name].set_data(trail_x, trail_y)

        return list(points.values()) + list(trail_lines.values())

    # Run animation
    animation = FuncAnimation(
        fig,
        update,
        frames=1000,
        interval=20,
        blit=True,
    )

    plt.show()


if __name__ == "__main__":
    main()