#include "Suspect.h"
#include <iostream>
using namespace std;

// Constructor
Suspect::Suspect(int id, string name, string description, string status)
    : id(id), name(name), description(description), status(status) {}

// Getters
int Suspect::getId() { return id; }
string Suspect::getName() { return name; }
string Suspect::getStatus() { return status; }

// Setter — update suspect status
void Suspect::setStatus(string newStatus) { status = newStatus; }

// Display suspect details
void Suspect::display() {
    cout << "  [SUSPECT] ID: " << id
         << " | Name: " << name
         << " | Status: " << status
         << " | Description: " << description << endl;
}
