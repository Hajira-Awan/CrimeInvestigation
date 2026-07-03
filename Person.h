#ifndef PERSON_H
#define PERSON_H

#include <string>
using namespace std;

// ============================================================
// Abstract Base Class - Person
// Encapsulation + Abstraction
// ============================================================
class Person {
protected:
    int id;          // Unique ID
    string name;     // Full name
    string contact;  // Contact info

public:
    // Constructor
    Person(int id, string name, string contact);

    // Getters
    int getId();
    string getName();
    string getContact();

    // Pure virtual function — makes Person abstract
    virtual void describe() = 0;

    // Virtual destructor
    virtual ~Person() {}
};

#endif
