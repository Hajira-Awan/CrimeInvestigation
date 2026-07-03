#include "Evidence.h"
#include <iostream>
using namespace std;

// Constructor
Evidence::Evidence(int id, string type, string details, string location)
    : id(id), type(type), details(details), location(location) {}

// Getters
int Evidence::getId() { return id; }
string Evidence::getType() { return type; }

// Display evidence details
void Evidence::display() {
    cout << "  [EVIDENCE] ID: " << id
         << " | Type: " << type
         << " | Location Found: " << location
         << " | Details: " << details << endl;
}
