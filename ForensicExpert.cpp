#include "ForensicExpert.h"
#include <iostream>
using namespace std;

// Constructor — calls Person's constructor
ForensicExpert::ForensicExpert(int id, string name, string contact, string specialization)
    : Person(id, name, contact), specialization(specialization) {}

// Getter
string ForensicExpert::getSpecialization() { return specialization; }

// Polymorphic describe() — overrides Person's pure virtual function
void ForensicExpert::describe() {
    cout << "  [FORENSIC EXPERT] ID: " << id
         << " | Name: " << name
         << " | Specialization: " << specialization
         << " | Contact: " << contact << endl;
}
