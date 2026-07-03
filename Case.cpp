#include "Case.h"
#include <iostream>
using namespace std;

// Constructor — initializes all fields, detective starts as nullptr
Case::Case(int caseId, string title, string crimeType, string date, string status)
    : caseId(caseId), title(title), crimeType(crimeType),
    
      date(date), status(status), assignedDetective(nullptr) {}

// Getters
int Case::getCaseId() { return caseId; }
string Case::getTitle() { return title; }
string Case::getStatus() { return status; }

// Setter
void Case::setStatus(string newStatus) { status = newStatus; }

// Assign a detective to this case
void Case::assignDetective(Detective* d) {
    assignedDetective = d;
}

// Add a suspect to this case
void Case::addSuspect(Suspect* s) {
    suspects.push_back(s);
}

// Add evidence to this case
void Case::addEvidence(Evidence* e) {
    evidences.push_back(e);
}

// Display the full case report
void Case::displayReport() {
    cout << "\n========================================" << endl;
    cout << "  CASE ID   : " << caseId << endl;
    cout << "  TITLE     : " << title << endl;
    cout << "  CRIME TYPE: " << crimeType << endl;
    cout << "  DATE      : " << date << endl;
    cout << "  STATUS    : " << status << endl;

    // Show detective — polymorphic call via base pointer
    cout << "\n  ASSIGNED DETECTIVE:" << endl;
    if (assignedDetective != nullptr)
        assignedDetective->describe();  // Calls Detective's describe()
    else
        cout << "  None assigned yet." << endl;

    // Show all suspects
    cout << "\n  SUSPECTS (" << suspects.size() << "):" << endl;
    if (suspects.empty())
        cout << "  No suspects added." << endl;
    for (auto s : suspects)
        s->display();

    // Show all evidence
    cout << "\n  EVIDENCE (" << evidences.size() << "):" << endl;
    if (evidences.empty())
        cout << "  No evidence recorded." << endl;
    for (auto e : evidences)
        e->display();

    cout << "========================================\n" << endl;
}
