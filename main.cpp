#include "EvalPerf.hpp"

int somme_prefixe(int);
int flops_ma_fonction(int);


int main() {
    int n, N;
    EvalPerf PE;
    n = 100000000;
    PE.start();
    somme_prefixe(n);
    PE.stop();
    N = flops_ma_fonction(n);
    std::cout << "Cycles                 : \t" << PE.cycles() << std::endl;
    std::cout << "Secondes               : \t" << PE.seconds() << std::endl;
    std::cout << "Millisecondes          : \t" << PE.milliseconds() << std::endl;
    std::cout << "Cycles par Instruction : \t" << PE.CPI(N) << std::endl;;
    std::cout << "Instructions par Cycle : \t" << PE.IPC(N) << std::endl;;

    return 0;
}



int somme_prefixe(const int n) {
    // Ici n représente 2 fois le nombre d'opérations a effectuer
    int t = 0;
    for (int i = 0; i < n; i++) {
        t += i;
        t *= i;
    }
    return t;
}

int flops_ma_fonction(const int n) {
    return 2*n;
}