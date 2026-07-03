#include "Person.h"

// Constructor definition
Person::Person(int id, string name, string contact)
    : id(id), name(name), contact(contact) {}

// Getter definitions
int Person::getId() { return id; }
string Person::getName() { return name; }
string Person::getContact() { return contact; }
