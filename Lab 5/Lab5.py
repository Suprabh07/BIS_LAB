import random

def objective_func(pos):
    return sum(x**2 for x in pos)

def gwo():
    num_wolves = 20
    dim = 2
    iterations = 100
    bounds = (-10, 10)

    wolves = [[random.uniform(*bounds) for _ in range(dim)] for _ in range(num_wolves)]

    # 6. Iterate
    for t in range(iterations):
        wolves.sort(key=objective_func)
        alpha, beta, delta = wolves[0], wolves[1], wolves[2]

        a = 2 - t * (2 / iterations)  # Linearly decreases from 2 to 0

        for i in range(num_wolves):
            new_pos = []
            for d in range(dim):
                r1, r2 = random.random(), random.random()
                A1, C1 = 2 * a * r1 - a, 2 * r2
                X1 = alpha[d] - A1 * abs(C1 * alpha[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                A2, C2 = 2 * a * r1 - a, 2 * r2
                X2 = beta[d] - A2 * abs(C2 * beta[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                A3, C3 = 2 * a * r1 - a, 2 * r2
                X3 = delta[d] - A3 * abs(C3 * delta[d] - wolves[i][d])

                new_pos.append((X1 + X2 + X3) / 3.0)
            wolves[i] = new_pos

    best_wolf = min(wolves, key=objective_func)
    print(f"Alpha Wolf Position: {[round(x, 4) for x in best_wolf]}, Min Fitness: {objective_func(best_wolf):.6f}")

gwo()