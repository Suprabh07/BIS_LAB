import random
import math

def objective_func(pos):
    return sum(x**2 for x in pos)

def levy_flight(dim, beta=1.5):
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2)))) ** (1 / beta)
    step = []
    for _ in range(dim):
        u = random.gauss(0, sigma)
        v = random.gauss(0, 1)
        step.append(u / (abs(v) ** (1 / beta)))
    return step

def cuckoo_search():
    n_nests = 25
    dim = 2
    pa = 0.25
    iterations = 100
    bounds = (-10, 10)

    nests = [[random.uniform(*bounds) for _ in range(dim)] for _ in range(n_nests)]
    fitness = [objective_func(n) for n in nests]

    # 7. Iterate
    for _ in range(iterations):
        for i in range(n_nests):
            step = levy_flight(dim)
            new_nest = [nests[i][d] + 0.01 * step[d] for d in range(dim)]
            new_fit = objective_func(new_nest)

            j = random.randint(0, n_nests - 1)
            if new_fit < fitness[j]:
                nests[j] = new_nest
                fitness[j] = new_fit

        paired = sorted(zip(fitness, nests), key=lambda x: x[0])
        fitness = [f for f, _ in paired]
        nests = [n for _, n in paired]

        num_abandon = int(pa * n_nests)
        for i in range(n_nests - num_abandon, n_nests):
            nests[i] = [random.uniform(*bounds) for _ in range(dim)]
            fitness[i] = objective_func(nests[i])

    best_idx = fitness.index(min(fitness))
    print(f"Best Nest: {[round(x, 4) for x in nests[best_idx]]}, Min Fitness: {fitness[best_idx]:.6f}")

cuckoo_search()