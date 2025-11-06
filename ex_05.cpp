//
// Created by Ivan on 06/11/2025.
//

#include <iostream>
#include "EvalPerf.hpp"
#include <random>

void somme_prefixe(int*, int);
int flops_func(int);

int main() {
    EvalPerf PE;
    constexpr int n = 430000000; // A ajuster pour obtenir une duree d'environ 1 seconde
    const int N = flops_func(n);
    /*
     * On cree le tableau ici avec des valeurs aleatoires
     * La creation du tableau n'est pas prise en compte dans le temps mesure
     */
    int* tab = new int[n];
    std::default_random_engine generator;
    std::uniform_int_distribution<int> distribution(1,1000000); // valeurs entre 1 et 1 million
    for (int i = 0; i < n; i++) {
        tab[i] = distribution(generator);
    }

    /*
     * Pour assurer que les optimisations ne suppriment pas l'appel de la fonction
     * on peut afficher la somme des elements du tableau apres l'appel
     */
    PE.start();
    somme_prefixe(tab, n);
    PE.stop();
    std::cout << "Somme des elements du tableau = " << tab[n-1] << std::endl;
    std::cout << "Cycles                 : \t" << PE.cycles() << std::endl;
    std::cout << "Secondes               : \t" << PE.seconds() << std::endl;
    std::cout << "Millisecondes          : \t" << PE.milliseconds() << std::endl;
    std::cout << "Cycles par Instruction : \t" << PE.CPI(N) << std::endl;
    std::cout << "Instructions par Cycle : \t" << PE.IPC(N) << std::endl;


    /*
     * ne pas oublier de liberer la memoire
     */

    delete[] tab;
    return 0;

}



void somme_prefixe(int *t, int n) {
    // Ici t est un tableau de taille n

    /*
     * On va remplacer ce tableau par sa somme prefixe
     */
    for (int i = 1; i < n; i++) {
        t[i] += t[i-1];
    }
}

int flops_func(const int n) {
    return n;
}

/*
 * Conclusion, les resultats des 4 differents niveaux d'optimisation --O0, -O1, -O2, -O3 pour une duree moyenne de
 * 1 seconde sont:
 */