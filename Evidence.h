#ifndef EVIDENCE_H
#define EVIDENCE_H

#include <string>
using namespace std;

// ============================================================
// Evidence class — Encapsulation
// Stores evidence type, details, and location
// ============================================================
class Evidence {
private:
    int id;          // Evidence ID
    string type;     // e.g. Fingerprint, Weapon, DNA
    string details;  // Description
    string location; // Where it was found

public:
    // Constructor
    Evidence(int id, string type, string details, string location);

    // Getters
    int getId();
    string getType();
    string getDetails()  { return details; }
    string getLocation() { return location; }

    // Display evidence details
    void display();
};

#endif
