#ifndef DETECTIVE_H
#define DETECTIVE_H

#include "Person.h"

// ============================================================
// Detective class — inherits from Person
// Adds rank and casesSolved
// ============================================================
class Detective : public Person {
private:
    string rank;       // e.g. Inspector, SI
    int casesSolved;   // Number of cases solved

public:
    // Constructor
    Detective(int id, string name, string contact, string rank, int casesSolved);

    // Getters
    string getRank();
    int getCasesSolved();

    // Overriding pure virtual function (Polymorphism)
    void describe() override;
};

#endif
