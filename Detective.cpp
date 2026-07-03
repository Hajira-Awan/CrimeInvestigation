#include "Detective.h"
#include <iostream>
using namespace std;

// Constructor — calls Person's constructor via initializer list
Detective::Detective(int id, string name, string contact, string rank, int casesSolved)
    : Person(id, name, contact), rank(rank), casesSolved(casesSolved) {}

// Getters
string Detective::getRank() { return rank; }
int Detective::getCasesSolved() { return casesSolved; }

// Polymorphic describe() — overrides Person's pure virtual function
void Detective::describe() {
    cout << "  [DETECTIVE] ID: " << id
         << " | Name: " << name
         << " | Rank: " << rank
         << " | Cases Solved: " << casesSolved
         << " | Contact: " << contact << endl;
}
