## Problème de probabilité génétique

On cherche la probabilité qu’un couple tiré au hasard dans la population donne un enfant **avec au moins un allèle dominant** (donc phénotype dominant).

## 1. Modélisation de la population

On a :

- $$k$$ : nombre d’individus **homozygotes dominants** (génotype $$AA$$)
- $$m$$ : nombre d’individus **hétérozygotes** (génotype $$Aa$$)
- $$n$$ : nombre d’individus **homozygotes récessifs** (génotype $$aa$$)

Nombre total d’individus :  
$$
T = k + m + n
$$

On choisit **deux parents au hasard**, distincts, et on suppose que tout individu peut se reproduire avec tout autre.

## 2. Stratégie générale

On veut :
$$
P(\text{enfant a au moins un } A) = 1 - P(\text{enfant est } aa)
$$

Il est plus simple de calculer la probabilité que l’enfant soit **homozygote récessif** ($$aa$$), puis de faire $$1 -$$ cette probabilité.

Un enfant est $$aa$$ seulement si **les deux parents transmettent chacun un allèle $$a$$**.

On doit donc :

1. Lister les types de couples possibles (selon les génotypes des parents).
2. Pour chaque type de couple, calculer :
   - la probabilité de choisir ce couple,
   - la probabilité que ce couple donne un enfant $$aa$$.
3. Faire la somme sur tous les couples.
4. Soustraire de 1.

## 3. Types de couples et probabilité d’avoir un enfant $$aa$$

On distingue les combinaisons de génotypes des deux parents :

1. $$AA \times AA$$
2. $$AA \times Aa$$
3. $$AA \times aa$$
4. $$Aa \times Aa$$
5. $$Aa \times aa$$
6. $$aa \times aa$$

Probabilité que l’enfant soit $$aa$$ selon le couple :

- $$AA \times AA$$ : aucun parent ne peut donner un $$a$$ → $$P(aa) = 0$$.
- $$AA \times Aa$$ : le parent $$AA$$ ne donne jamais $$a$$ → $$P(aa) = 0$$.
- $$AA \times aa$$ : le parent $$AA$$ ne donne jamais $$a$$ → $$P(aa) = 0$$.
- $$Aa \times Aa$$ : chaque parent donne $$a$$ avec proba $$\frac{1}{2}$$ →  
  $$
  P(aa) = \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}
  $$
- $$Aa \times aa$$ :  
  - $$Aa$$ donne $$a$$ avec proba $$\frac{1}{2}$$,  
  - $$aa$$ donne toujours $$a$$ (proba 1) →  
  $$
  P(aa) = \frac{1}{2} \times 1 = \frac{1}{2}
  $$
- $$aa \times aa$$ : les deux donnent toujours $$a$$ →  
  $$
  P(aa) = 1
  $$

Seuls les trois derniers types de couples peuvent produire un enfant $$aa$$.

## 4. Probabilité de chaque couple

On tire deux individus **distincts** parmi $$T$$. Le nombre total de paires (non ordonnées) est :
$$
\binom{T}{2} = \frac{T(T-1)}{2}
$$

### 4.1. Couple $$Aa \times Aa$$

Nombre de façons de choisir deux hétérozygotes distincts : $$\binom{m}{2}$$.

Probabilité de choisir ce couple (non ordonné) :
$$
P(Aa,Aa) = \frac{\binom{m}{2}}{\binom{T}{2}} = \frac{m(m-1)}{T(T-1)}
$$

Dans ce cas, $$P(aa \mid Aa,Aa) = \frac{1}{4}$$.

Contribution à $$P(aa)$$ :
$$
P_{aa}^{(Aa,Aa)} = \frac{m(m-1)}{T(T-1)} \cdot \frac{1}{4}
$$

### 4.2. Couple $$Aa \times aa$$

Nombre de façons de choisir un $$Aa$$ et un $$aa$$ : $$m \cdot n$$.

Probabilité de ce couple (non ordonné) :
$$
P(Aa,aa) = \frac{m n}{\binom{T}{2}} = \frac{2 m n}{T(T-1)}
$$

Ici $$P(aa \mid Aa,aa) = \frac{1}{2}$$.

Contribution :
$$
P_{aa}^{(Aa,aa)} = \frac{2 m n}{T(T-1)} \cdot \frac{1}{2} = \frac{m n}{T(T-1)}
$$

### 4.3. Couple $$aa \times aa$$

Nombre de façons de choisir deux $$aa$$ : $$\binom{n}{2}$$.

Probabilité :
$$
P(aa,aa) = \frac{\binom{n}{2}}{\binom{T}{2}} = \frac{n(n-1)}{T(T-1)}
$$

Ici $$P(aa \mid aa,aa) = 1$$.

Contribution :
$$
P_{aa}^{(aa,aa)} = \frac{n(n-1)}{T(T-1)} \cdot 1 = \frac{n(n-1)}{T(T-1)}
$$

## 5. Probabilité totale que l’enfant soit $$aa$$

On additionne les trois contributions :

$$
P(aa) = 
\frac{m(m-1)}{T(T-1)} \cdot \frac{1}{4}
+ \frac{m n}{T(T-1)}
+ \frac{n(n-1)}{T(T-1)}
$$

On met sur le même dénominateur :

$$
P(aa) = \frac{1}{T(T-1)}
\left[
\frac{m(m-1)}{4} + m n + n(n-1)
\right]
$$

## 6. Probabilité que l’enfant ait un phénotype dominant

Finalement :

$$
P(\text{dominant}) = 1 - P(aa)
= 1 - \frac{1}{T(T-1)}
\left[
\frac{m(m-1)}{4} + m n + n(n-1)
\right]
$$

avec $$T = k + m + n$$.

C’est la formule mathématique finale. Elle donne directement la probabilité cherchée à partir de $$k, m, n$$.