import random

def objective_func(pos):
    return sum(x**2 for x in pos)

def pso():
    num_particles = 30
    dim = 2
    iterations = 100
    w = 0.5      
    c1 = 1.5     
    c2 = 1.5     
    bounds = (-10, 10)

    # 3. Initialize Particles
    positions = [[random.uniform(*bounds) for _ in range(dim)] for _ in range(num_particles)]
    velocities = [[random.uniform(-1, 1) for _ in range(dim)] for _ in range(num_particles)]
    pbest_pos = [list(p) for p in positions]
    pbest_val = [objective_func(p) for p in positions]

    gbest_idx = pbest_val.index(min(pbest_val))
    gbest_pos = list(pbest_pos[gbest_idx])
    gbest_val = pbest_val[gbest_idx]

    # 6. Iterate
    for _ in range(iterations):
        for i in range(num_particles):
            # 4. Evaluate Fitness
            val = objective_func(positions[i])
            if val < pbest_val[i]:
                pbest_val[i] = val
                pbest_pos[i] = list(positions[i])
                if val < gbest_val:
                    gbest_val = val
                    gbest_pos = list(positions[i])

            # 5. Update Velocities and Positions
            for d in range(dim):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (w * velocities[i][d] +
                                    c1 * r1 * (pbest_pos[i][d] - positions[i][d]) +
                                    c2 * r2 * (gbest_pos[d] - positions[i][d]))
                positions[i][d] += velocities[i][d]

    # 7. Output the Best Solution
    print(f"Best Position: {[round(x, 4) for x in gbest_pos]}, Min Value: {gbest_val:.6f}")

pso()