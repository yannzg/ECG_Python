# En admettant que ces deux suites sont adjacentes, et donc convergent vers un réel l, 
# proposer une fonction Python qui prend en paramètre une valeur réelle eps > 0 
# et renvoie une liste qui contient deux éléments : 
# 1) le premier élément est une approximation de l par défaut à eps près, 
# 2) et le second élément est N, le plus petit entier naturel vérifiant :

# ∀n∈[3;+∞[,n >= N implique |un −vn|<eps

def approx_def(eps):
    n = 3
    u = 1 / (n ** 2 +1)
    v = u + 1/n - 1 / (2*n**2)
    while abs(u - v) >= eps:
        n += 1
        u += 1 / (n ** 2 +1)
        v = u + 1/n - 1 / (2*n**2)
    return [u,n]


def approx_defaut(eps):
    n = 3  # Commencer par le plus petit entier naturel pour n
    u = 1 / (n**2 + 1)  # Calculer u_3 selon la formule donnée
    v = u + 1 / n - 1 / (2 * n**2)  # Calculer v_3 selon la formule donnée
    
    # Continuer tant que la différence absolue entre u et v est au moins eps
    while abs(u - v) >= eps:
        n += 1  # Augmenter n pour la prochaine itération
        u += 1 / (n**2 + 1)  # Ajouter le terme suivant de u_n à u
        v = u + 1 / n - 1 / (2 * n**2)  # Recalculer v_n avec le nouveau u et n
    
    return [u, n]  # Renvoyer u comme approximation de l et n comme le plus petit entier naturel vérifiant la condition
