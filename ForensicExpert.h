#ifndef FORENSICEXPERT_H
#define FORENSICEXPERT_H

#include "Person.h"

// ============================================================
// ForensicExpert class — inherits from Person
// Adds specialization field
// ============================================================
class ForensicExpert : public Person {
private:
    string specialization;  // e.g. DNA, Toxicology

public:
    // Constructor
    ForensicExpert(int id, string name, string contact, string specialization);

    // Getter
    string getSpecialization();

    // Overriding pure virtual function (Polymorphism)
    void describe() override;
};

#endif
