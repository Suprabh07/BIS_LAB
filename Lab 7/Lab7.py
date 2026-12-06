import random

# 1. Define the Problem: Maximize f(x) = -x^2 + 12x
def fitness_func(x):
    return -(x**2) + 12 * x

# 8. Gene Expression: Translate binary gene sequence to real number in [0, 15]
def express_gene(chromosome, bounds=(0, 15)):
    bit_str = ''.join(map(str, chromosome))
    int_val = int(bit_str, 2)
    max_int = (2 ** len(chromosome)) - 1
    return bounds[0] + (int_val / max_int) * (bounds[1] - bounds[0])

def gene_expression_algorithm():
    # 2. Initialize Parameters
    pop_size = 20
    gene_length = 12
    generations = 50
    mutation_rate = 0.05
    crossover_rate = 0.8

    # 3. Initialize Population (Binary Sequences)
    population = [[random.randint(0, 1) for _ in range(gene_length)] for _ in range(pop_size)]
    best_phenotype = None
    best_fitness = float('-inf')

    # 9. Iterate
    for _ in range(generations):
        # Express Genes & 4. Evaluate Fitness
        phenotypes = [express_gene(chrom) for chrom in population]
        fitnesses = [fitness_func(p) for p in phenotypes]

        for pheno, fit in zip(phenotypes, fitnesses):
            if fit > best_fitness:
                best_fitness = fit
                best_phenotype = pheno

        new_population = []
        while len(new_population) < pop_size:
            # 5. Selection (Tournament)
            idx1 = max(random.sample(range(pop_size), 3), key=lambda i: fitnesses[i])
            idx2 = max(random.sample(range(pop_size), 3), key=lambda i: fitnesses[i])
            p1, p2 = population[idx1][:], population[idx2][:]

            # 6. Crossover (Single-Point)
            if random.random() < crossover_rate:
                pt = random.randint(1, gene_length - 1)
                c1 = p1[:pt] + p2[pt:]
                c2 = p2[:pt] + p1[pt:]
            else:
                c1, c2 = p1, p2

            # 7. Mutation (Bit-Flip)
            c1 = [1 - g if random.random() < mutation_rate else g for g in c1]
            c2 = [1 - g if random.random() < mutation_rate else g for g in c2]

            new_population.extend([c1, c2])

        population = new_population[:pop_size]

    # 10. Output the Best Solution
    print(f"Best Expressed Solution: x = {best_phenotype:.4f}, Max Value = {best_fitness:.4f}")

gene_expression_algorithm()