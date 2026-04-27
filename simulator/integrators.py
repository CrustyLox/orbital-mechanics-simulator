def euler_step(bodies, dt, compute_accelerations):
    accelerations = compute_accelerations(bodies)

    for body, acceleration in zip(bodies, accelerations):
        body.velocity += acceleration * dt
        body.position += body.velocity * dt