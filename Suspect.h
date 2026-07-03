#ifndef SUSPECT_H
#define SUSPECT_H

#include <string>
using namespace std;

// ============================================================
// Suspect class — Encapsulation
// Stores suspect info and status
// ============================================================
class Suspect {
private:
    int id;              // Suspect ID
    string name;         // Name
    string description;  // Physical/background description
    string status;       // Arrested / Cleared / Under Investigation

public:
    // Constructor
    Suspect(int id, string name, string description, string status);

    // Getters
    int getId();
    string getName();
    string getStatus();
    string getDescription() { return description; }

    // Setter
    void setStatus(string newStatus);

    // Display suspect info
    void display();
};

#endif
