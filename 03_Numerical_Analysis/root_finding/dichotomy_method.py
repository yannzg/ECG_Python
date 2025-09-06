def dichotomie(a,b,eps):  
    a0, b0 = 0, 0  
    while b0 - a0 > eps:  # Boucle tant que la longueur de l'intervalle est plus grande que la précision epsilon
        c = (a0 + b0) / 2  # Calcule le pointt milieu de l'intervalle couran
        if f(a0)* f(b0) <= 0:  # Vérifie si le signe de la fonction change entre a0 et b0
            b0 = c  # Si vrai, met à jour la borne supérieure de l'intervalle au point milieu
        else:  # Si le signe de la fonction ne change pas entre a0 et b0
            a0 = c  # Met à jour la borne inférieure de l'intervalle au point milieu
    return c  # Retourne une approximation de la racine située dans l'intervalle [a0, b0]
